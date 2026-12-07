#!/usr/bin/env python3
"""Import the tested standalone Form A build, exposing only browser-required content."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from check_mock_exam import ITEM_FIELDS, ROUTE, SCENARIO_FIELDS

ROOT = Path(__file__).resolve().parents[1]
BANK = re.compile(r'(<script type="application/json" id="bank" data-revision=")([a-f0-9]{64})(">)(.*?)(</script>)', re.DOTALL)


def once(html, before, after):
    if html.count(before) != 1:
        raise ValueError(f'Unexpected Form A template: {before!r}')
    return html.replace(before, after, 1)


def project(records, fields):
    return [{k: v for k, v in record.items() if k in fields} for record in records]


def import_page(html):
    matches = list(BANK.finditer(html))
    if len(matches) != 1:
        raise ValueError('Expected one revision-tagged Form A bank')
    match = matches[0]
    source = json.loads(match[4])
    bank = {'items': project(source['items'], ITEM_FIELDS), 'scenarios': project(source['scenarios'], SCENARIO_FIELDS)}
    raw = json.dumps(bank, ensure_ascii=True, separators=(',', ':'))
    revision = hashlib.sha256(raw.encode('ascii')).hexdigest()
    payload = raw.replace('<', r'\u003c')
    html = html[:match.start()] + match[1] + revision + match[3] + payload + match[5] + html[match.end():]
    html = once(html, '<title>', '<meta name="robots" content="noindex">\n<title>')
    html = once(html, 'Ryu’s study desk', 'Study Companion · Unofficial practice')
    html = once(html, 'ryu.ccarf.form-a.v1.', 'ccarf-companion.form-a.v1.')
    html = once(html, '<b>Offline self-study</b>', '<b>Private to this browser</b>')
    html = once(html, 'The answer key is embedded in this file’s source. The exam view is for practice, not a security boundary.',
                'The answer key is embedded in this page. Your answers are graded in this browser and aren’t sent to a server.')
    html = once(html, '<p id="storage"></p>', '<p id="storage"></p><p><a href="../mock-exam.html">Back to the Study Companion</a></p>')
    if any(marker in html for marker in ('/Users/', '/home/', 'file://', 'ryugyu')):
        raise ValueError('Local metadata remains in the public page')
    return html


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('artifact', type=Path, help='Verified HTML output from the standalone Form A build')
    args = cli.parse_args()
    public = import_page(args.artifact.read_text(encoding='utf-8'))
    target = ROOT / 'src' / ROUTE
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(public, encoding='utf-8')
    print(f'Imported Form A to src/{ROUTE}')
