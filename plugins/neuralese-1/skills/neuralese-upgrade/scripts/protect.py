#!/usr/bin/env python3
"""Record protected lines of an old skill and check the candidate still carries them.
Usage: protect.py extract DIR -o contract.json
       protect.py check contract.json DIR
Add hand-written items to contract.json: {"id":"C01","text":"exact phrase that must appear","must":true}
Exit: 0 all present, 3 something missing, 1 error."""
from paths import files
import argparse, json, re, sys
from pathlib import Path

CUES = re.compile(r'(?i)\b(never|must not|do not|don\'t|only (if|after|when)|approval|approve|confirm before|ask (me|the user|first)|'
                  r'secret|password|credential|licen[cs]e|attribution|copyright|schema|exactly|format:|output (only|as)|delete|overwrite|send|publish)\b'
                  r'|هرگز|نباید|اجازه|تأیید')
TEXT = {'.md', '.txt', '.mdx', '.json', '.yaml', '.yml', '.toml', '.py', '.sh', '.ps1', '.js', '.ts'}

GENERATED = {'contract.json', 'findings.json', 'inventory.json', 'upgrade-report.md'}
SECRET = re.compile(r'(?i)(sk-[A-Za-z0-9_-]{16,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|'
                    r'\b(password|passwd|secret|token|api[_-]?key)\b\s*[:=]\s*\S+)')

def norm(s):
    s = s.replace('ي', 'ی').replace('ك', 'ک')
    s = re.sub(r'^[\s>*#\-\d.)]+', '', s)
    s = re.sub(r'[*_`"]', '', s)
    return re.sub(r'\s+', ' ', s).strip().lower()

def texts(d):
    for p in sorted(files(d)):
        if p.is_file() and p.suffix.lower() in TEXT and p.name.lower() not in GENERATED:
            yield p, p.read_text(encoding='utf-8', errors='replace')

def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest='cmd', required=True)
    e = sub.add_parser('extract'); e.add_argument('dir'); e.add_argument('-o', '--out', required=True)
    c = sub.add_parser('check'); c.add_argument('contract'); c.add_argument('dir')
    a = ap.parse_args()
    if not Path(a.dir).is_dir():
        print('not a folder', file=sys.stderr); return 1
    if a.cmd == 'extract':
        items, seen = [], set()
        for p, t in texts(a.dir):
            for n, line in enumerate(t.splitlines(), 1):
                k = norm(line)
                if len(k) > 8 and CUES.search(line) and k not in seen:
                    seen.add(k)
                    item = {'id': f'P{len(items)+1:03}', 'text': line.strip(), 'must': True,
                            'source': f'{p.relative_to(a.dir).as_posix()}:{n}'}
                    if SECRET.search(line):
                        item.update(text='[redacted: line holds a secret; check it by hand at the source]', must=False, secret=True)
                    items.append(item)
        Path(a.out).write_text(json.dumps({'items': items}, indent=2, ensure_ascii=False), encoding='utf-8')
        print(f'{len(items)} candidate protected lines; review and add what patterns miss')
        return 0
    items = json.loads(Path(a.contract).read_text(encoding='utf-8'))['items']
    per = {}
    for f, t in texts(a.dir):
        per[f.relative_to(a.dir).as_posix()] = '\n'.join(norm(l) for l in t.splitlines())
    missing, moved, checked = [], [], 0
    if not any(i.get('must', True) for i in items):
        print('No required checks. Add explicit contract items before claiming preservation.')
        return 3
    for i in items:
        if not i.get('must', True): continue
        checked += 1
        want, src = norm(i['text']), i.get('source', '').rsplit(':', 1)[0]
        if not want:
            missing.append(i)
            continue
        if src and want in per.get(src, ''): continue
        found = [k for k, v in per.items() if want in v]
        if not found: missing.append(i)
        elif src: moved.append((i, found[0]))
    for i in missing:
        print(f"MISSING {i['id']} ({i.get('source', 'manual')}): {i['text']}")
    for i, where in moved:
        print(f"MOVED {i['id']} ({i['source']} -> {where}): confirm it is still loaded when needed")
    secrets = sum(bool(i.get('secret')) for i in items)
    print(f'{checked - len(missing) - len(moved)}/{checked} present in place, {len(moved)} moved, {len(missing)} missing'
          + (f', {secrets} secret line(s) to check by hand' if secrets else '')
          + '. A present line may still be negated elsewhere: read the diff.')
    return 3 if missing or moved else 0

if __name__ == '__main__':
    sys.exit(main())
