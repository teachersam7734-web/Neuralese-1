"""Shared file policy for local review jobs. Never follow links or credential paths."""
import os
import re
import stat
from pathlib import Path

PRIVATE = re.compile(r'^(?:\.env(?:\..*)?|\.netrc|\.npmrc|\.pypirc|\.ssh|\.aws|\.gnupg|\.git|id_(?:rsa|ed25519|ecdsa).*|.*\.(?:pem|key|pfx|p12)|.*(?:credentials?|secrets?|tokens?)(?:\.[^.]+)?)$', re.I)
DEVICE = re.compile(r'^(con|prn|aux|nul|com\d|lpt\d)(\.|$)', re.I)


def bad_name(name):
    parts = name.replace('\\', '/').removesuffix('/').split('/')
    if len(parts) > 40:
        return 'path too deep'
    for part in parts:
        if not part or part != part.rstrip(' .') or re.search(r'[<>:"|?*\x00-\x1f]', part):
            return 'nonportable or ambiguous path'
        if DEVICE.match(part) or PRIVATE.match(part):
            return 'reserved name or private file'
    return None


def linked(p):
    s = p.lstat()
    return stat.S_ISLNK(s.st_mode) or bool(getattr(s, 'st_file_attributes', 0) & 0x400)


def require_safe(p):
    p = Path(p)
    if linked(p) or bad_name(p.absolute().name) or not (p.is_dir() or p.is_file()):
        raise ValueError(f'not a regular public file or folder: {p}')


def files(root):
    root = Path(root)
    require_safe(root)
    if root.is_file():
        yield root
        return

    def fail(err):
        raise err

    for folder, dirs, names in os.walk(root, onerror=fail, followlinks=False):
        for name in sorted(dirs + names):
            f = Path(folder) / name
            require_safe(f)
            if bad_name(f.relative_to(root).as_posix()):
                raise ValueError(f'unsafe path: {f}')
            if f.is_file() and '__pycache__' not in f.relative_to(root).parts:
                yield f
