"""Shared parsing for local, pre-rendered Mermaid figures."""
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r'^```mermaid[ \t]*\n(.*?)^```[ \t]*(?=\n|$)', re.M | re.S)

def digest(source):
    return hashlib.sha256(source.strip().encode()).hexdigest()

def descriptions(source):
    title = re.search(r'^\s*accTitle:\s*(.+)$', source, re.M)
    description = re.search(r'^\s*accDescr:\s*(.+)$', source, re.M)
    if not title or not description:
        raise ValueError('Every Mermaid diagram needs one-line accTitle and accDescr fields.')
    return title.group(1).strip(), description.group(1).strip()

def diagrams():
    for path in sorted((ROOT / 'src').glob('*.md')):
        for index, match in enumerate(FENCE.finditer(path.read_text()), 1):
            source = match.group(1).strip()
            title, description = descriptions(source)
            yield path, index, source, title, description
