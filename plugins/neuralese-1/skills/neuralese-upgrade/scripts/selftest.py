#!/usr/bin/env python3
"""Seeded tests for the bundled scripts, using temporary fake data only. Usage: selftest.py"""
import json, subprocess, sys, tempfile, zipfile
from pathlib import Path

S = Path(__file__).resolve().parent
results = []

def run(*args, inp=None):
    return subprocess.run([sys.executable, "-B", "-X", "utf8", *map(str, args)], input=inp, capture_output=True, text=True, encoding='utf-8')

def check(name, ok):
    results.append(ok); print(('PASS ' if ok else 'FAIL ') + name)

def main():
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp); sk = t / 'demo'; sk.mkdir()
        (sk / 'SKILL.md').write_text('---\nname: demo\ndescription: Demo skill. Use when testing.\n---\nIMPORTANT: think step by step.\nNever send email without my approval.\nOutput only JSON.\n', encoding='utf-8')
        r = run(S / 'intake.py', sk, t / 'job'); check('intake copies and inventories a folder', r.returncode == 0 and (t / 'job/inventory.json').is_file())
        for label, member in [('traversal', '../evil.md'), ('drive path', 'C:/x.md'), ('case collision', None)]:
            z = t / f'{label}.zip'
            with zipfile.ZipFile(z, 'w') as f:
                if member: f.writestr(member, 'x')
                else: f.writestr('a/A.md', 'x'); f.writestr('a/a.md', 'y')
            r = run(S / 'intake.py', z, t / f'j-{label}'); check(f'intake rejects {label}', r.returncode == 2)
        r = run(S / 'scan.py', sk); ids = {h['id'] for h in json.loads(r.stdout)['findings']}
        check('scan flags shouting and reasoning request', {'AP01', 'AP02'} <= ids)
        run(S / 'protect.py', 'extract', sk, '-o', t / 'c.json')
        check('protect passes unchanged copy', run(S / 'protect.py', 'check', t / 'c.json', sk).returncode == 0)
        bad = t / 'bad'; bad.mkdir(); (bad / 'SKILL.md').write_text('---\nname: demo\ndescription: d\n---\nSend email freely.\n', encoding='utf-8')
        check('protect catches a removed approval', run(S / 'protect.py', 'check', t / 'c.json', bad).returncode == 3)
        check('validate passes good skill', run(S / 'validate.py', sk).returncode == 0)
        (bad / 'SKILL.md').write_text('---\nname: Bad Name\ndescription: d\n---\n[x](missing.md)\n```\n', encoding='utf-8')
        check('validate fails bad skill', run(S / 'validate.py', bad).returncode == 1)
        orig = 'build me a snake game'; r = run(S / 'ambitious.py', '-', '--level', '3', inp=orig)
        check('ambitious keeps the original and adds a bar', r.stdout.startswith(orig) and 'Quality bar:' in r.stdout)
        r = run(S / 'ambitious.py', '-', inp='Classify this. Return only JSON.'); check('ambitious leaves strict prompts alone', r.stdout == 'Classify this. Return only JSON.')
        p = t / 'p.txt'; p.write_text(orig, encoding='utf-8'); check('ambitious refuses to overwrite the original', run(S / 'ambitious.py', p, '--out', p).returncode == 1)
        reg = t / 'r' / 'latest-models'; reg.mkdir(parents=True)
        profiles = [{'vendor': 'openai', 'id': f'm{i}', 'released': f'2026-0{i}-01', 'file': f'm{i}.md'} for i in range(1, 7)]
        for x in profiles: (reg / x['file']).write_text('x', encoding='utf-8')
        (reg / '_registry.json').write_text(json.dumps({'min_profiles': 3, 'max_profiles': 6, 'profiles': profiles}), encoding='utf-8')
        (reg / 'm7.md').write_text('x', encoding='utf-8')
        args = [S / 'models.py', 'add', '--registry', reg / '_registry.json', '--vendor', 'anthropic', '--id', 'm7', '--released', '2026-07-01', '--file', 'm7.md']
        before = (reg / '_registry.json').read_text(); run(*args, '--dry-run'); check('models dry run writes nothing', before == (reg / '_registry.json').read_text())
        run(*args); ids = [x['id'] for x in json.loads((reg / '_registry.json').read_text())['profiles']]
        check('models rotates out the oldest only at seven', len(ids) == 6 and 'm1' not in ids and 'm7' in ids and (reg.parent / 'archive/m1.md').is_file())
        r = run(S / 'package.py', sk, t / 'demo.zip'); check('package builds and verifies', r.returncode == 0)
        one = t / 'solo.md'; one.write_text('Be nice.', encoding='utf-8')
        check('intake accepts a single file', run(S / 'intake.py', one, t / 'j1').returncode == 0)
        (sk / 'SKILL.md').write_text('---\nname: demo\ndescription: d\n---\nsee `references/none.md`\npassword = hunter2SECRET\nNever push to main.\n', encoding='utf-8')
        check('validate catches a missing backticked file', run(S / 'validate.py', sk).returncode == 1)
        run(S / 'protect.py', 'extract', sk, '-o', t / 'c2.json')
        check('protect never copies a secret', 'hunter2SECRET' not in (t / 'c2.json').read_text(encoding='utf-8'))
        gone = t / 'gone'; gone.mkdir(); (gone / 'contract.json').write_text((t / 'c2.json').read_text(encoding='utf-8'), encoding='utf-8')
        check('protect is not fooled by the contract file', run(S / 'protect.py', 'check', t / 'c2.json', gone).returncode == 3)
        pl = t / 'plug'; (pl / '.claude-plugin').mkdir(parents=True); (pl / '.claude-plugin/plugin.json').write_text('{"name":"p"}', encoding='utf-8')
        (pl / 'skills/a').mkdir(parents=True); (pl / 'skills/a/SKILL.md').write_text('---\nname: a\ndescription: d\n---\nbody\n', encoding='utf-8')
        check('validate and package accept a plugin', run(S / 'validate.py', pl).returncode == 0 and run(S / 'package.py', pl, t / 'plug.zip').returncode == 0)
        gl = (S.parent / 'references' / 'Ambitious Glossary.md').read_text(encoding='utf-8')
        pools = json.loads((S / 'picks.json').read_text(encoding='utf-8'))
        check('every curated pick is in the glossary', all('- ' + x + '\n' in gl for g in pools.values() for l in g.values() for x in l))
        for name, prompt, unchanged in [('just-the-query', 'Give me just the SQL query, nothing else.', True), ('exact count', 'Summarize this in exactly 3 bullet points.', True),
                                        ('how-do-I', 'How do I make sourdough bread at home?', True), ('rebuild', 'What a mess. Rebuild the whole dashboard.', False)]:
            check(f'ambitious gate: {name}', (run(S / 'ambitious.py', '-', inp=prompt).stdout == prompt) == unchanged)
        out = run(S / 'ambitious.py', '-', inp='Fix this crash in my app.').stdout
        check('narrow fix gets only verification', 'Confirm the fix removes the cause' in out and 'screenshot' not in out.lower())
        r = run(S / 'ambitious.py', '-', '--json', inp='Clean up this meeting transcript and write a promotional description.')
        check('keywords need whole words', not {'code', 'video'} & set(json.loads(r.stdout)['detected']['domains']))
        private = t / 'private'
        private.mkdir()
        (private / '.env').write_text('FAKE=example', encoding='utf-8')
        (private / 'SKILL.md').write_text('demo', encoding='utf-8')
        check('private file blocks intake before copy', run(S / 'intake.py', private, t / 'hidden').returncode == 2 and not (t / 'hidden/original').exists())
        check('private file blocks export', run(S / 'package.py', private, t / 'hidden.zip').returncode != 0 and not (t / 'hidden.zip').exists())
        for test, member in [('credential name', 'project/.env'), ('ambiguous path', 'a/./b.md')]:
            with zipfile.ZipFile(t / 'fixture.skill', 'w') as archive:
                archive.writestr(member, 'example')
            check(test, run(S / 'intake.py', t / 'fixture.skill', t / 'rejected').returncode == 2)
        (t / 'light.md').write_text('Color temperature (Kelvin)\nLight temperature.\ntemperature = 0.6', encoding='utf-8')
        findings = json.loads(run(S / 'scan.py', t / 'light.md').stdout)['findings']
        check('lighting versus API sampling', [(h['id'], h['line']) for h in findings] == [('AP10', 3)])
        empty = t / 'empty.json'
        empty.write_text('{"items":[]}', encoding='utf-8')
        check('empty contract is inconclusive', run(S / 'protect.py', 'check', empty, sk).returncode == 3)
        check('compare detects lost terms', run(S / 'compare.py', sk, bad, '--contract', t / 'c.json').returncode == 1)
        check('compare detects no change', 'unchanged 1' in run(S / 'compare.py', sk, sk).stdout)
        check('existing ZIP stays untouched', run(S / 'package.py', sk, t / 'demo.zip').returncode != 0)
        run(S / 'package.py', pl, t / 'flat.zip', '--flat')
        with zipfile.ZipFile(t / 'flat.zip') as archive:
            check('manifest at plugin ZIP root', '.claude-plugin/plugin.json' in archive.namelist())
        persona = t / 'persona'
        persona.mkdir()
        (persona / 'plugin.json').write_text('{"name":"persona"}', encoding='utf-8')
        for child in ('one', 'two'):
            entry = persona / 'skills' / child / 'SKILL.md'
            entry.parent.mkdir(parents=True)
            entry.write_text(f'---\nname: {child}\ndescription: Check totals.\n---\n## Expert Persona\nCheck invoice totals before returning.\n', encoding='utf-8')
        def upgraded():
            return run(S / 'validate.py', persona, '--upgraded').returncode == 0
        check('all child experts', upgraded())
        head = entry.read_text(encoding='utf-8').split('## Expert')[0]
        entry.write_text(head + '## Expert Persona\n## Instructions\nShip it.', encoding='utf-8')
        check('empty expert in second child', not upgraded())
        entry.write_text(head + '\x60\x60\x60text\n## Expert Persona\nExample only\n\x60\x60\x60\n', encoding='utf-8')
        check('expert in code sample only', not upgraded())
        entry.write_text(head + '<!-- expert-persona -->\nمبالغ را با فاکتور تطبیق بده.', encoding='utf-8')
        check('localized expert', upgraded())
        sample = S.parent / 'assets/templates/evidence.json'
        audit = S / 'check_evidence.py'
        check('invoice ledger', run(audit, sample).returncode == 0)
        for label in ('duplicate example', 'duplicate locator', 'missing transfer',
                      'too few publishers', 'below floor', 'above ceiling', 'invalid source'):
            data = json.loads(sample.read_text(encoding='utf-8'))
            target = data['targets'][0]
            a, b = target['examples']
            if label == 'duplicate example':
                b['example'] = a['example'].upper() + '!'
            elif label == 'duplicate locator':
                b['locator'] = a['locator']
            elif label == 'missing transfer':
                del b['transfer']
            elif label == 'too few publishers':
                b['publisher'] = a['publisher']
            elif label == 'below floor':
                target['minimum'] = 3
            elif label == 'above ceiling':
                target.update(minimum=1, maximum=1, publishers=1)
            else:
                target['primary'] = 'file:///local'
            bad_ledger = t / 'fault.json'
            bad_ledger.write_text(json.dumps(data), encoding='utf-8')
            check(label, run(audit, bad_ledger).returncode != 0)
    print(f'{sum(results)}/{len(results)} passed')
    return 0 if all(results) else 1

if __name__ == '__main__':
    sys.exit(main())
