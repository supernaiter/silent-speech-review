"""First commit of a review's pull request: the review as written before the independent evaluation.
Usage: publish_draft.py SLUG WORKDIR REPO   (then commit; publish_review.py writes the final state on top)"""
import os, re, shutil, subprocess, sys
s, W, R = sys.argv[1:4]
S = f'{W}/draft-before-evaluation'; D = f'{R}/reviews/{s}'
if not os.path.exists(f'{S}/review.md'): sys.exit('no draft snapshot')
txt = open(f'{S}/review.md').read()
if re.search(r'[぀-ヿ一-鿿]', txt): sys.exit('refuse: Japanese text in draft')
os.makedirs(D, exist_ok=True)
open(f'{D}/review.md', 'w').write(txt.replace(f'{s}.bib', 'refs.bib'))
for f in ('slots.json', 'verdict.json', 'refs.bib'):
    if os.path.exists(f'{S}/{f}'): shutil.copy(f'{S}/{f}', f'{D}/{f}')
subprocess.run(['python3', os.path.join(os.path.dirname(__file__), 'process_files.py'), s, W, R, '--draft'], check=True)
print('draft placed', D)
