# Question files

Edit any Markdown file under `questions/`. A file is just a batch. Its name and folder have no bearing on the questions inside it.

```md
## Q059

What would change my mind?

#evidence #reasoning
```

Use the next unused global number above the high-water mark. Leave old gaps alone. Use at least three digits (`Q999`, `Q1000`); retain the ID through edits and moves. Reserve retired IDs. Check for a collision when merging parallel branches.

One or more paragraphs, a blank line, then space-separated tags. Use lowercase words and hyphens. No tag registration or parent topic. Reuse spelling when you mean the same thing. Two tags on a question make it discoverable through either tag. Search for both to narrow the results.

Run `python3 tools/questions.py` to rebuild `questions.md`, `tags.md` and any `browse/` overflow pages. Commit the regenerated indexes with the edited batches. `python3 tools/questions.py --check` validates IDs, blocks and indexes. Standard library only, Python 3.10+.

`python3 tools/questions.py --html ~/Desktop/questions.html` also builds a standalone local reader. Open it directly, search for words or an ID, or select tags. The HTML is a snapshot; rebuild it after edits.

Link to `questions.md#q055`, not a batch filename. Later IDs have the same anchor in fixed 100-number pages, e.g. `browse/q101.md#q174`. Each index entry links to its editable block. The generated pages are views, never additional copies to edit.
