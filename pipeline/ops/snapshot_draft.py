"""Keep the review exactly as the writer finished it, before the independent evaluation.
Usage: snapshot_draft.py SLUG WORKDIR   (no-op when the snapshot already exists)"""
import datetime, os, shutil, sys
s, W = sys.argv[1:3]
D = f'{W}/draft-before-evaluation'
if os.path.exists(f'{D}/review.md'): print('exists'); sys.exit(0)
os.makedirs(D, exist_ok=True)
for a, b in ((f'{s}.md', 'review.md'), (f'{s}.slots.json', 'slots.json'), ('verdict.json', 'verdict.json'),
             (f'{s}.bib', 'refs.bib'), ('claims.md', 'claims.md')):
    if os.path.exists(f'{W}/{a}'): shutil.copy(f'{W}/{a}', f'{D}/{b}')
open(f'{D}/at.txt', 'w').write(datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'))
print('saved')
