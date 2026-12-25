#!/usr/bin/env python3
"""Make a prompt more ambitious using references/"Ambitious Glossary.md".
The original text is never edited: an ambition block is appended after it.

Usage:
  ambitious.py PROMPT.txt [--level 1|2|3] [--time "20 minutes"] [--out FILE]
  echo "build a snake game" | ambitious.py -
  ambitious.py PROMPT.txt --candidates 8      # ranked phrases so a model can choose better ones
  ambitious.py PROMPT.txt --json              # detection, choices and result
Options: --glossary PATH, --force (apply even to strict or lookup prompts), --domain NAME
Exit: 0 ok (including "left unchanged"), 1 error."""
import argparse, hashlib, json, re, sys
from pathlib import Path

PICKS = Path(__file__).resolve().with_name('picks.json')
GLOSSARY = Path(__file__).resolve().parent.parent / 'references' / 'Ambitious Glossary.md'

def _kw(en, fa=''):
    return r'\b(?:' + en + r')(?:s|es)?\b' + (r'|' + fa if fa else '')

DOMAINS = {  # domain: (keywords, artifact nouns)
    'game':     (_kw('game|gameplay|level design|player', 'بازی'), ['game', 'level', 'بازی']),
    'video':    (_kw('video|animation|trailer|film|motion graphic|reel', 'ویدیو|انیمیشن'), ['video', 'animation', 'trailer', 'film', 'ویدیو']),
    'web':      (_kw('website|web site|web page|webpage|landing page|front[- ]?end', 'وب‌?سایت|سایت'), ['website', 'web page', 'landing page', 'سایت']),
    'app':      (_kw('app|application|dashboard|ui|ux', 'اپ|داشبورد'), ['app', 'application', 'dashboard', 'tool']),
    'visual':   (_kw('design|poster|slide|deck|logo|image|infographic|3d', 'طراحی|اسلاید'), ['poster', 'deck', 'presentation', 'infographic', 'logo', 'design', 'image']),
    'code':     (_kw('code|bug|crash|function|script|api|sql|query|refactor|compile|test suite|database|repo|readme', 'کد|باگ'), ['script', 'function', 'library', 'service', 'codebase', 'plugin', 'query']),
    'writing':  (_kw('write|essay|article|report|email|blog|story|letter|cover letter|proposal|thesis|chapter|description|summarize|summary', 'بنویس|مقاله|گزارش|نامه|ایمیل'), ['essay', 'article', 'report', 'email', 'story', 'letter', 'proposal', 'description', 'book', 'booklet', 'guide', 'مقاله', 'گزارش']),
    'research': (_kw('research|investigate|literature|sources|compare|market', 'پژوهش|تحقیق'), ['study', 'review', 'report', 'comparison']),
    'data':     (_kw(r'data|analy[sz]\w*|statistics?|spreadsheet|csv|metric|chart|churn', 'داده|تحلیل'), ['analysis', 'model', 'report']),
    'teaching': (_kw('teach|lesson|explain|course|quiz|student|learner', 'آموزش|درس'), ['lesson', 'course', 'quiz', 'درس']),
    'agentic':  (_kw(r'agent|subagent|swarm|orchestrat\w*|workflow|skill|plugin|system prompt', 'عامل|مهارت'), ['agent', 'skill', 'plugin', 'workflow', 'system prompt']),
}
SECTION_FOR = {'game': ['visual', 'code', 'originality'], 'video': ['visual', 'originality', 'polish'],
               'web': ['visual', 'code', 'polish'], 'app': ['visual', 'code', 'polish'],
               'visual': ['visual', 'originality', 'polish'], 'code': ['code', 'depth'],
               'writing': ['writing', 'polish'], 'research': ['research', 'depth'],
               'data': ['research', 'depth'], 'teaching': ['learning', 'writing'], 'agentic': ['agents', 'persist']}
STRICT = re.compile(r'(?i)\b(return|output|reply|respond|answer|give me|send)\b.{0,30}\b(only|just|nothing but)\b|\bonly (valid )?(json|csv|yaml|xml)\b|\bnothing else\b|'
                    r'\bin (exactly )?(one|a single|\d+) (words?|sentences?|lines?|bullets?|bullet points?)\b|\bexactly \d+ (words|sentences|lines|bullets|bullet points|items)\b|'
                    r'\bclassify\b|\blabel (each|this|the)\b|\bextract\b.{0,40}\b(json|fields?|values?)\b|فقط (یک|خروجی|JSON)')
MAKING = re.compile(r'(?i)\b(build|rebuild|create|make|design|redesign|write|rewrite|redo|overhaul|develop|produce|generate|improve|plan|implement|refactor)\b|بساز|بنویس|طراحی کن|بازنویسی')
LOOKUP = re.compile(r'(?i)^\s*(what|who|when|where|which|why|is|are|does|do|can|how (do|can|much|many|old|long)|translate|define|چیست|کیست)\b')
NARROW = re.compile(r'(?i)\bfix\b[^.\n]{0,30}\b(typo|bug|crash|error)\b|\b(minimal|smallest change|exactly as|verbatim|match the|replicate|rename|typo)\b|فقط همین|باگ')
SHORT = re.compile(r'(?i)\b(email|message|reply|tweet|text message|note to)\b|ایمیل|پیام')
STOP = set('the a an and or of to in for with is are it this that be as on at your you make all what'.split())

def load(path):
    sections, sid = {}, None
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        m = re.match(r'## (\w+) \|', line)
        if m: sid = m.group(1); sections[sid] = []
        elif sid and line.startswith('- '): sections[sid].append(line[2:].strip())
    if not sections: raise ValueError('no sections found in glossary')
    return sections

def words(s):
    return {w for w in re.findall(r'[\w\u0600-\u06FF]{3,}', s.lower()) if w not in STOP}

def detect(text, forced=None):
    low = text.lower()
    scores = {d: len(re.findall(k, low)) for d, (k, _) in DOMAINS.items()}
    ranked = [d for d, s in sorted(scores.items(), key=lambda x: -x[1]) if s]
    if forced: ranked = [forced] + [d for d in ranked if d != forced]
    # the artifact named earliest is usually the thing being made
    hits = []
    for d, (_, nouns) in DOMAINS.items():
        for n in nouns:
            m = re.search(r'(?<![\w])' + re.escape(n) + r's?(?![\w])', low)
            if m: hits.append((m.start(), -len(n), n, d))
    thing, noun_domain = (min(hits)[2], min(hits)[3]) if hits else ('result', None)
    if noun_domain and not forced:
        ranked = [noun_domain] + [d for d in ranked if d != noun_domain]
    first = text.strip().split('\n')[0]
    asks = bool(LOOKUP.search(text)) and len(text) < 200
    # a question stays a question; "What a mess. Rebuild it." does not
    lookup = asks and (first.rstrip().endswith(('?', '؟')) and not re.search(r'[.!]\s+\w', first) or not MAKING.search(text))
    return {'domains': ranked[:2], 'thing': thing, 'strict': bool(STRICT.search(text)),
            'lookup': lookup,
            'narrow': bool(NARROW.search(text)),
            'short': bool(SHORT.search(text)) and len(text) < 300, 'persian': len(re.findall(r'[\u0600-\u06FF]', text)) > len(text) * .25}

def rank(sections, sid, text, taken, n=1):
    pw, low = words(text), text.lower()
    def key(p):
        tie = hashlib.sha256((text + p).encode()).hexdigest()
        return (-len(words(p) & pw), tie)
    pool = [p for p in sections.get(sid, []) if p not in taken and p.lower().replace(' {thing}', '') not in low]
    return sorted(pool, key=key)[:n]

def sentence(p, thing):
    return p.replace('{thing}', thing).rstrip('.') + '.'

def curated(group, key, text, taken):
    """Auto-picks come only from hand-checked pools in picks.json, so they fit the job."""
    low = text.lower()
    pool = group.get(key) or group.get('default', [])
    free = [p for p in pool if p not in taken and p.lower().replace(' {thing}', '') not in low]
    pw = words(text)
    return sorted(free, key=lambda p: (-len(words(p) & pw), pool.index(p)))[:1]

def upgrade(text, sections, level=2, time=None, force=False, domain=None):
    info = detect(text, domain)
    if not force and (info['strict'] or info['lookup']):
        why = 'strict output format' if info['strict'] else 'quick lookup'
        return text, info, [], f'left unchanged: {why} (use --force to override)'
    if info['narrow'] and level > 1: level = 1
    main = info['domains'][0] if info['domains'] else None
    if info['short']:
        main, level = 'short', min(level, 2)
    picks = []
    taken = lambda: [p for _, p in picks]
    if info['persian']:
        groups = ['fa_verify'] if level == 1 else ['fa_effort', 'fa_complete', 'fa_verify']
        for sid in groups:
            picks.extend((sid, p) for p in rank(sections, sid, text, taken(), 2 if level == 3 else 1))
    else:
        pools = json.loads(PICKS.read_text(encoding='utf-8'))
        def add(sid, key=None):
            picks.extend((sid, p) for p in curated(pools[sid], key or main, text, taken()))
        if info['narrow']:
            add('verify', 'fix')
        else:
            if level >= 2:
                if not info['short']: add('effort')
                add('complete')
                if main: add('domain')
            if level >= 3:
                add('quality'); add('depth'); add('persist')
                if main in ('game', 'video', 'web', 'app', 'visual'): add('originality')
            add('verify')
    fa = info['persian']
    head = 'سطح کیفیت:' if fa else 'Quality bar:'
    lines = [head] + ['- ' + sentence(p, info['thing']) for _, p in picks]
    if level >= 2 and not info['short']:
        lines.append('- پیش از شروع، معیار پایان کار را در یک یا دو جملهٔ قابل‌بررسی بنویس و در پایان نتیجه را با آن بسنج.' if fa else
                     '- Before starting, state in one or two checkable sentences what "done" looks like, then measure the result against it.')
    if time:
        lines.append(f'- بودجهٔ زمانی: {time}.' if fa else f'- Time budget: {time}. Use it well and save partial work.')
    lines.append('- همهٔ این تلاش را صرف همان چیزی کن که خواسته شده؛ دامنه را گسترده‌تر نکن و اگر گامی مجوز می‌خواهد که نداری، متوقف شو. آنچه را نشده یا آزموده نشده گزارش کن.' if fa else
                 '- Put all of that into what was asked: do not widen the scope, stop before any step you lack permission for, and report anything unfinished or untested.')
    return text.rstrip() + '\n\n' + '\n'.join(lines) + '\n', info, picks, f'level {level}'

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('prompt'); ap.add_argument('--level', type=int, choices=[1, 2, 3], default=2)
    ap.add_argument('--time'); ap.add_argument('--out'); ap.add_argument('--glossary', default=str(GLOSSARY))
    ap.add_argument('--candidates', type=int); ap.add_argument('--json', action='store_true')
    ap.add_argument('--force', action='store_true'); ap.add_argument('--domain', choices=sorted(DOMAINS))
    a = ap.parse_args()
    for s in (sys.stdout, sys.stdin):
        if hasattr(s, 'reconfigure'): s.reconfigure(encoding='utf-8')
    try:
        text = sys.stdin.read() if a.prompt == '-' else Path(a.prompt).read_text(encoding='utf-8')
        sections = load(a.glossary)
    except (OSError, ValueError) as e:
        print(f'error: {e}', file=sys.stderr); return 1
    if not text.strip():
        print('error: empty prompt', file=sys.stderr); return 1
    if a.candidates:
        info = detect(text, a.domain)
        ids = ['fa_effort', 'fa_complete', 'fa_verify'] if info['persian'] else ['effort', 'complete', 'quality', 'verify', 'depth'] + [s for d in info['domains'] for s in SECTION_FOR[d]]
        out = {sid: [sentence(p, info['thing']) for p in rank(sections, sid, text, [], a.candidates)] for sid in dict.fromkeys(ids)}
        print(json.dumps({'detected': info, 'candidates': out}, indent=2, ensure_ascii=False)); return 0
    result, info, picks, note = upgrade(text, sections, a.level, a.time, a.force, a.domain)
    if a.out:
        if a.prompt != '-' and Path(a.out).resolve() == Path(a.prompt).resolve():
            print('error: refusing to overwrite the original', file=sys.stderr); return 1
        Path(a.out).write_text(result, encoding='utf-8')
    if a.json:
        print(json.dumps({'detected': info, 'note': note, 'phrases': [{'section': s, 'phrase': p} for s, p in picks], 'result': result}, indent=2, ensure_ascii=False))
    elif not a.out:
        sys.stdout.write(result)
    if not a.json: print(f'[ambitious] {note}; domains={info["domains"]}; thing={info["thing"]}', file=sys.stderr)
    return 0

if __name__ == '__main__':
    sys.exit(main())
