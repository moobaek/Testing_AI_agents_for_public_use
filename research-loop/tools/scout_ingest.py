#!/usr/bin/env python3
"""탐색(scout) JSON → 대기열 질문 문서 + 보낼 글(prompts).

  python3 tools/scout_ingest.py scout/<파일>.json --prefix R --start 1 --origin "…" [--common requirements-engineering] [--dry]

- 제목이 이미 대기열에 있으면 건너뛴다(겹침 표시).
- common 이 common/ 에 없으면 그 항목은 세우고 알린다(추측으로 바꾸지 않음).
- prompts/<id>.md · prompts/all.json 을 갱신하고, 새로 넣은 것만 prompts/new.json 에 적는다(브라우저가 이것만 읽음).
"""
import argparse, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import loop

ROOT = Path(__file__).resolve().parents[1]

def slug(s: str) -> str:
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:40]

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('scout'); ap.add_argument('--prefix', required=True); ap.add_argument('--start', type=int, required=True)
    ap.add_argument('--origin', required=True); ap.add_argument('--common'); ap.add_argument('--dry', action='store_true')
    a = ap.parse_args()
    src = ROOT / a.scout
    rows = json.loads(src.read_text(encoding='utf-8'))
    have = {i['meta'].get('title', '') for i in loop.items()}
    ids = {i['meta'].get('id', '') for i in loop.items()}
    tag = slug(src.stem.replace('webgpt-', '').split('-', 1)[-1] if src.stem[:8].isdigit() else src.stem)
    n = a.start; made = []; skipped = []
    for k, r in enumerate(rows, 1):
        title = str(r.get('title_ko', '')).strip(); q = re.sub(r'\s+', ' ', str(r.get('question', ''))).strip()
        common = a.common or str(r.get('common', '')).strip()
        if not title or not q.startswith('Question:'):
            skipped.append((k, title, '꼴이 다름')); continue
        if title in have:
            skipped.append((k, title, '제목 겹침')); continue
        if not (ROOT / 'common' / f'{common}.md').exists():
            skipped.append((k, title, f'common 없음: {common}')); continue
        qid = f'{a.prefix}{n:03d}'
        while qid in ids:
            n += 1; qid = f'{a.prefix}{n:03d}'
        seeds = [s for s in (r.get('seeds') or []) if isinstance(s, str) and s.startswith('http')]
        body = q + (' Seed sources to start from (verify them): ' + ' ; '.join(seeds) if seeds else '')
        why = re.sub(r'\s+', ' ', str(r.get('why', ''))).strip()
        head = [f'id: {qid}', f'title: {title}', 'status: ready', f'common: {common}', f'domain: {common}', 'targets: webgpt',
                f'origin: 웹 GPT 탐색 {a.scout} #{k} — {why} ({a.origin})', f'ready_at: {loop.now()}']
        path = ROOT / 'queue' / f'{qid}-scout-{tag}-{k:02d}.md'
        if not a.dry:
            path.write_text('\n'.join(head) + '\n---\n' + body + '\n', encoding='utf-8')
        made.append((qid, title, common, path)); have.add(title); ids.add(qid); n += 1
    if not a.dry and made:
        allp = ROOT / 'prompts' / 'all.json'; allj = json.loads(allp.read_text(encoding='utf-8'))
        newp = ROOT / 'prompts' / 'new.json'; new = {}
        for qid, _t, _c, path in made:
            text = loop.render(loop.load(path))
            (ROOT / 'prompts' / f'{qid}.md').write_text(text + '\n', encoding='utf-8')
            allj['prompts'][qid] = text; new[qid] = text
        allp.write_text(json.dumps(allj, ensure_ascii=False), encoding='utf-8')
        old = json.loads(newp.read_text(encoding='utf-8')) if newp.exists() else {}
        old.update(new); newp.write_text(json.dumps(old, ensure_ascii=False), encoding='utf-8')
    print(f'made={len(made)} skipped={len(skipped)} next={a.prefix}{n:03d}')
    for qid, t, c, _p in made: print(f'  {qid} [{c}] {t}')
    for k, t, why in skipped: print(f'  SKIP #{k} {t} — {why}')

if __name__ == '__main__':
    main()
