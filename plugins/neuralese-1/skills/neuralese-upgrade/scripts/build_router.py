#!/usr/bin/env python3
"""Write ROUTER.md from router-index.json. Usage: build_router.py SKILLDIR"""
import json, sys
from pathlib import Path

def main():
    d = Path(sys.argv[1]); data = json.loads((d / 'router-index.json').read_text(encoding='utf-8'))
    out = ['# Router', '', 'Every file in this skill: what it holds, when it applies, and the order. Generated from `router-index.json`; edit that and run `scripts/build_router.py`.', '',
           '## Contents', '- Order of an upgrade', '- File table', '', '## Order of an upgrade',
           'Pipeline for the target → lenses and catalogues while diagnosing → ambition and glossary while rewriting → the current model profile → evaluation → final review.', '',
           '## File table', '| File | What it says | Load when |', '|---|---|---|']
    out += [f"| `{e['path']}` | {e['says']} | {e['when']} |" for e in data['files']]
    (d / 'ROUTER.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print(f"ROUTER.md: {len(data['files'])} files")
    return 0

if __name__ == '__main__':
    sys.exit(main())
