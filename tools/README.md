# Question files

Keep a question in one Markdown file in `pkg/sosc`, `pkg/stem`, `pkg/huma` or `pkg/misc`. Start with `questions.md` or add a new batch. All `.md` files in those trees except `README.md` are indexed. An optional `# Questions` title may precede the first block. Keep indexes and other shared material in `pkg/core`.

```md
## Q187

What would change my mind?

#evidence #reasoning
```

Use the next unused global number above the high-water mark. Leave old gaps alone. Use at least three digits (`Q999`, `Q1000`); retain the ID through edits and moves. Reserve retired IDs. Check for a collision when merging parallel branches.

One or more paragraphs, a blank line, then space-separated tags. Use lowercase words and hyphens. No tag registration or parent topic. Reuse spelling when you mean the same thing. Two tags on a question make it discoverable through either tag. Search for both to narrow the results.

Run `python3 tools/questions.py` to rebuild the public `questions.md`, `pkg/core/tags.md` and any `pkg/core/browse/` overflow pages. Commit the regenerated indexes with the edited batches. `python3 tools/questions.py --check` validates IDs, blocks and indexes. Standard library only, Python 3.10+.

`python3 tools/questions.py --html ~/Desktop/questions.html` also builds a standalone local reader. Open it directly, search for words or an ID, or select tags. The HTML is a snapshot; rebuild it after edits.

Link to `questions.md#q055`, not a batch filename. Later IDs have the same anchor in fixed 100-number pages, e.g. `pkg/core/browse/q101.md#q174`. Each index entry links to its editable block. Moving a block between folders never changes its ID or its index link. The generated pages are views, never additional copies to edit.

## Economics qsets

The 50 existing economics IDs anchor the card versions in `pkg/sosc/econ/`. Edit `wordings.txt` for the two short forms, `qsets.txt` for their groupings and `reserve.txt` for the five styles of transfer question. Each wording has its own level. A suffix like `b` is a wording, not a new question number.

Run `python3 tools/build_qsets.py` to rebuild the GitHub view, offline readers and `pkg/core/qsets/econ/index.json`. Use `--check` to verify them. To also rebuild the duplex PDFs, run `uv run --no-project --with playwright python tools/build_qsets.py --pdf` with Chrome installed. The short edition must cover each family once. All qsets contain 2, 4 or 8 questions.
