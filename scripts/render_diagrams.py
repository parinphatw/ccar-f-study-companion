#!/usr/bin/env python3
"""Render authored Mermaid blocks to local SVGs with the official Node renderer.

The pinned alpha is used only to generate checked-in images. No renderer code
is shipped to readers. Each generated image must be inspected before publishing.
"""
import hashlib
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from diagram_common import ROOT, diagrams, digest

VERSION = '13.0.0-alpha.3'
package = ROOT / 'node_modules/mermaid/package.json'
if not package.is_file() or json.loads(package.read_text())['version'] != VERSION:
    raise SystemExit(f'Run npm ci to install Mermaid.js {VERSION}.')
items = list(diagrams())
request = [{'id': f'diagram-{path.stem}-{index}', 'source': source}
           for path, index, source, title, description in items]
result = subprocess.run(['node', str(ROOT / 'scripts/render-mermaid.mjs')],
                        input=json.dumps(request), text=True, capture_output=True, check=True)
svgs = json.loads(result.stdout)
output = ROOT / 'src/diagrams'
output.mkdir(exist_ok=True)
manifest = {}
for (path, index, source, title, description), svg in zip(items, svgs, strict=True):
    filename = f'{path.stem}-{index}.svg'
    assert '<svg' in svg and '<script' not in svg, 'Unexpected renderer output'
    # Resolve the renderer's theme variables into fixed SVG attributes. These
    # are static illustrations, so modern CSS color math is unnecessary and
    # would make PDF/image viewers less compatible than the browser preview.
    svg = re.sub(r' style="max-width:[^"]*"', '', svg, count=1)
    viewbox = ET.fromstring(svg).attrib['viewBox'].split()
    width, height = float(viewbox[2]), float(viewbox[3])
    svg = svg.replace(' width="100%"', f' width="{width:g}" height="{height:g}"', 1)
    palette = {'ff': 'Arial, sans-serif', 'fs': '16px', 'mb': '#f0f3ec',
        'p': '#f0f3ec', 'nb': '#637a63', 'pb': '#637a63', 'nt': '#253428',
        'sw': '1px', 'l': '#627064', 'ah': '#627064', 'el': '#ffffff',
        'tx': '#253428', 'pt': '#253428', 'cb': '#f8f7f2', 'cs': '#637a63',
        'cw': '1px', 't': '#f8f7f2', 'tb': '#637a63', 'tc': '#253428'}
    for key, value in palette.items():
        svg = svg.replace(f'var(--_{key})', value)
    assert 'var(--' not in svg, 'New Mermaid theme variable needs a static value'
    svg += '\n'
    (output / filename).write_text(svg)
    manifest[digest(source)] = {'file': filename, 'title': title,
        'description': description, 'source': path.name, 'mermaid': VERSION,
        'svg_sha256': hashlib.sha256(svg.encode()).hexdigest()}
    print(f'Rendered {filename}')
(output / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
