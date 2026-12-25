"""Offline provenance and coverage checks for an upgrade ledger."""
from datetime import date
import json
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import urlsplit


def require(value, message):
    if not value:
        raise ValueError(message)


def locator(value):
    if re.fullmatch(r'internal:[\w./-]+', value):
        return
    url = urlsplit(value)
    require(url.scheme == 'https' and url.hostname and not url.username
            and not re.search(r'\s', value), f'invalid locator {value}')


def fields(obj, keys):
    for key in keys.split():
        require(isinstance(obj[key], str) and obj[key].strip(), f'missing {key}')


def audit(data):
    ids, result = set(), {}
    require(data['targets'], 'no targets')
    for t in data['targets']:
        fields(t, 'name primary checked capability constraint fallback')
        name = t['name']
        require(name not in result, 'duplicate target')
        locator(t['primary'])
        date.fromisoformat(t['checked'])
        lo, hi, breadth = (t[k] for k in ('minimum', 'maximum', 'publishers'))
        require(all(type(i) is int for i in (lo, hi, breadth))
                and 0 <= lo <= hi and 0 <= breadth <= hi, 'invalid bounds')
        texts, links, sources = set(), set(), set()
        for e in t['examples']:
            fields(e, 'id locator publisher origin use example check')
            locator(e['locator'])
            require(e['id'] not in ids, 'duplicate id ' + e['id'])
            ids.add(e['id'])
            norm = unicodedata.normalize('NFKC', e['example']).casefold()
            norm = re.sub(r'[\W_]+', '', norm)
            require(norm and norm not in texts, 'duplicate or empty example ' + e['id'])
            require(e['locator'] not in links, 'reused locator ' + e['id'])
            if e['origin'] != name:
                fields(e, 'transfer')
            texts.add(norm)
            links.add(e['locator'])
            sources.add(e['publisher'].strip().casefold())
        require(lo <= len(texts) <= hi, f'{name} has {len(texts)} examples')
        require(len(sources) >= breadth, name + ' lacks publisher diversity')
        result[name] = dict(examples=len(texts), publishers=len(sources))
    return result


if __name__ == '__main__':
    try:
        print(json.dumps(audit(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))),
                         ensure_ascii=False, indent=2))
    except (ValueError, KeyError, TypeError, OSError, IndexError, AttributeError) as exc:
        sys.exit(f'Invalid evidence ledger (pass a JSON file): {exc}')
