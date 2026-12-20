#!/usr/bin/env python3
"""Find new arXiv papers on speech-intention decoding and put them at the front of queue.json.

Naoki 2026-12-05: new arXiv papers are reviewed first, and each such review is also posted on LinkedIn.
Usage: python3 arxiv_watch.py [--days N] [--dry]
State: automation/arxiv_seen.json (ids already handled). Source text: automation/work-aux/arxiv-new/<pid>/text.txt
"""
import json, os, re, subprocess, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

A = os.environ.get('SSR_STATE', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'state'))
REPO = os.environ.get('SSR_REPO', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
NS = {'a': 'http://www.w3.org/2005/Atom'}
PHRASES = [
    'silent speech', 'lip reading', 'lipreading', 'visual speech recognition', 'audio-visual speech recognition',
    'audiovisual speech recognition', 'imagined speech', 'inner speech', 'covert speech', 'speech imagery',
    'brain-to-text', 'brain-to-speech', 'speech neuroprosthesis', 'speech BCI', 'speech decoding',
    'decoding speech', 'EMG-to-speech', 'electromyography speech', 'subvocal', 'articulatory-to-acoustic',
    'ultrasound tongue', 'lip-to-speech', 'video-to-speech', 'speech brain-computer interface',
    'non-audible murmur', 'whispered speech recognition', 'articulation decoding', 'neural speech decoding',
]
# a paper must also name a decoding/recognition/synthesis act
DECODER = re.compile(r'decod|recogni|synthes|reconstruct|classif|transcri|interface|neuroprosthe|lip[- ]?read|BCI', re.I)
EXCLUDE = re.compile(r'speaker diarization|speech enhancement only|text-to-speech only', re.I)


def norm(pid):
    m = re.search(r'(\d{4})[.\-_](\d{4,5})', pid or '')
    return f'{m.group(1)}.{m.group(2)}' if m else None


def query(phrase, start_date):
    q = f'abs:"{phrase}" OR ti:"{phrase}"'
    url = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode(
        {'search_query': q, 'sortBy': 'submittedDate', 'sortOrder': 'descending', 'max_results': 50})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                root = ET.fromstring(r.read())
            break
        except Exception:
            time.sleep(5 * (attempt + 1))
    else:
        return []
    out = []
    for e in root.findall('a:entry', NS):
        pub = e.findtext('a:published', '', NS)
        if pub[:10] < start_date:
            continue
        aid = e.findtext('a:id', '', NS).rsplit('/abs/', 1)[-1]
        out.append({'id': re.sub(r'v\d+$', '', aid), 'title': ' '.join(e.findtext('a:title', '', NS).split()),
                    'abstract': ' '.join(e.findtext('a:summary', '', NS).split()), 'published': pub[:10],
                    'cats': [c.get('term') for c in e.findall('a:category', NS)]})
    return out


def fetch_text(aid, pid):
    d = f'{A}/work-aux/arxiv-new/{pid}'
    os.makedirs(d, exist_ok=True)
    pdf, txt = f'{d}/paper.pdf', f'{d}/text.txt'
    if not os.path.exists(txt):
        try:
            urllib.request.urlretrieve(f'https://arxiv.org/pdf/{aid}', pdf)
            subprocess.run(['pdftotext', '-layout', pdf, txt], check=True, timeout=120)
        except Exception as ex:
            return None, str(ex)
    return txt, None


def main():
    days = int(sys.argv[sys.argv.index('--days') + 1]) if '--days' in sys.argv else 14
    dry = '--dry' in sys.argv
    seen_p = f'{A}/arxiv_seen.json'
    seen = json.load(open(seen_p)) if os.path.exists(seen_p) else {'ids': {}, 'last_run': None}
    start = (datetime.now(timezone.utc) - timedelta(days=days)).strftime('%Y-%m-%d')
    q = json.load(open(f'{A}/queue.json'))
    known = set(seen['ids'])
    for it in q['items'] + q.get('not_in_wiki', []):
        for p in it.get('all_pids', []) + [it.get('pid')]:
            n = norm(p) if p and 'arxiv' in p else None
            if n: known.add(n)
    for line in open(f'{REPO}/data/reviews.jsonl'):
        pid = json.loads(line).get('paper_id', '')
        if 'arxiv' in pid and norm(pid): known.add(norm(pid))
    found = {}
    for ph in PHRASES:
        for c in query(ph, start):
            if c['id'] in known or c['id'] in found:
                continue
            text = c['title'] + ' ' + c['abstract']
            if not DECODER.search(text) or EXCLUDE.search(text):
                continue
            found[c['id']] = c
        time.sleep(3)  # arXiv API etiquette
    new = sorted(found.values(), key=lambda c: c['published'], reverse=True)
    added = []
    for c in new:
        pid = 'arxiv-' + c['id']
        txt, err = fetch_text(c['id'], pid) if not dry else (None, 'dry')
        item = {'pid': pid, 'all_pids': [pid], 'title': c['title'], 'existing_slug': None, 'status': 'queued',
                'priority': 'arxiv-new', 'arxiv_published': c['published'], 'source_text': txt,
                'note': f'arxiv-new {datetime.now(timezone.utc):%Y-%m-%d}' + (f' (text fetch failed: {err})' if err and not dry else '')}
        added.append(item)
        seen['ids'][c['id']] = {'title': c['title'], 'published': c['published']}
    if not dry and added:
        q = json.load(open(f'{A}/queue.json'))  # re-read: other runs write it too
        q['items'] = added + q['items']
        json.dump(q, open(f'{A}/queue.json', 'w'), indent=1, ensure_ascii=False)
    if not dry:
        seen['last_run'] = datetime.now(timezone.utc).isoformat(timespec='seconds')
        json.dump(seen, open(seen_p, 'w'), indent=1, ensure_ascii=False)
    for it in added:
        print(it['arxiv_published'], it['pid'], it['title'])
    print(f'{len(added)} new')


if __name__ == '__main__':
    main()
