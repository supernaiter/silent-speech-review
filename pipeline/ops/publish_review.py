"""Place a finished review into a silent-speech-review checkout (layout: docs/STRUCTURE.md).
Usage: publish_review.py SLUG WORKDIR REPO
Copies review.md (English only), verdict.json, refs, slots, figures.json, evaluation(s), triage; merges topic audits into components/;
updates or appends the data/reviews.jsonl row. Run build.py afterwards."""
import json, glob, os, shutil, sys
s, W, R = sys.argv[1:4]
D = os.path.join(R, 'reviews', s); os.makedirs(D, exist_ok=True)
cp = lambda a, b: os.path.exists(a) and shutil.copy(a, b)
import re
txt = open(f'{W}/{s}.md').read()
if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', txt): sys.exit('refuse: Japanese text in review (docs/STRUCTURE.md: English only)')
open(f'{D}/review.md', 'w').write(txt.replace(f'{s}.bib', 'refs.bib'))
cp(f'{W}/{s}.bib', f'{D}/refs.bib'); cp(f'{W}/{s}.slots.json', f'{D}/slots.json')
for f in sorted(glob.glob(f'{W}/{s}.eval*.md')):
    if f.endswith('.ja.md'): continue
    tail = os.path.basename(f)[len(s) + len('.eval'):-len('.md')].lstrip('-')
    cp(f, f'{D}/evaluation{"-" + tail if tail else ""}.md')
cp(f'{W}/{s}.triage.md', f'{D}/triage.md')
for old_ja in glob.glob(f'{D}/*.ja.md'): os.remove(old_ja)
if os.path.exists(f'{W}/{s}.verdict.json'): cp(f'{W}/{s}.verdict.json', f'{D}/verdict.json')
else:
    m = re.search(r'^## Verdict\n+(.+?)(?=\n## )', txt, re.S | re.M)
    body = re.sub(r'\s*\[\d+(?:[,\u2013-]\s*\d+)*\]', '', m.group(1).strip()) if m else ''
    short = ''
    for sent in re.split(r'(?<=[.!?])\s+', body):
        if len(short) + len(sent) + 1 > 200: break
        short = (short + ' ' + sent).strip()
    json.dump({'short': short or body[:197] + '...'}, open(f'{D}/verdict.json', 'w'), ensure_ascii=False, indent=1)
S = json.load(open(f'{W}/{s}.slots.json'))
vm = {'not_reported': 'missing', 'not_applicable': 'na'}
slots = {k: {'choice': v['choice'], 'field': v['field'], 'n': v['n'] if isinstance(v.get('n'), int) and v.get('matched') is not None else 8995, 'matched': v['matched'], 'verdict': vm.get(v['verdict'], v['verdict']), 'note': v['note']} for k, v in S.items()}
fig = {'id': 'components', 'kind': 'mechanism', 'title': 'This paper in the 13 components, against the field',
       'subtitle': 'Each box: what this paper does, then common practice across all sensors and how many ledger papers share it.',
       'caption': "Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).",
       'slots': slots}
for v in slots.values():
    if v['matched'] is None: v.pop('n')
json.dump({'figures': [fig]}, open(f'{D}/figures.json', 'w'), ensure_ascii=False, indent=1)
for f in glob.glob(f'{W}/{s}.audit/*.audit.json'):
    d = json.load(open(f))
    for c in d.get('candidates', []): c.pop('fulltext_snippet', None)
    slot, topic = os.path.basename(f).replace('.audit.json', '').split('-', 1)
    dst = f'{R}/components/{slot}/{topic}.json'; os.makedirs(os.path.dirname(dst), exist_ok=True)
    ub = set(d.get('used_by', []))
    if os.path.exists(dst):
        # Append-only merge against the published table, so parallel reviews never drop each other's additions.
        P = json.load(open(dst)); ub |= set(P.get('used_by', []))
        def merge(pub, new):
            if isinstance(pub, dict) and isinstance(new, dict):
                out = dict(pub)
                for k, v in new.items(): out[k] = merge(pub[k], v) if k in pub else v
                return out
            if isinstance(pub, list) and isinstance(new, list):
                seen = {json.dumps(x, sort_keys=True) for x in pub}
                return pub + [x for x in new if json.dumps(x, sort_keys=True) not in seen]
            return pub
        d = merge(P, d)
    ub.add(s); d['used_by'] = sorted(ub)
    json.dump(d, open(dst, 'w'), ensure_ascii=False, indent=1); print(dst, d['used_by'])
J = json.load(open(f'{W}/{s}.json'))
path = f'{R}/data/reviews.jsonl'
rows = [json.loads(l) for l in open(path) if l.strip()]
keys = [k for k in rows[0].keys()]
old = next((r for r in rows if r['slug'] == s), {})
new = {k: J.get(k, old.get(k)) for k in keys}
if old.get('paper_id'): new['paper_id'] = old['paper_id']
for e in new.get('evidence') or []: e.setdefault('evidence_kind', 'full_text')
missing = [k for k in keys if new.get(k) is None]
if missing: print('WARNING missing fields:', missing)
if old: rows = [new if r['slug'] == s else r for r in rows]
else: rows.append(new)
open(path, 'w').writelines(json.dumps(r, ensure_ascii=False) + '\n' for r in rows)
import subprocess
subprocess.run(['python3', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'process_files.py'), s, W, R])
print('ok', D)
# keep the README's "Last updated" date current (build.py reads data/metadata.json)
import datetime
mp = f'{R}/data/metadata.json'
try:
    m = json.load(open(mp)); m['source_updated_at'] = datetime.date.today().isoformat()
    open(mp, 'w').write(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
except Exception as e: print('metadata date not updated:', e)
