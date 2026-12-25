#!/usr/bin/env python3
"""Flag candidate anti-patterns and risks in a skill folder or file. Read-only. A hit is a lead, not a verdict.
Usage: scan.py TARGET [-o findings.json]   Exit: 0 ran, 1 error."""
from paths import files as public_files
from protect import SECRET
import argparse, json, re, sys
from pathlib import Path

RULES = json.loads((Path(__file__).with_name('detectors.json')).read_text(encoding='utf-8'))
for r in RULES:
    r['re'] = re.compile(r['pattern'])

def scan_file(path, rel):
    data = path.read_bytes()
    if b'\0' in data[:4096]:
        return [], True
    text = data.decode('utf-8', errors='replace')
    hits, fence = [], False
    for n, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith('```'):
            fence = not fence
        for r in RULES:
            m = r['re'].search(line)
            if not m:
                continue
            shown = '[redacted]' if SECRET.search(line) or r.get('redact') else line.strip()[:160]
            hits.append({'id': r['id'], 'severity': r['severity'], 'file': rel, 'line': n,
                         'note': r['note'], 'text': shown, 'in_code_block': fence})
    return hits, False

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('target'); ap.add_argument('-o', '--out')
    a = ap.parse_args()
    t = Path(a.target)
    if not t.exists():
        print('no such target', file=sys.stderr); return 1
    files = sorted(public_files(t))
    findings, binary = [], []
    for p in files:
        rel = p.name if t.is_file() else p.relative_to(t).as_posix()
        hits, is_bin = scan_file(p, rel)
        findings += hits
        if is_bin: binary.append(rel)
    order = {'high': 0, 'medium': 1, 'low': 2}
    findings.sort(key=lambda h: (order[h['severity']], h['file'], h['line']))
    result = {'files_scanned': len(files) - len(binary), 'not_scanned_binary': binary,
              'counts': {s: sum(h['severity'] == s for h in findings) for s in order},
              'findings': findings,
              'note': 'Pattern matches only. Read every file; absence of a hit is not safety.'}
    out = json.dumps(result, indent=2, ensure_ascii=False)
    if a.out:
        Path(a.out).write_text(out, encoding='utf-8'); print(json.dumps(result['counts']))
    else:
        print(out)
    return 0

if __name__ == '__main__':
    sys.exit(main())
