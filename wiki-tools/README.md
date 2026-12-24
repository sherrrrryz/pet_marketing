# wiki-tools

Turns the markdown knowledge base into the static wiki in `wiki/`. Python 3.9+, standard library only.

```bash
python3 wiki-tools/build.py
```

```bash
python3 wiki-tools/check.py
```

Open `wiki/index.html` directly; no server is needed. A build takes about 15-20 seconds for 2,700 pages. `build.py --clean` ignores the render cache. Everything in `wiki/` is generated and stale files are removed, so never edit it by hand. The domain folders (`NN-name/`, discovered automatically) are only read, never written.

## Files

| File | Role |
|---|---|
| `build.py` | Scan, link, tag, render, write reports |
| `mdlite.py` | Markdown to HTML converter. Bump `VERSION` after changing it (invalidates the cache) |
| `hubs.py` | Curated guides, business-type guides and the "Start here" path. Edit this to change them |
| `rules.py` | Which rules from `BEFORE-YOU-ACT.md` appear on which topics |
| `scripts_detect.py` | Decides which pages contain ready-made wording and get the "use the master scripts" sentence |
| `assets/` | `style.css`, `app.js` (navigation, search), `graph.js` (both graphs) |
| `check.py` | Verifies every local link and anchor in `wiki/`, and that nothing external is loaded |
| `broken-links.txt`, `reports/` | Regenerated on every build |

## How pages map

- `<type>/_overview.md` becomes the type page `<type>/index.html`; other files become `<name>.html`.
- `_taxonomy.md` becomes the domain map. `_progress.md` and `_agent-brief.md` are rendered but left out of navigation, search and backlinks.
- A folder without an overview gets a generated index.

## How linking works

1. **Explicit links** in the body, `related:` and `builds_on:` are resolved relative to the source file. Link text that is only a file path is replaced with the target's title, and a bare path in backticks becomes a link when it resolves.
2. **Repairs.** If the path is wrong, the builder tries: the domain folder named in the path, then a unique `type/file` match, then the type page when only the file is missing. Repairs are listed so the source can be fixed.
3. **Not written yet.** Anything else is shown dotted with a tooltip and listed as BROKEN. It becomes a link on the next build after the target exists.
4. **Auto-links** (dotted underline): first mention of another entry's title or type name, at most 10 per page, never in headings, code, tables heads or existing links, and only when the phrase has one possible target. Add phrases that misfire to `GENERIC_PHRASES`.
5. **Backlinks** come from all of the above; auto-link mentions are listed separately.

6. **Anecdote domains** (`ANECDOTE` in `build.py`, currently `07-community-insights`) carry a notice on every page, appear under "What groomers and owners say" on the pages and guides they relate to, and are never auto-link targets.

## Reports for the writing sessions

`broken-links.txt`, and in `reports/`: `wanted-pages.txt` (missing pages by demand), `thin-pages.txt`, `orphan-pages.txt`, `frontmatter-issues.txt`, `missing-money-section.txt`, `structure-gaps.txt`, `hub-refs.txt`, `autolinks.txt`, `summary.txt`.
