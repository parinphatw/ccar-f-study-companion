#!/usr/bin/env python3
"""Replace Mermaid source fences with verified local SVG figures for mdBook."""
import html
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from diagram_common import ROOT, FENCE, descriptions, digest

if len(sys.argv) > 1 and sys.argv[1] == 'supports':
    raise SystemExit(0 if sys.argv[2] == 'html' else 1)

context, book = json.load(sys.stdin)
manifest = json.loads((ROOT / 'src/diagrams/manifest.json').read_text())

def figure(match):
    source = match.group(1).strip()
    entry = manifest.get(digest(source))
    if not entry or not (ROOT / 'src/diagrams' / entry['file']).is_file():
        raise RuntimeError('Missing or stale Mermaid SVG. Run python3 scripts/render_diagrams.py.')
    svg = ROOT / 'src/diagrams' / entry['file']
    if hashlib.sha256(svg.read_bytes()).hexdigest() != entry.get('svg_sha256'):
        raise RuntimeError('Modified Mermaid SVG. Regenerate diagrams to update the manifest.')
    viewbox = ET.fromstring(svg.read_bytes()).attrib['viewBox'].split()
    width, height = float(viewbox[2]), float(viewbox[3])
    title, description = descriptions(source)
    filename = html.escape(entry['file'], quote=True)
    title, description = html.escape(title), html.escape(description, quote=True)
    return (f'<figure class="concept-diagram">\n'
        f'<a class="diagram-image-link" href="diagrams/{filename}" '
        f'aria-label="Open full-size diagram: {title}">'
        f'<img src="diagrams/{filename}" alt="{description}" width="{width:g}" height="{height:g}" decoding="async"></a>\n'
        f'<figcaption><strong>{title}.</strong> {description}</figcaption>\n</figure>\n\n')

def walk(sections):
    for section in sections:
        chapter = section.get('Chapter')
        if chapter:
            chapter['content'] = FENCE.sub(figure, chapter['content'])
            walk(chapter.get('sub_items', []))

try:
    chapters = book.get('sections', book.get('items'))
    if chapters is None:
        raise ValueError('Unsupported mdBook input: expected items or sections')
    walk(chapters)
except (RuntimeError, ValueError) as error:
    print(error, file=sys.stderr)
    raise SystemExit(1)
json.dump(book, sys.stdout)
