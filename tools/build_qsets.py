"""Build the economics qsets from the numbered questions and their short wordings."""

import argparse
import json
import re
from collections import Counter
from pathlib import Path

from questions import CORE, ROOT, collect, link

TEMPLATES = Path(__file__).with_name("qsets")
PACKAGE = Path("pkg/sosc")
ECON = PACKAGE / "econ"
INDEX = CORE / "qsets/econ/index.json"
VERSION = "1.0"
LEVELS = ["Identify", "Explain", "Apply", "Challenge", "Research judgment"]
TYPES = dict(R="Recall", P="Paraphrase", A="Application", C="Composition", F="Counterfactual")
PDFS = {"pilot": "pilot-01.pdf", "core": "core-15.pdf", "all": "deck-56.pdf"}


def rows(filename):
    for line in (ROOT / ECON / filename).read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#"):
            yield line.split("|")


def wording(family, level, text):
    if not 0 <= int(level) <= 4 or text.count("?") != 1:
        raise ValueError(f"Check the level and main question for {family}: {text}")
    for sentence in re.split(r"(?<=[.?!])\s+", text):
        if len(sentence.split()) > 20:
            raise ValueError(f"Long sentence in {family}: {sentence}")
    return dict(family=family, level=int(level), text=text)


def load():
    # The two original files still own the question IDs and the long readings.
    originals = {
        q.key: q for q in collect(ROOT)
        if q.path in (PACKAGE / "questions.md", PACKAGE / "questions-002.md")
    }
    cells, questions, qsets, titles = {}, {}, {}, {}
    editions = {"core": [], "pilot": ["01A", "01B"]}
    for family, la, a, lb, b in rows("wordings.txt"):
        if family not in originals or family + "a" in questions:
            raise ValueError(f"Unknown or repeated family: {family}")
        questions[family + "a"] = wording(family, la, a)
        questions[family + "b"] = wording(family, lb, b)
    if {q["family"] for q in questions.values()} != originals.keys():
        raise ValueError("Missing wording for an economics question")

    def add(code, title, members):
        if code in qsets or len(members) not in (2, 4, 8) or len(set(members)) != len(members):
            raise ValueError(f"Invalid qset {code}: {members}")
        unique = {questions[i]["family"] for i in members}
        if not code.endswith("R") and len(unique) != len(members):
            raise ValueError(f"Repeated family inside {code}")
        qsets[code], titles[code] = members, title

    for row in rows("qsets.txt"):
        if row[0].startswith("@"):
            cell = row[0][1:]
            if cell in cells or len(row) != 7:
                raise ValueError(f"Invalid group {cell}")
            cells[cell] = dict(title=row[1], place=row[2], nodes=row[3:])
            continue
        letter, title, slots, *flags = row
        ids = ["Q" + slot for slot in slots.split()]
        code = cell + letter
        if len(ids) != (4 if letter in "AB" else 2) or flags not in ([], ["core"]):
            raise ValueError(f"Invalid layout for {code}")
        add(code, title, ids)
        if flags:
            editions["core"].append(code)
        if letter == "B":
            add(cell + "C", cells[cell]["title"], qsets[cell + "A"] + ids)
            cells[cell]["halves"] = [titles[cell + part] for part in "AB"]

    def families(codes):
        return Counter(questions[i]["family"] for code in codes for i in qsets[code])

    if families(editions["core"]) != Counter(originals.keys()):
        raise ValueError("The short edition must include each family exactly once")
    if set(questions) != {i for ids in qsets.values() for i in ids}:
        raise ValueError("An alternate wording has no qset")
    all_sets = sorted(qsets)
    for cell, info in cells.items():
        if set(code[-1] for code in all_sets if code.startswith(cell)) != set("ABCDEFGH"):
            raise ValueError(f"Incomplete group: {cell}")
        home = families([cell + "C"])
        if home != families([cell + part for part in "DEFG"]):
            raise ValueError(f"Paired questions do not match {cell}C")
        other = families([cell + "H"]).keys() - home.keys()
        if len(other) != 1:
            raise ValueError(f"Bridge {cell}H must join two groups")
        connections = {}
        for family in [*home, *other]:
            related = [
                c for c in all_sets if c.endswith("C") and not c.startswith(cell)
                and family in families([c])
            ]
            if related:
                connections[family] = related
        info["connections"] = connections
        info["bridge"] = connections[next(iter(other))][0]
    editions["all"] = all_sets

    reserve = iter(rows("reserve.txt"))
    for label, family, title in reserve:
        cell = label[1:]
        if not label.startswith("@") or family not in families([cell + "C", cell + "H"]):
            raise ValueError(f"Invalid reserve family {family} in {cell}")
        members = []
        for n in range(1, 9):
            spec, text = next(reserve)
            item = f"{family}r{n}"
            if item in questions:
                raise ValueError(f"Duplicate reserve wording: {item}")
            questions[item] = dict(**wording(family, spec[1], text), form=TYPES[spec[0]])
            members.append(item)
        if {questions[i]["form"] for i in members} != set(TYPES.values()):
            raise ValueError(f"Missing question type in {label}")
        add(cell + "R", title, members)
    if len({q["text"] for q in questions.values()}) != len(questions):
        raise ValueError("Repeated wording")

    def packet(codes):
        return dict(
            version=VERSION, levels=LEVELS, cells=cells,
            originals={k: q.text.replace("*", "") for k, q in originals.items()},
            questions={i: questions[i] for code in codes for i in qsets[code]},
            qsets={code: qsets[code] for code in codes},
            titles={code: titles[code] for code in codes},
        )

    practice = dict(**packet(all_sets), editions=editions)
    extra = packet([cell + "R" for cell in cells])
    index = {"version": VERSION, "families": {k: k + "a" for k in originals}, "qsets": {}}
    for code in sorted(qsets):
        index["qsets"][code] = dict(title=titles[code], members=[
            dict(question=questions[i]["family"], wording=i, level=questions[i]["level"])
            for i in qsets[code]
        ])
    return originals, practice, extra, index


def reader(name, data):
    template = (TEMPLATES / name).read_text(encoding="utf-8")
    template = template.replace("/*PROMPT*/", (TEMPLATES / "prompt.js").read_text())
    return template.replace("/*DATA*/", json.dumps(data, ensure_ascii=False, indent=2).replace(
        "</", "<\\/"
    ))


def browse(originals, practice, extra):
    out = [
        "# Economics qsets",
        "[Social sciences](../) · [Qset index](../../core/qsets/econ/index.json)",
    ]
    for cell, info in practice["cells"].items():
        out.append(f"- [{info['title']}](#group-{cell})")
    header = "\n\n".join(out[:2]) + "\n\n" + "\n".join(out[2:])
    sections = [header]
    for cell, info in practice["cells"].items():
        sections.append(f'<a name="group-{cell}"></a>\n\n## {info["title"]}')
        for letter in "ABCDEFGHR":
            data = extra if letter == "R" else practice
            code = cell + letter
            members = data["qsets"][code]
            heading = f"{code} · {data['titles'][code]} · {len(members)} questions"
            parts = [f"<details><summary>{heading}</summary>"]
            for item in members:
                q = data["questions"][item]
                family = q["family"]
                path = link(ECON / "README.md", originals[family].path)
                kind = f" · {q['form']}" if "form" in q else ""
                label = f"[{item}]({path}#{family.lower()}) · L{q['level']}{kind}"
                parts.append(f"{label}<br>\n{q['text']}")
            sections.append("\n\n".join([*parts, "</details>"]))
    return "\n\n".join(sections) + "\n"


def render(practice):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        page = browser.new_page()
        page.set_content(reader("cards.html", practice))
        page.emulate_media(media="print")
        crowded = page.evaluate("""() => [...document.querySelectorAll('article,.space')]
            .filter(e=>e.scrollHeight>e.clientHeight+1 || e.scrollWidth>e.clientWidth+1)
            .map(e=>e.closest('article').dataset.id)""")
        if crowded:
            raise ValueError(f"Card overflow: {crowded}")
        for mode, filename in PDFS.items():
            page.evaluate("mode=>document.body.className=mode", mode)
            count = page.locator("article:visible").count()
            if count != len(practice["editions"][mode]) * 2:
                raise ValueError(f"{mode}: expected two faces per card, got {count} pages")
            page.pdf(
                path=str(ROOT / ECON / filename), prefer_css_page_size=True, print_background=True
            )
        browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--pdf", action="store_true", help="Also print with Playwright and Chrome")
    args = parser.parse_args()
    originals, practice, extra, index = load()
    files = {
        INDEX: json.dumps(index, ensure_ascii=False, indent=2) + "\n",
        ECON / "index.html": reader("index.html", practice),
        ECON / "reserve.html": reader("index.html", extra),
        ECON / "README.md": browse(originals, practice, extra),
    }
    for path, content in files.items():
        dest = ROOT / path
        if args.check:
            if not dest.exists() or dest.read_text(encoding="utf-8") != content:
                parser.error(f"Rebuild {path}")
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content, encoding="utf-8")
    if args.pdf:
        render(practice)
    print(f"{len(originals)} families · {len(practice['qsets'])} practice qsets · "
          f"{len(extra['qsets'])} reserve qsets")
