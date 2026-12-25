#!/usr/bin/env python3
"""Safely copy a skill folder or ZIP into <job>/original and inventory it. Never executes anything.
Usage: intake.py SOURCE JOBDIR [--max-files N] [--max-mb N]
Exit: 0 ok, 2 rejected, 1 usage/IO error."""
import argparse, hashlib, json, os, re, stat, sys, zipfile
from pathlib import Path, PurePosixPath

from paths import bad_name, files, require_safe, linked

def kind(path, data):
    if b'\0' in data[:4096]:
        return 'binary'
    ext = path.suffix.lower()
    if ext in {'.py', '.sh', '.ps1', '.bat', '.cmd', '.js', '.ts', '.rb'}:
        return 'script'
    if ext in {'.md', '.txt', '.mdx'}:
        return 'instructions'
    if ext in {'.json', '.yaml', '.yml', '.toml'}:
        return 'config'
    return 'other'

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('source'); ap.add_argument('job')
    ap.add_argument('--max-files', type=int, default=5000)
    ap.add_argument('--max-mb', type=int, default=200)
    a = ap.parse_args()
    src, job = Path(a.source), Path(a.job)
    out = job / 'original'
    if job.is_symlink() or (job.exists() and linked(job)) or (job.exists() and (not job.is_dir() or any(job.iterdir()))):
        print(f'refusing: {job} must be new or empty', file=sys.stderr); return 1
    if not src.exists():
        print(f'no such source: {src}', file=sys.stderr); return 1
    limit = a.max_mb * 1024 * 1024
    problems, items, total = [], [], 0
    try:
        require_safe(src)
    except (ValueError, OSError) as exc:
        print(exc, file=sys.stderr)
        return 2
    if src.is_dir():
        if job.resolve().is_relative_to(src.resolve()):
            print('job folder must be outside the source', file=sys.stderr); return 1
        try:
            for p in files(src):
                total += p.stat().st_size
                items.append((p.relative_to(src).as_posix(), p.read_bytes))
        except (ValueError, OSError) as exc:
            print(exc, file=sys.stderr)
            return 2
    elif src.suffix.lower() not in {'.zip', '.skill'}:
        why = bad_name(src.name)
        if src.is_symlink() or why: problems.append((src.name, why or 'link'))
        else:
            total = src.stat().st_size
            items.append((src.name, lambda: src.read_bytes()))
    else:
        try:
            z = zipfile.ZipFile(src)
        except zipfile.BadZipFile:
            print('rejected: not a readable ZIP', file=sys.stderr); return 2
        if len(z.infolist()) > a.max_files:
            print('too many archive members', file=sys.stderr)
            return 2
        for i in z.infolist():
            why = bad_name(i.filename)
            if stat.S_ISLNK(i.external_attr >> 16): why = 'symlink entry'
            if i.flag_bits & 1: why = 'encrypted entry'
            if i.file_size > 1_000_000 and i.file_size > 100 * max(i.compress_size, 1):
                why = 'suspicious compression ratio'
            if why: problems.append((i.filename, why)); continue
            if i.is_dir(): continue
            total += i.file_size
            items.append((i.filename.replace('\\', '/'), lambda i=i: z.read(i)))
    seen = {}
    for rel, _ in items:
        k = rel.casefold()
        if k in seen: problems.append((rel, f'duplicate or case collision with {seen[k]}'))
        seen[k] = rel
    for k in seen:
        if any(p.as_posix() in seen for p in PurePosixPath(k).parents):
            problems.append((k, 'file used as a parent folder'))
    if len(items) > a.max_files: problems.append(('*', f'more than {a.max_files} files'))
    if total > limit: problems.append(('*', f'expands to more than {a.max_mb} MB'))
    if problems:
        print(json.dumps({'status': 'rejected', 'problems': [{'path': p, 'reason': r} for p, r in problems]}, indent=2))
        return 2
    inv = []
    out.mkdir(parents=True)
    root = out.resolve()
    for rel, read in sorted(items, key=lambda t: t[0]):
        dest = (out / rel)
        if not dest.resolve().is_relative_to(root):
            print(f'rejected: {rel} escapes', file=sys.stderr); return 2
        dest.parent.mkdir(parents=True, exist_ok=True)
        data = read()
        dest.write_bytes(data)          # written without execute bits
        inv.append({'path': rel, 'kind': kind(dest, data), 'bytes': len(data),
                    'sha256': hashlib.sha256(data).hexdigest(), 'disposition': None})
    (job / 'inventory.json').write_text(json.dumps({'source': str(src), 'files': inv}, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps({'status': 'ok', 'files': len(inv), 'bytes': total, 'inventory': str(job / 'inventory.json')}))
    return 0

if __name__ == '__main__':
    sys.exit(main())
