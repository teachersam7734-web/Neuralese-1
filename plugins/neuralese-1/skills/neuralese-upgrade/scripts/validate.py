#!/usr/bin/env python3
"""Validate a skill folder: frontmatter, size, links, JSON, Python syntax, code fences and, if present, router and model registry.
Usage: validate.py SKILLDIR [--any-name] [--upgraded]   Exit: 0 pass, 1 errors."""
from paths import files
import argparse, json, re, subprocess, sys
from pathlib import Path

def frontmatter(text):
    m = re.match(r'^---\r?\n(.*?)\r?\n---\r?\n', text, re.S)
    if not m: return None, text
    data, key = {}, None
    for line in m.group(1).splitlines():
        k = re.match(r'^([A-Za-z_-]+):\s*(.*)$', line)
        if k:
            key = k.group(1); data[key] = k.group(2).strip().strip('"\'')
        elif key and line.startswith((' ', '\t')):
            data[key] = (data[key].lstrip('>|') + ' ' + line.strip()).strip()
    return data, text[m.end():]

def plugin(d, upgraded):
    bad = 0
    for m in ('.claude-plugin/plugin.json', 'plugin.json'):
        if (d / m).is_file():
            try:
                if not json.loads((d / m).read_text(encoding='utf-8')).get('name'): print(f'ERROR {m}: no name'); bad += 1
            except ValueError as e:
                print(f'ERROR {m}: {e}'); bad += 1
    for f in sorted((d / 'agents').glob('*.md')):
        fm, body = frontmatter(f.read_text(encoding='utf-8'))
        if not fm or not fm.get('name') or not fm.get('description') or not body.strip():
            print(f'ERROR agents/{f.name}: needs name, description and body'); bad += 1
    skills = sorted(x.parent for x in (d / 'skills').glob('*/SKILL.md'))
    for sk in skills:
        print(f'-- skill {sk.name}')
        bad += subprocess.run([sys.executable, '-B', __file__, str(sk)] + (['--upgraded'] if upgraded else [])).returncode != 0
    if not skills and not list((d / 'agents').glob('*.md')): print('ERROR plugin has no skills or agents'); bad += 1
    print('PLUGIN PASS' if not bad else f'PLUGIN FAIL ({bad})')
    return 1 if bad else 0

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('dir'); ap.add_argument('--any-name', action='store_true')
    ap.add_argument('--upgraded', action='store_true', help='require an embedded Expert Persona section')
    a = ap.parse_args()
    try:
        list(files(a.dir))
    except (ValueError, OSError) as exc:
        print(f'ERROR {exc}')
        return 1
    d = Path(a.dir).resolve()
    errors, warnings = [], []
    main_file = d / 'SKILL.md'
    if not main_file.is_file() and any((d / m).is_file() for m in ('.claude-plugin/plugin.json', 'plugin.json')):
        return plugin(d, a.upgraded)
    if not main_file.is_file():
        print('ERROR no SKILL.md'); return 1
    text = main_file.read_text(encoding='utf-8')
    fm, body = frontmatter(text)
    if fm is None: errors.append('SKILL.md has no frontmatter'); fm = {}
    if a.upgraded:
        # A structure check only. Review the actual drafting decisions and repairs separately.
        prose = re.sub(r'^\x60{3}.*?^\x60{3}[^\n]*', '', body, flags=re.M | re.S)
        marker = re.search(r'^(?:#{1,6} +Expert Persona|<!-- expert-persona -->)[ \t]*$', prose, re.M | re.I)
        section = re.split(r'^#{1,6} ', prose[marker.end():], maxsplit=1, flags=re.M)[0] if marker else ''
        if not section.strip():
            errors.append('missing or empty Expert Persona in upgraded skill')
    name, desc = fm.get('name', ''), fm.get('description', '')
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', name) or len(name) > 64: errors.append(f'bad name: {name!r}')
    elif name != d.name and not a.any_name: warnings.append(f'name {name!r} differs from folder {d.name!r}')
    if re.search(r'anthropic|claude', name): errors.append('reserved word in name')
    if not 1 <= len(desc) <= 1024: errors.append(f'description length {len(desc)} (1-1024)')
    if re.search(r'<[^>]+>', desc): errors.append('XML-like tag in description')
    if not body.strip(): errors.append('empty body')
    if len(text.splitlines()) > 500: warnings.append('SKILL.md over 500 lines')
    if len(text.encode()) > 8000: warnings.append('SKILL.md over 8,000 bytes (check target host limits)')
    for p in sorted(d.rglob('*')):
        if not p.is_file() or 'archive' in p.relative_to(d).parts: continue
        rel = p.relative_to(d).as_posix()
        if p.suffix == '.json':
            try: json.loads(p.read_text(encoding='utf-8'))
            except ValueError as e: errors.append(f'{rel}: invalid JSON ({e})')
        if p.suffix == '.py':
            try: compile(p.read_text(encoding='utf-8'), rel, 'exec')
            except SyntaxError as e: errors.append(f'{rel}: {e}')
        if p.suffix != '.md': continue
        t = p.read_text(encoding='utf-8')
        if len(re.findall(r'^\s*```', t, re.M)) % 2: errors.append(f'{rel}: unbalanced code fence')
        prose = re.sub(r'```.*?```', '', t, flags=re.S)
        for ref in re.findall(r'`((?:frameworks|pipelines|references|assets|scripts|latest-models)/[^`\n*<>{}]+?\.(?:md|py|json|yaml))`', prose):
            if not (p.parent / ref).exists() and not (d / ref).exists(): errors.append(f'{rel}: missing file {ref}')
        for link in re.findall(r'\]\((?!https?:|mailto:|#)([^)\s]+)\)', prose):
            target = (p.parent / link.split('#')[0]).resolve()
            if not target.is_relative_to(d) or not target.exists(): errors.append(f'{rel}: broken link {link}')
    index = d / 'router-index.json'
    if index.is_file():
        listed = {e['path'] for e in json.loads(index.read_text(encoding='utf-8'))['files']}
        actual = {p.relative_to(d).as_posix() for p in d.rglob('*') if p.is_file() and not {'__pycache__', 'archive'} & set(p.relative_to(d).parts)}
        for x in sorted(actual - listed): errors.append(f'not indexed in router: {x}')
        for x in sorted(listed - actual): errors.append(f'router lists missing file: {x}')
    reg = d / 'latest-models' / '_registry.json'
    if reg.is_file():
        r = json.loads(reg.read_text(encoding='utf-8'))
        listed = {x['file'] for x in r['profiles']}
        actual = {p.name for p in reg.parent.glob('*.md')}
        if listed != actual: errors.append(f'registry and latest-models differ: {listed ^ actual}')
        if not r['min_profiles'] <= len(actual) <= r['max_profiles']:
            errors.append(f'{len(actual)} model profiles; need {r["min_profiles"]}-{r["max_profiles"]}')
    for w in warnings: print('WARN ', w)
    for e in errors: print('ERROR', e)
    print('PASS' if not errors else f'FAIL ({len(errors)})')
    return 1 if errors else 0

if __name__ == '__main__':
    sys.exit(main())
