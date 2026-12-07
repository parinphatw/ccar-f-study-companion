#!/usr/bin/env python3
"""Verify that the public mock stays runnable, separate from book search, and free of local metadata."""
from html.parser import HTMLParser
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROUTE = 'mock-exam/form-a.html'
ITEM_FIELDS = {'id', 'scenario_id', 'select_count', 'stem', 'options', 'correct', 'rationales', 'deciding_constraint'}
SCENARIO_FIELDS = {'id', 'title', 'brief'}


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.links = set()
        self.ids = set()
        self.active = False
        self.bank = ''
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.add(a['id'])
        if tag == 'a' and 'href' in a:
            self.links.add(a['href'])
        self.active = self.active or (tag == 'script' and a.get('id') == 'bank' and a.get('type') == 'application/json')

    def handle_data(self, data):
        if self.active:
            self.bank += data

    def handle_endtag(self, tag):
        if tag == 'script':
            self.active = False


def verify():
    source, built = ROOT / 'src' / ROUTE, ROOT / 'docs' / ROUTE
    assert source.is_file() and built.is_file(), 'Form A asset missing from source or build'
    assert source.read_bytes() == built.read_bytes(), 'Published asset differs from its source'
    html = built.read_text(encoding='utf-8')
    for marker in ('file://', '/Users/', '/home/', 'ryugyu', 'Ryu’s study desk', 'ryu.ccarf.'):
        assert marker not in html, f'Local metadata in public exam: {marker!r}'
    page = Page(html)
    assert page.ids >= {'bank', 'submit', 'prev', 'next', 'question', 'score', 'wrongOnly'}
    bank = json.loads(page.bank)
    assert set(bank) == {'items', 'scenarios'}, 'Unexpected public bank fields'
    items, scenarios = bank['items'], bank['scenarios']
    assert [q['id'] for q in items] == [f'Q{i:02d}' for i in range(1, 61)], 'Expected the 60 original questions in order'
    assert len(scenarios) == len({s['id'] for s in scenarios}) == 4
    assert all(set(s) == SCENARIO_FIELDS for s in scenarios)
    for item in items:
        assert set(item) == ITEM_FIELDS
        assert item['scenario_id'] in {s['id'] for s in scenarios}
        assert 1 <= item['select_count'] == len(item['correct']) == len(set(item['correct']))
        assert set(item['correct']) <= set(item['options']) == set(item['rationales'])
    for entry in ('mock-exam.html', 'case-practice.html'):
        book_page = Page((ROOT / 'docs' / entry).read_text(encoding='utf-8'))
        assert ('mock-exam.html' if entry == 'case-practice.html' else ROUTE) in book_page.links, f'Missing exam link in {entry}'
    search_indexes = list((ROOT / 'docs').glob('searchindex-*.js'))
    assert len(search_indexes) == 1, 'Expected one generated search index'
    assert 'deciding_constraint' not in search_indexes[0].read_text(encoding='utf-8'), 'The raw answer bank entered book search'
    print('PASS: 60-question Form A asset, 4 scenarios, public field allowlist, guide links, and separate search index.')


if __name__ == '__main__':
    verify()
