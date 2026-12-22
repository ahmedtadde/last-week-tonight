"""Index Markdown questions. Run with Python 3.10+ and no third-party packages."""

import argparse
import json
import os
import re
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
CORE = Path("pkg/core")
PACKAGES = ("so-sci", "nat-sci", "hum", "misc")
PAGE = 100
PREVIEW = 8
TAG = re.compile(r"#[a-z0-9]+(?:-[a-z0-9]+)*")
GENERATED = "<!-- Built by tools/questions.py -->\n"


@dataclass(frozen=True)
class Question:
    number: int
    text: str
    tags: tuple[str, ...]
    path: Path

    @property
    def key(self):
        return f"Q{self.number:03d}"

    @property
    def page(self):
        return (self.number - 1) // PAGE


def collect(root):
    questions = {}
    paths = (
        path
        for package in PACKAGES
        for path in (root / "pkg" / package).rglob("*.md")
        if path.name.lower() != "readme.md"
    )
    for path in sorted(paths):
        name = path.relative_to(root)
        parts = re.split(r"^## (Q\d+)[ \t]*$", path.read_text(encoding="utf-8"), flags=re.M)
        if parts[0].strip() not in ("", "# Questions"):
            raise ValueError(f"{name}: expected ## Q001 style headings")
        for key, block in zip(parts[1::2], parts[2::2], strict=True):
            number = int(key[1:])
            if not number or key != f"Q{number:03d}":
                raise ValueError(f"{name}: invalid ID {key}")
            if number in questions:
                raise ValueError(f"{name}: duplicate {key}, also in {questions[number].path}")
            text, _, last = block.strip().rpartition("\n")
            tags = tuple(last.split())
            if not text.strip() or not tags or not all(TAG.fullmatch(t) for t in tags):
                raise ValueError(f"{name} {key}: expected question and a final #tag line")
            if re.search(r"^(?:#{1,6}\s|#[a-z0-9])", text, re.M):
                raise ValueError(f"{name} {key}: unexpected heading or extra tag line")
            if len(set(tags)) != len(tags):
                raise ValueError(f"{name} {key}: repeated tag")
            questions[number] = Question(number, text.strip(), tags, name)
    if not questions:
        raise ValueError("No questions found in the question packages")
    return [questions[i] for i in sorted(questions)]


def link(src, dst):
    return quote(os.path.relpath(dst, src.parent))


def page_name(page):
    return CORE / f"browse/q{page * PAGE + 1:03d}.md" if page else Path("questions.md")


def markdown(questions):
    pages, by_tag = defaultdict(list), defaultdict(list)
    for q in questions:
        pages[q.page].append(q)
        for tag in q.tags:
            by_tag[tag].append(q)
    # Fixed numeric boundaries keep links intact across file moves and insertions.
    order = sorted(pages.keys() | {0})
    directory = CORE / "tags.md"
    for i, page in enumerate(order):
        path = page_name(page)
        nav = [f"[wkdim]({link(path, Path('README.md'))})", f"[Tags]({link(path, directory)})"]
        if i:
            nav.append(f"[← Previous]({link(path, page_name(order[i - 1]))})")
        if i + 1 < len(order):
            nav.append(f"[Next →]({link(path, page_name(order[i + 1]))})")
        out = ["# Questions", " · ".join(nav)]
        for q in pages[page]:
            anchor = f'<a name="{q.key.lower()}"></a>'
            target = f"{link(path, q.path)}#{q.key.lower()}"
            tags = " · ".join(f"[{t}]({link(path, directory)}{t})" for t in q.tags)
            out.extend([f"{anchor}[{q.key}]({target})　{tags}", q.text])
        yield path, (GENERATED if page else "") + "\n\n".join(out) + "\n"
    index = ["# Tags", "[wkdim](../../README.md) · [Questions](../../questions.md)"]
    # Keep the common case on the tag index, even as a few tags grow very large.
    for tag, members in sorted(by_tag.items()):
        chunks = [members[:PREVIEW]]
        chunks.extend(members[i:i + PAGE] for i in range(PREVIEW, len(members), PAGE))
        index.append(f'<a name="{tag[1:]}"></a>**{tag}** · {len(members)}')
        for i, chunk in enumerate(chunks):
            dest = directory if not i else CORE / f"browse/tag-{tag[1:]}-{i + 1}.md"
            links = [
                f"[{q.key}]({link(dest, page_name(q.page))}#{q.key.lower()})" for q in chunk
            ]
            if i + 1 < len(chunks):
                nxt = CORE / f"browse/tag-{tag[1:]}-{i + 2}.md"
                links.append(f"[More →]({link(dest, nxt)})")
            if i:
                heading = GENERATED + f"# {tag}\n\n[← Tags](../tags.md{tag})\n\n"
                yield dest, heading + " · ".join(links) + "\n"
            else:
                index.append(" · ".join(links))
    yield directory, "\n\n".join(index) + "\n"


def build(root, check=False, html=None):
    questions = collect(root)
    expected = dict(markdown(questions))
    browse = root / CORE / "browse"
    stale = [
        p for p in browse.glob("*.md")
        if re.fullmatch(r"(?:q\d+|tag-[a-z0-9-]+-\d+)\.md", p.name)
        and p.relative_to(root) not in expected
        and p.read_text(encoding="utf-8").startswith(GENERATED)
    ]
    changes = []
    for name, body in expected.items():
        path = root / name
        if not path.exists() or path.read_text(encoding="utf-8") != body:
            changes.append(name)
            if not check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(body, encoding="utf-8")
    if check and (changes or stale):
        raise ValueError(f"Indexes out of date: {changes + stale}")
    for path in stale:
        path.unlink()
    if html:
        rows = [[q.key, q.text, q.tags] for q in questions]
        data = json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")
        template = (HERE / "search.html").read_text(encoding="utf-8")
        html.parent.mkdir(parents=True, exist_ok=True)
        html.write_text(template.replace("/*DATA*/", data), encoding="utf-8")
    print(f"{len(questions)} questions · {len({q.path for q in questions})} files · "
          f"{len({t for q in questions for t in q.tags})} tags · highest ID {questions[-1].key}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the Markdown indexes differ")
    parser.add_argument("--html", type=Path, help="Also write an offline search page")
    args = parser.parse_args()
    try:
        build(ROOT, args.check, args.html)
    except ValueError as error:
        parser.error(str(error))
