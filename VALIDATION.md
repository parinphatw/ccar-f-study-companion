# Publication checks, 11 November 2026

- Converted the original companion into 18 mdBook sections, preserving original chapter prose, questions, and answers.
- Inspected source for private identifying details, local workspace paths, credentials, and confidential examples. Only fictional examples and generic configuration paths were found.
- All 26 original source URLs returned HTTP 200. Checked current Claude Code skills documentation for disable-model-invocation, user-invocable, and allowed-tools semantics; checked current structured-output documentation for output_config.format and strict tool use.
- Foundations supplementary prose license: CC BY-NC-SA 4.0; code: MIT. Professional supplementary prose: CC BY-NC-SA 4.0. No upstream prose or code imported.
- mdBook 0.5.4 build passed without warnings.
- Headless browser at 390 × 844: no horizontal overflow; chapter menu and navigation work; full-text search returns relevant results; no JavaScript errors. Desktop 1365 × 900 screenshot checked.
- These checks are not a line-by-line re-audit of every technical claim or a guarantee of current exam coverage. Use the linked official guide and product documentation as authoritative references.

## Layout and contextual-link update

- Added grouped chapter navigation, restrained typography, comfortable reading width, compact controls, and a wide-desktop “On this page” outline. Native search, themes, mobile menu, and print remain available.
- Added direct contextual documentation links and page-specific exam-guide links in 15 content files. All 30 unique external URLs returned HTTP 200 at verification time.
- mdBook 0.5.4 rebuild and `git diff --check` passed.
- Chromium checked all 19 reading pages at 390, 768, 1365, and 1536 pixels wide with no document horizontal overflow.
- Browser interaction checks passed for wide-screen outline anchors, five themes, repeated menu toggles, mobile chapter navigation, search results, browser Back/Forward, and hiding the outline in print. No JavaScript errors observed.
- Desktop and mobile screenshots visually inspected. No full assistive-technology audit was performed.

## Editorial and visual revision, 15 November 2026 (local candidate)

- Rewrote all 12 teaching chapters and the introduction for clearer first-pass reading. Broke dense explanations into short paragraphs, specific steps, and focused lists. Reorganized the objective map by domain without changing the official objective wording.
- Added 16 distinct worked-example cards with explicit takeaways, and 7 original Mermaid concept diagrams. Kept the desktop reading layout, contextual links, chapter filenames, recall questions, and all prior numbered-chapter anchors. Case-practice and answer source files are byte-for-byte unchanged from commit `702c620`.
- Reproduced one unmodified official MCP documentation image under CC BY 4.0. Verified its source and documentation license at pinned commit `0175d20f8b2c49e0402c37c37ed39ae2be47277e`, retained the license, and placed attribution and alt text next to the image. Did not copy other official images whose reuse terms were unclear.
- Generated all 7 SVGs with official Mermaid.js `13.0.0-alpha.3`, pinned strictly as a development-only Node renderer. No alpha JavaScript is shipped to readers. Resolved theme variables into fixed SVG attributes for portable display. All 7 normalized images were rasterized with resvg 2.6.2 and visually inspected: labels, arrows, and colors render legibly without clipping. Images retain natural dimensions, shrink to fit on narrow screens, and have a full-size link; print height is capped.
- mdBook 0.5.4 build passed. Python compilation, Node syntax check, and `git diff --check` passed. The offline checker passed for 22 generated HTML files, 12 numbered chapters, 16 cards, 7 diagram figures, local assets and links, alt text, original chapter anchors and contextual source URLs, exact SVG hashes, and rejection of stale/unrendered diagram edits.
- **Verification limit:** The updated full-page desktop/mobile layout and interactive theme/menu/search behavior could not be browser-tested in this execution environment. Chromium could not start due to an unavailable local socket; the managed preview could not access the local server or file URLs. No browser or security settings were changed. Earlier layout checks above describe the earlier published version, not this new candidate. A browser pass remains advisable before publication.
- Nothing was pushed or deployed during this revision. Independent mock-exam results are reported separately and were not used to change questions or answer keys.
