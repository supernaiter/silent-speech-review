"""Write the record of how one review was made into reviews/<slug>/process/ (docs/STRUCTURE.md).
Usage: process_files.py SLUG WORKDIR REPO [--draft]
  --draft: only what existed before the independent evaluation (first commit of the pull request).
No model or vendor names, no source full texts: quotes are kept only for notes the review's claim table uses."""
import datetime, glob, hashlib, json, os, re, subprocess, sys
s, W, R = sys.argv[1:4]; draft = '--draft' in sys.argv
SK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); WIKI = os.environ.get('SSR_WIKI', os.path.expanduser('~/deep-research-wiki-for-silent-speech'))
D = f'{R}/reviews/{s}/process'; os.makedirs(D, exist_ok=True)
S = f'{W}/draft-before-evaluation'
CJK = re.compile(r'[぀-ヿ一-鿿]')
NAMES = re.compile(r'gpt-?\d[\w.-]*|claude[\w.-]*|opus|sonnet|haiku|luna|gemini[\w.-]*|deepseek[\w.-]*|nemotron[\w.-]*|openrouter|opencode[\w/.-]*|chatgpt|anthropic|openai', re.I)
mt = lambda p: datetime.datetime.fromtimestamp(os.path.getmtime(p), datetime.timezone.utc).isoformat(timespec='seconds') if os.path.exists(p) else None
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest() if os.path.exists(p) else None
rd = lambda p: open(p).read() if os.path.exists(p) else ''


def clean(o):
    if isinstance(o, dict): return {k: clean(v) for k, v in o.items() if not re.search(r'model|reader|provider', k, re.I)}
    if isinstance(o, list): return [clean(x) for x in o]
    if isinstance(o, str) and CJK.search(o): return '(not in English; omitted)'
    return o


# reading notes: every entry, quotes only where the claim table relies on them
claims = rd(f'{W}/claims.md') or rd(f'{S}/claims.md')
used = set(re.findall(r'\b[a-z]{1,3}\d{1,3}\b', ' '.join(l.split('|')[6] for l in claims.splitlines() if l.count('|') >= 7)))
if os.path.exists(f'{W}/notes.json'):
    n = clean(json.load(open(f'{W}/notes.json')))
    for e in n.get('entries', []):
        q = e.get('quote')
        if q and e.get('id') not in used:
            e['quote_sha1'] = hashlib.sha1(q.encode()).hexdigest(); e['quote'] = ''
        elif q: e['quote'] = q[:400]
    n['quotes_kept_for'] = 'entries the claim table cites; other quotes are replaced by quote_sha1'
    json.dump(n, open(f'{D}/notes.json', 'w'), ensure_ascii=False, indent=1)
if os.path.exists(f'{W}/{s}.plan.json'):
    json.dump(clean(json.load(open(f'{W}/{s}.plan.json'))), open(f'{D}/plan.json', 'w'), ensure_ascii=False, indent=1)
for a, b in ((f'{S}/review.md', 'draft.md'), (f'{S}/claims.md', 'claims-draft.md')):
    if os.path.exists(a): open(f'{D}/{b}', 'w').write(rd(a))
if not draft and os.path.exists(f'{W}/claims.md'): open(f'{D}/claims.md', 'w').write(claims)

# log of the steps
steps = [{'step': 'reading', 'by': 'reader (language model)', 'output': 'notes.json', 'what': 'claims, numbers, conditions and unstated items of the target and comparator papers, each with a quote and location', 'finished': mt(f'{W}/notes.json')},
         {'step': 'plan', 'by': 'writer (language model)', 'output': 'plan.json', 'what': 'which of the 13 components the paper changes, and the topics to compare on', 'finished': mt(f'{W}/{s}.plan.json')},
         {'step': 'field counts', 'by': 'script', 'output': 'topic tables under components/', 'what': 'ledger search per topic: population, usual approach, candidate state of the art', 'finished': max([mt(f) for f in glob.glob(f'{W}/{s}.audit/*.audit.json')] or [None], key=lambda x: x or '')},
         {'step': 'draft', 'by': 'writer (language model)', 'output': 'draft.md, claims-draft.md', 'what': 'review written from the notes and counts only; every claim mapped to a note or a count', 'finished': rd(f'{S}/at.txt') or mt(f'{S}/review.md')}]
if not draft:
    ev = rd(f'{W}/{s}.eval.md'); tr = rd(f'{W}/{s}.triage.md')
    m = re.search(r'Counts?:\s*(.+)', tr); m2 = re.search(r'Applied:\s*(\d+) of (\d+)', tr)
    steps += [{'step': 'evaluation', 'by': 'evaluator (language model separate from the writer; sees the draft, its references and the claim table only)', 'output': '../evaluation.md', 'finished': mt(f'{W}/{s}.eval.md')},
              {'step': 'triage', 'by': 'writer (language model), each finding checked in the source text', 'output': '../triage.md, ../review.md, claims.md',
               'findings': (m.group(1).strip()[:300] if m else None), 'applied': (int(m2.group(1)) if m2 else None), 'total': (int(m2.group(2)) if m2 else None), 'finished': mt(f'{W}/{s}.triage.md')}]
checks = {}
if not draft:
    r = subprocess.run(['python3', f'{SK}/scripts/verify_quotes.py', f'{W}/notes.json', '--wiki', WIKI], capture_output=True, text=True)
    checks['quotes found verbatim in the sources'] = (r.stdout.strip().splitlines() or ['?'])[-1]
    for f in sorted(glob.glob(f'{W}/{s}.audit/*.audit.json')):
        r = subprocess.run(['python3', f'{SK}/scripts/audit_tally.py', f], capture_output=True, text=True)
        checks['topic counts ' + os.path.basename(f).replace('.audit.json', '')] = 'ok' if r.returncode == 0 else 'FAIL'
a0 = next(iter(sorted(glob.glob(f'{W}/{s}.audit/*.audit.json'))), None)
log = {'slug': s, 'stage': 'draft' if draft else 'final', 'steps': steps, 'checks': checks,
       'inputs': {'notes_sha256': sha(f'{W}/notes.json'), 'wiki_commit': (json.load(open(a0)).get('wiki_commit') if a0 else None),
                  'method_sha256': sha(f'{SK}/SKILL.md'), 'method': 'pipeline/SKILL.md'},
       'body_chars': {'draft': len(rd(f'{S}/review.md')) or None, 'final': None if draft else len(rd(f'{W}/{s}.md'))}}
json.dump(log, open(f'{D}/log.json', 'w'), ensure_ascii=False, indent=1)
bad = sorted({m.group(0).lower() for f in glob.glob(f'{D}/*') for m in NAMES.finditer(rd(f))})
print('process files:', sorted(os.listdir(D)), '| names to eyeball:', bad)
