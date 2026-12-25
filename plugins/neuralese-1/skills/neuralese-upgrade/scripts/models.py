#!/usr/bin/env python3
"""Maintain the 3-6 model profiles. The profile .md must already be written (add) before a real run.
Usage: models.py list --registry R
       models.py add --registry R --vendor anthropic|openai --id ID --released YYYY-MM-DD --file NAME.md [--dry-run]
Removes the oldest profile only when a seventh would exist. Exit: 0 ok, 1 error, 4 not added (older than all six)."""
from paths import bad_name
import argparse, datetime, json, subprocess, sys
from pathlib import Path

def main():
    ap = argparse.ArgumentParser(); s = ap.add_subparsers(dest='cmd', required=True)
    l = s.add_parser('list'); l.add_argument('--registry', required=True)
    a = s.add_parser('add')
    for f in ('registry', 'vendor', 'id', 'released', 'file'): a.add_argument('--' + f, required=True)
    a.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()
    path = Path(args.registry); reg = json.loads(path.read_text(encoding='utf-8'))
    if args.cmd == 'list':
        for p in sorted(reg['profiles'], key=lambda p: p['released']):
            print(p['released'], p['vendor'], p['id'], p['file'])
        return 0
    if args.vendor not in ('anthropic', 'openai'):
        print('only anthropic (Claude) and openai (ChatGPT) models', file=sys.stderr); return 1
    try: datetime.date.fromisoformat(args.released)
    except ValueError: print('released must be a real date', file=sys.stderr); return 1
    if any(bad_name(p['file']) or '/' in p['file'] or chr(92) in p['file'] or not p['file'].endswith('.md') for p in reg['profiles']):
        print('invalid registry filename', file=sys.stderr)
        return 1
    if bad_name(args.file) or chr(92) in args.file or Path(args.file).name != args.file or not args.file.endswith('.md'):
        print('file must be a bare .md name', file=sys.stderr); return 1
    if any(p['id'] == args.id or p['file'] == args.file for p in reg['profiles']):
        print('already present: no change'); return 0
    if any(x['id'] == args.id for x in reg.get('excluded', [])):
        print('listed as excluded; remove that entry first if access has changed', file=sys.stderr); return 1
    new = {'vendor': args.vendor, 'id': args.id, 'released': args.released, 'file': args.file}
    profiles = reg['profiles'] + [new]; removed = None
    if len(profiles) > reg['max_profiles']:
        # oldest release goes; on a tie the incumbent stays
        removed = min(profiles, key=lambda p: (p['released'], 0 if p is new else 1, p['id']))
        if removed is new:
            print('not added: older than every current profile'); return 4
        profiles.remove(removed)
    print(f'add {args.id}' + (f'; remove {removed["id"]} ({removed["file"]})' if removed else ''))
    if args.dry_run:
        print('dry run: nothing written'); return 0
    if not (path.parent / args.file).is_file():
        print(f'write {args.file} first', file=sys.stderr); return 1
    if removed and (path.parent / removed['file']).is_file():
        archive = path.parent.parent / 'archive'; archive.mkdir(exist_ok=True)
        if (archive / removed['file']).exists():
            print('archive already exists', file=sys.stderr)
            return 1
        (path.parent / removed['file']).replace(archive / removed['file'])
        print(f'archived to {archive / removed["file"]}')
    reg['profiles'] = sorted(profiles, key=lambda p: (p['released'], p['id']))
    reg['known_not_included'] = [x for x in reg.get('known_not_included', []) if x['id'] != args.id]
    tmp = path.with_suffix('.tmp'); tmp.write_text(json.dumps(reg, indent=2), encoding='utf-8'); tmp.replace(path)
    index = path.parent.parent / 'router-index.json'
    if index.is_file():
        data = json.loads(index.read_text(encoding='utf-8'))
        drop = {f'latest-models/{args.file}'} | ({f'latest-models/{removed["file"]}'} if removed else set())
        data['files'] = [e for e in data['files'] if e['path'] not in drop]
        data['files'].append({'path': f'latest-models/{args.file}', 'says': f'{args.id} notes', 'when': 'That model is in use'})
        index.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding='utf-8')
        subprocess.run([sys.executable, '-B', str(Path(__file__).with_name('build_router.py')), str(path.parent.parent)], check=True)
    print('registry and router updated')
    return 0

if __name__ == '__main__':
    sys.exit(main())
