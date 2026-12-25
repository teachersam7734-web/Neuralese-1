"""Build deterministic plugin and skill uploads. Use --check to verify committed downloads."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'downloads'
SCRIPTS = ROOT / 'plugins/neuralese-1/skills/neuralese-upgrade/scripts'
sys.path.insert(0, str(SCRIPTS))
from paths import files


def check(ok, message):
    if not ok:
        raise SystemExit(message)


def config(p):
    return json.loads((ROOT / p).read_text(encoding='utf-8'))


def pack(entries):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as archive:
        for name, p in sorted(entries.items()):
            info = zipfile.ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, p.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(buf) as archive:
        check(archive.testzip() is None, 'ZIP integrity failure')
        check(set(archive.namelist()) == set(entries), 'ZIP member mismatch')
    return buf.getvalue()


def outputs():
    a = config('.agents/plugins/marketplace.json')
    b = config('.claude-plugin/marketplace.json')
    check(a['name'] == b['name'] == 'neuralese', 'marketplace name mismatch')
    catalog = {e['name']: e['source']['path'] for e in a['plugins']}
    check(catalog == {e['name']: e['source'] for e in b['plugins']} and
          set(catalog) == {'neuralese-1', 'image-trinity'}, 'catalog mismatch')
    for name, source in catalog.items():
        check(source == './plugins/' + name, 'unexpected source path')
        d = ROOT / source
        subprocess.run([sys.executable, '-B', '-X', 'utf8', SCRIPTS / 'validate.py', d], check=True)
        ca, cb = config(d / 'plugin.json'), config(d / '.claude-plugin/plugin.json')
        check(name == ca['name'] == cb['name'] and ca['version'] == cb['version'], name)
        pkg = {p.relative_to(d).as_posix(): p for p in files(d)
               if 'archive' not in p.relative_to(d).parts and p.suffix != '.pyc'}
        for host, manifest, parts in (
            ('chatgpt', 'plugin.json', ('skills/',)),
            ('claude', '.claude-plugin/plugin.json', ('skills/', 'agents/', 'commands/'))
        ):
            yield name + '-' + host + '.zip', pack({
                k: p for k, p in pkg.items() if k == manifest or k.startswith(parts)
            })
        for skill in sorted((d / 'skills').iterdir()):
            if not skill.is_dir():
                continue
            prefix = 'skills/' + skill.name + '/'
            yield skill.name + '.zip', pack({k[7:]: p for k, p in pkg.items() if k.startswith(prefix)})
    trinity = ROOT / 'plugins/image-trinity/skills/image-trinity'
    check(list(files(trinity)) == [trinity / 'SKILL.md'], 'Image Trinity must stand alone')
    text = (trinity / 'SKILL.md').read_text(encoding='utf-8')
    for token in ('/ASD', '/Natural-Image', '/transform', '🎨 ASD Style', '💡 Tip:', 'unretouched.'):
        check(token in text, token)
    check(re.findall(r'^(\d\d) ', text, re.M) == [f'{n:02}' for limit in (12, 16) for n in range(1, limit+1)], 'route numbering')
    check(len(re.findall(r'^\d\. — ', text, re.M)) == 8, 'portrait modules')
    check(len(text.encode()) <= 8000, 'review skill size')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    packages = dict(outputs())
    packages['SHA256SUMS'] = ''.join(f'{hashlib.sha256(data).hexdigest()}  {name}\n'
                                    for name, data in sorted(packages.items())).encode()
    for name, data in packages.items():
        p = OUT / name
        if args.check:
            check(p.read_bytes() == data, f'out of date: {name}')
        else:
            OUT.mkdir(exist_ok=True)
            p.write_bytes(data)
        print(name, len(data))


if __name__ == '__main__':
    main()
