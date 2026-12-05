#!/usr/bin/env python3
"""Offline checks for the generated mdBook and its local assets."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from diagram_common import ROOT, diagrams, digest

class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids = []
        self.links = []
        self.anchors = []
        self.anchor = None
        self.images = []
        self.cards = 0
        self.figures = 0
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'): self.ids.append(a['id'])
        if tag == 'a' and a.get('href'):
            self.links.append(a['href'])
            self.anchor = (a['href'], [])
        if tag in ('script', 'img') and a.get('src'): self.links.append(a['src'])
        if tag == 'link' and a.get('href'): self.links.append(a['href'])
        if tag == 'img': self.images.append(a)
        if tag == 'section' and 'worked-example' in a.get('class', '').split(): self.cards += 1
        if tag == 'figure' and 'concept-diagram' in a.get('class', '').split(): self.figures += 1
    def handle_data(self, data):
        if self.anchor is not None:
            self.anchor[1].append(data)
    def handle_endtag(self, tag):
        if tag == 'a' and self.anchor is not None:
            href, label = self.anchor
            self.anchors.append((href, ''.join(label)))
            self.anchor = None

errors = []
manifest = json.loads((ROOT/'src/diagrams/manifest.json').read_text())
for path, i, source, title, description in diagrams():
    entry = manifest.get(digest(source))
    if not entry:
        errors.append(f'{path.name}: missing diagram manifest entry')
        continue
    data = (ROOT/'src/diagrams'/entry['file']).read_bytes()
    if hashlib.sha256(data).hexdigest() != entry.get('svg_sha256'):
        errors.append(f'{entry["file"]}: SVG hash mismatch')
    svg = ET.fromstring(data)
    if 'viewBox' not in svg.attrib or 'var(--' in data.decode():
        errors.append(f'{entry["file"]}: invalid or unresolved SVG')
    if '<script' in data.decode() or '<foreignObject' in data.decode():
        errors.append(f'{entry["file"]}: unexpected active/HTML content')

pages = {p: Page(p.read_text()) for p in (ROOT/'docs').glob('*.html')}
searchers = sorted((ROOT/'docs').glob('searcher-*.js'))
if len(searchers) != 1:
    errors.append('Expected one generated search loader')
else:
    indexes = set(re.findall(r"['\"](searchindex-[\w-]+\.js)['\"]", searchers[0].read_text()))
    if not indexes:
        errors.append(f'{searchers[0].name}: no generated search index reference')
    for index in sorted(indexes):
        if not (searchers[0].parent/index).is_file():
            errors.append(f'{searchers[0].name}: missing search index {index}')
for path, page in pages.items():
    # mdBook's combined print chapter deliberately repeats headings from chapters.
    if path.name != 'print.html' and len(page.ids) != len(set(page.ids)):
        errors.append(f'{path.name}: duplicate HTML IDs')
    for a in page.images:
        if not a.get('alt'): errors.append(f'{path.name}: image lacks alt text')
    if 'language-mermaid' in path.read_text():
        errors.append(f'{path.name}: unrendered Mermaid code block')
    for href in page.links:
        parsed = urlsplit(href)
        if parsed.scheme or parsed.netloc: continue
        target = (path.parent/unquote(parsed.path)).resolve() if parsed.path else path
        if target.is_dir(): target /= 'index.html'
        if not target.exists():
            errors.append(f'{path.name}: missing local target {href}')
        elif parsed.fragment and target in pages and unquote(parsed.fragment) not in pages[target].ids:
            errors.append(f'{path.name}: missing anchor {href}')

chapters = [p for p in pages if re.match(r'^\d+-',p.name)]
cards = sum(pages[p].cards for p in chapters)
figures = sum(pages[p].figures for p in chapters)
if len(chapters) != 12: errors.append('Expected 12 numbered chapters')
if cards < 12: errors.append('Every chapter needs a worked-example card')
if figures != len(manifest): errors.append('Rendered figure count does not match the manifest')
baseline = '702c620876d03267aa3b49b503fea48b060e2af4'
baseline_present = subprocess.run(['git','cat-file','-e',baseline+'^{commit}'],
                                  cwd=ROOT,capture_output=True).returncode == 0
if not baseline_present:
    print(f'WARNING: baseline {baseline[:7]} unavailable; historical anchor and source-link checks skipped.', file=sys.stderr)
previous_guide = 'https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542750%2FClaude+Certified+Architect+%E2%80%93+Foundations+Exam+Guide.pdf'
current_guide = 'https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf'
coverage_map = (ROOT/'src/official-objective-coverage-map.md').read_text()
objective_pages = dict(re.findall(r'\*\*(\d\.\d) ·[^\n]+\n(?:(?!</div>)[\s\S])*?\[Official PDF page (\d+)\]', coverage_map))
if len(objective_pages) != 30:
    errors.append('Expected 30 objective page references in the coverage map')
for p in chapters:
    if pages[p].cards < 1: errors.append(f'{p.name}: no worked example')
    if not baseline_present: continue
    # Check old anchors and contextual external links, without fetching websites.
    old = subprocess.run(['git','show',f'{baseline}:docs/{p.name}'],
                         cwd=ROOT,text=True,capture_output=True)
    if old.returncode == 0:
        before = Page(old.stdout)
        missing = set(before.ids)-set(pages[p].ids)
        if missing: errors.append(f'{p.name}: removed anchors {sorted(missing)}')
        missing_links = {u for u in before.links if u.startswith('https:')}-set(pages[p].links)
        # Validate each migrated objective and its updated physical PDF page.
        migrated = set()
        for href, label in pages[p].anchors:
            for obj in re.findall(r'\b\d\.\d\b', label):
                if obj in objective_pages and href == f'{current_guide}#page={objective_pages[obj]}':
                    migrated.add(obj)
        for href, label in before.anchors:
            if href not in missing_links or href.split('#', 1)[0] != previous_guide: continue
            objectives = set(re.findall(r'\b\d\.\d\b', label))
            if objectives - migrated:
                errors.append(f'{p.name}: missing migrated exam objectives {sorted(objectives - migrated)}')
        missing_links = {u for u in missing_links if u.split('#', 1)[0] != previous_guide}
        if missing_links: errors.append(f'{p.name}: removed contextual source links {missing_links}')
    else:
        errors.append(f'{p.name}: unable to read the historical baseline')

# A preprocessor must reject a diagram edit that has not been rendered.
probe = [{'renderer':'html'}, {'items':[{'Chapter':{'content':'```mermaid\ngraph TD\naccTitle: Stale\naccDescr: Test\nA-->B\n```','sub_items':[]}}]}]
result = subprocess.run([sys.executable,str(ROOT/'scripts/mermaid-preprocessor.py')],input=json.dumps(probe),text=True,capture_output=True)
if result.returncode == 0 or 'Missing or stale' not in result.stderr:
    errors.append('Preprocessor failed the stale-diagram rejection test')

if errors:
    print('\n'.join(errors))
    raise SystemExit(1)
history = 'retained anchors/source links' if baseline_present else 'historical checks skipped'
print(f'PASS: {len(pages)} HTML pages, 12 chapters, {cards} example cards, {figures} rendered diagrams; local links/assets, search index, alt text, {history}, SVG hashes, stale-diagram rejection.')
