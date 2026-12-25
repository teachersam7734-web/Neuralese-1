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


def build_catalog(trinity):
    rows = []
    subjects = set()
    for key, prefix in [('nano', 'NB'), ('gpt', 'GP'), ('mid', 'MJ'), ('seed', 'SD'), ('zimg', 'ZI')]:
        refs = trinity / 'references'
        guide = (refs / (key + '.md')).read_text(encoding='utf-8')
        model = guide.splitlines()[0][2:]
        check('https://' in guide and len(guide.split()) >= 400, 'incomplete guide ' + key)
        data = (refs / (key + '-prompts.md')).read_text(encoding='utf-8')
        parts = data.split('\n## ')[1:]
        check(100 <= len(parts) <= 300, 'library count ' + model)
        links, publishers = set(), set()
        for i, block in enumerate(parts, 1):
            title, attribution, body, setup = block.strip().split('\n\n')
            code, category = title.split(' · ')
            check(code == f'{prefix}-{i:03}', code)
            match = re.match(r'\[([^]]+) example\]\((https://github.com/[^)]+/blob/[0-9a-f]{40}/[^)]+)\) · (.*)', attribution)
            check(match, 'unversioned source ' + code)
            publisher, url, credit = match.groups()
            check(url not in links, 'duplicate source ' + code)
            links.add(url)
            publishers.add(publisher)
            credit = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', credit)
            check(body.startswith('```text\n') and body.endswith('\n```'), code)
            prompt = body.splitlines()[1]
            subject = re.sub(r'\W', '', prompt.split('. ')[0].casefold())
            check(subject not in subjects and len(prompt.split()) >= 50, 'duplicate or short ' + code)
            subjects.add(subject)
            if key == 'mid':
                check(prompt.endswith('--v 9'), 'missing V9 suffix ' + code)
            if 'GPT Image 2.5' in credit:
                check('adapted for GPT Image 2.6' in credit, code)
            rows.append(dict(id=code, model=model, kind=category, credit=credit, source=url,
                             publisher=publisher, prompt=prompt, check=setup))
        check(len(publishers) >= 2, 'too few publishers ' + key)
    return (json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + '\n').encode()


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
        subprocess.run([sys.executable, '-B', '-X', 'utf8', SCRIPTS / 'validate.py', d, '--upgraded'], check=True)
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
    check(list(trinity.rglob('SKILL.md')) == [trinity / 'SKILL.md'], 'one entry point')
    catalog_data = build_catalog(trinity)
    check('Expert Persona' in (trinity / 'SKILL.md').read_text(encoding='utf-8'), 'missing expert')
    text = (trinity / 'SKILL.md').read_text(encoding='utf-8')
    for token in ('/ASD', '/Natural-Image', '/transform', '🎨 ASD Style', '💡 Tip:', 'unretouched.'):
        check(token in text, token)
    check(re.findall(r'^(\d\d) ', text, re.M) == [f'{n:02}' for limit in (12, 16) for n in range(1, limit+1)], 'route numbering')
    check(len(re.findall(r'^\d\. — ', text, re.M)) == 8, 'portrait modules')
    check(len(text.encode()) <= 8000, 'review skill size')
    yield 'catalog.json', catalog_data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    packages = dict(outputs())
    catalog = packages.pop('catalog.json')
    target = ROOT / 'docs/prompts/catalog.json'
    if args.check:
        check(target.read_bytes() == catalog, 'prompt browser is out of date')
    else:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(catalog)
    print('Browser records', len(json.loads(catalog)))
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
