# CCAR-F Study Companion

An unofficial, independent study companion for Claude Certified Architect Foundations. Clear explanations, fictional worked examples, Mermaid diagrams, recall questions, worked answers, and an objective coverage map. Not affiliated with or endorsed by Anthropic. No promise of exam results.

Read: https://parinphatw.github.io/ccar-f-study-companion/

## Build the book

Requires Python 3.10+ and mdBook 0.5.4 (MPL-2.0): https://github.com/rust-lang/mdBook/releases/tag/v0.5.4

Run `mdbook build` from this directory, then `touch docs/.nojekyll`. Output is committed to `docs/` for GitHub Pages branch publishing. Run `mdbook serve` for local preview. Run `python3 scripts/check_book.py` to check local links, diagram manifests, and example structure.

The Mermaid preprocessor uses checked-in SVGs. An ordinary book build does not need Node.js, a browser, internet access, or a remote diagram service. It fails if a Mermaid source block has no matching rendered SVG.

## Update the interactive mock exam

The explanatory chapter is `src/mock-exam.md`. The exam itself is a separate self-contained HTML asset under `src/mock-exam/`, so the guide's search does not include its embedded answer key. To import a new verified standalone build of Form A, run `python3 scripts/import_mock_exam.py /path/to/ccar-f-form-a.html`, rebuild the book as above, and run `python3 scripts/check_mock_exam.py`. The importer retains the playable questions and explanations but excludes internal source annotations and local metadata.

## Edit and render diagrams

1. Edit the fenced `mermaid` block in the chapter Markdown. Include one-line `accTitle:` and `accDescr:` fields, which become the accessible image description and caption.
2. With Node.js 20 or newer, install the pinned rendering dependency with `npm ci` (Mermaid.js 13.0.0-alpha.3).
3. Run `python3 scripts/render_diagrams.py`, then `mdbook build` and the checks above.

The official Node renderer is pinned to an alpha release to support browser-free generation. It is used only as a development tool: inspect every generated image before committing it, and do not load this alpha in a production application. No browser or DOM shim is required. The published site contains SVGs and the official PNG, not Mermaid's browser bundle. No analytics, login, backend, or CDN dependency is added.

## Content and sources

See the Sources and further reading chapter for attribution and version caveats. The official exam PDF is linked, not redistributed. Original objective wording and existing source references are preserved.

The official MCP overview image is reproduced under the documentation's CC BY 4.0 license, with nearby attribution and alternative text. Details and the pinned source license are recorded in THIRD-PARTY-NOTICES.md and third-party/. Other external guide prose, diagrams, or code have not been copied. Public access alone does not grant permission to redistribute third-party content.
