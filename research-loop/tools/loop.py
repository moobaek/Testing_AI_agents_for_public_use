#!/usr/bin/env python3
"""연구 대기열 도우미 — 상태 보기 · 프롬프트 뽑기 · 기록 · 그록 결과 가져오기 · 배경 묶음 만들기.

  python3 tools/loop.py status
  python3 tools/loop.py render <id>            # 공통 머리말 + 질문을 한 문단으로(웹 GPT 입력용)
  python3 tools/loop.py mark <id> --status submitted --grok <id> --webgpt <url>
  python3 tools/loop.py collect-grok <id> --from <grok-relay results 폴더>
  python3 tools/loop.py index
  python3 tools/loop.py context               # context/sources.json 대로 배경 묶음을 다시 만든다
  python3 tools/loop.py kb                    # 지식베이스(WeKnora 등) 시험용 내보내기: kb/docs + kb/questions.jsonl
"""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUEUE, COMMON, RESULTS, CONTEXT = ROOT / 'queue', ROOT / 'common', ROOT / 'results', ROOT / 'context'
FILES = CONTEXT / 'files'   # ChatGPT 프로젝트에 올릴 파일만 여기에 둔다(목록 · 메타는 context/ 바로 아래)
KST = timezone(timedelta(hours=9))
STATES = ('draft', 'ready', 'submitted', 'collected', 'checked', 'hold')


def now() -> str:
    return datetime.now(KST).strftime('%Y-%m-%d %H:%M')


def load(path: Path) -> dict:
    head, _, body = path.read_text(encoding='utf-8').partition('\n---\n')
    meta = {}
    for line in head.splitlines():
        if ':' in line:
            k, v = line.split(':', 1)
            meta[k.strip()] = v.strip()
    return {'path': path, 'meta': meta, 'body': body.strip()}


def save(item: dict) -> None:
    head = '\n'.join(f'{k}: {v}' for k, v in item['meta'].items())
    item['path'].write_text(head + '\n---\n' + item['body'] + '\n', encoding='utf-8')


def items() -> list[dict]:
    return [load(p) for p in sorted(QUEUE.glob('*.md'))]


def find(qid: str) -> dict:
    hits = [i for i in items() if i['meta'].get('id') == qid]
    if len(hits) != 1:
        raise SystemExit(f'질문 문서를 못 찾음/여럿: {qid}')
    return hits[0]


def render(item: dict) -> str:
    parts = []
    name = item['meta'].get('common', '')
    if name:
        parts.append((COMMON / f'{name}.md').read_text(encoding='utf-8'))
    parts.append(item['body'])
    return re.sub(r'\s+', ' ', ' '.join(parts)).strip()


def cmd_status(_a) -> None:
    for i in items():
        m = i['meta']
        print(f"{m.get('id','?'):6} {m.get('status','?'):10} {m.get('title','')}")


def cmd_render(a) -> None:
    print(render(find(a.id)))


def cmd_mark(a) -> None:
    i = find(a.id)
    if a.status:
        if a.status not in STATES:
            raise SystemExit(f'모르는 상태: {a.status}')
        i['meta']['status'] = a.status
        i['meta'][f'{a.status}_at'] = now()
    if a.grok:
        i['meta']['grok_id'] = a.grok
    if a.webgpt:
        i['meta']['webgpt_url'] = a.webgpt
    if a.note:
        i['meta']['note'] = a.note
    save(i)
    print(i['path'].name, i['meta'].get('status'))


def cmd_collect_grok(a) -> None:
    i = find(a.id)
    gid = i['meta'].get('grok_id')
    if not gid:
        raise SystemExit('grok_id 가 기록돼 있지 않음')
    src = Path(a.source) / f'{gid}.json'
    if not src.exists():
        raise SystemExit(f'아직 없음: {src}')
    d = json.loads(src.read_text(encoding='utf-8'))
    answer = d.get('answer')
    if not answer:
        raise SystemExit(f'answer 칸이 비어 있음: {src} (키: {sorted(d)})')
    out = RESULTS / a.id
    out.mkdir(parents=True, exist_ok=True)
    (out / 'grok.md').write_text(f"# {a.id} · 그록 원문\n\n- 질문: {i['meta'].get('title','')}\n- 그록 id: {gid}\n- 저장: {now()} KST\n\n---\n\n{answer}\n", encoding='utf-8')
    print(out / 'grok.md', len(answer))


def cmd_index(_a) -> None:
    rows = ['| id | 상태 | 제목 | 그록 | 웹 GPT | 결과 |', '|---|---|---|---|---|---|']
    for i in items():
        m = i['meta']
        got = sorted(p.name for p in (RESULTS / m.get('id', '_')).glob('*.md')) if (RESULTS / m.get('id', '_')).is_dir() else []
        rows.append(f"| {m.get('id','')} | {m.get('status','')} | {m.get('title','')} | {m.get('grok_id','')} | {m.get('webgpt_url','')} | {' · '.join(got)} |")
    (ROOT / 'INDEX.md').write_text(f'# 연구 대기열 현황 ({now()} KST)\n\n' + '\n'.join(rows) + '\n', encoding='utf-8')
    print(ROOT / 'INDEX.md', len(rows) - 2)


def cmd_context(_a) -> None:
    spec = json.loads((CONTEXT / 'sources.json').read_text(encoding='utf-8'))
    base = (ROOT / spec['base']).resolve()
    old = {}
    man = CONTEXT / 'manifest.json'
    if man.exists():
        old = {r['name']: r['sha256'] for r in json.loads(man.read_text(encoding='utf-8'))}
    FILES.mkdir(parents=True, exist_ok=True)
    out, lines = [], ['| 파일 | 크기 | 원본 | 상태 |', '|---|---:|---|---|']
    for s in spec['files']:
        src = base / s['from']
        data = src.read_bytes()
        name = s.get('as') or src.name
        (FILES / name).write_bytes(data)
        sha = hashlib.sha256(data).hexdigest()
        state = '새로' if name not in old else ('바뀜' if old[name] != sha else '그대로')
        out.append({'name': name, 'from': s['from'], 'bytes': len(data), 'sha256': sha})
        lines.append(f"| {name} | {len(data):,} | {s['from']} | {state} |")
    for name in spec.get('local', []):
        data = (FILES / name).read_bytes()
        sha = hashlib.sha256(data).hexdigest()
        state = '새로' if name not in old else ('바뀜' if old[name] != sha else '그대로')
        out.append({'name': name, 'from': '(이 폴더에서 직접 씀)', 'bytes': len(data), 'sha256': sha})
        lines.append(f"| {name} | {len(data):,} | (이 폴더에서 직접 씀) | {state} |")
    man.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    (CONTEXT / 'MANIFEST.md').write_text(f'# 배경 묶음 목록 ({now()} KST)\n\nChatGPT 프로젝트에 올릴 파일들은 `context/files/` 에 있다. 「새로」 · 「바뀜」만 다시 올리면 된다.\n\n' + '\n'.join(lines) + f"\n\n합계 {len(out)}개 · {sum(r['bytes'] for r in out):,} 바이트\n", encoding='utf-8')
    print(CONTEXT / 'MANIFEST.md', len(out))


DOMAINS = {'H': 'logistics', 'Q': 'logistics', 'F': 'factory-sim', 'P': 'common-engine'}


def cmd_kb(_a) -> None:
    """지식베이스 시험용 내보내기: results 의 원문마다 머리말을 붙인 사본(kb/docs) + 질문 세트(kb/questions.jsonl).

    원문은 건드리지 않는다. 다시 부르면 kb/ 를 새로 쓴다. 질문 = 대기열 문서의 본문, 정답 문서 = 그 질문의 원문들.
    """
    kb = ROOT / 'kb'; docs = kb / 'docs'; docs.mkdir(parents=True, exist_ok=True)
    domains = dict(DOMAINS)
    dj = ROOT / 'domains.json'   # 머리글자 → 갈래. 질문 문서 머리말에 domain 이 있으면 그것이 먼저다
    if dj.exists():
        domains.update(json.loads(dj.read_text(encoding='utf-8')))
    qlines, n = [], 0
    for i in items():
        m = i['meta']; qid = m.get('id', '')
        folder = RESULTS / qid
        if not folder.is_dir():
            continue
        domain = m.get('domain') or domains.get(qid[:1], 'other')
        expected = []
        for f in sorted(folder.glob('*.md')):
            src = f.stem
            if src == 'crosscheck':
                continue
            name = f'{qid}-{src}.md'
            head = '\n'.join(['---', f'id: {qid}-{src}', f'question_id: {qid}', f'domain: {domain}', f'source: {src}',
                              f"title: {m.get('title','')}", f"origin: {m.get('origin','')}", '---', ''])
            (docs / name).write_text(head + f.read_text(encoding='utf-8'), encoding='utf-8')
            expected.append(name); n += 1
        if expected:
            qlines.append(json.dumps({'id': qid, 'domain': domain, 'title': m.get('title', ''), 'question': re.sub(r'\s+', ' ', i['body']).strip(), 'expected_docs': expected}, ensure_ascii=False))
    (kb / 'questions.jsonl').write_text('\n'.join(qlines) + '\n', encoding='utf-8')
    (kb / 'README.md').write_text(f'# 지식베이스 시험용 내보내기 ({now()} KST)\n\n`python3 tools/loop.py kb` 가 만든다. 원문은 `results/` 에 그대로 있고 이 폴더는 사본이다.\n\n- `docs/` — 원문마다 머리말(id · question_id · domain · source · title)을 붙인 문서 {n}개. domain 은 logistics · factory-sim · common-engine.\n- `questions.jsonl` — 질문 {len(qlines)}개. `expected_docs` 가 그 질문으로 찾아져야 할 문서다(같은 질문에 그록 · 웹 GPT 두 개가 있을 수 있다).\n\n쓰는 법: domain 마다 지식베이스를 나눠 싣고, `questions.jsonl` 의 질문으로 검색해 `expected_docs` 가 상위에 오는지 본다. 질문은 영문, 문서는 영문 · 한국어가 섞여 있다.\n', encoding='utf-8')
    print(kb, n, len(qlines))


def main() -> None:
    p = argparse.ArgumentParser(description='연구 대기열 도우미')
    sub = p.add_subparsers(dest='cmd', required=True)
    sub.add_parser('status').set_defaults(fn=cmd_status)
    r = sub.add_parser('render'); r.add_argument('id'); r.set_defaults(fn=cmd_render)
    m = sub.add_parser('mark'); m.add_argument('id'); m.add_argument('--status'); m.add_argument('--grok'); m.add_argument('--webgpt'); m.add_argument('--note'); m.set_defaults(fn=cmd_mark)
    c = sub.add_parser('collect-grok'); c.add_argument('id'); c.add_argument('--from', dest='source', required=True); c.set_defaults(fn=cmd_collect_grok)
    sub.add_parser('index').set_defaults(fn=cmd_index)
    sub.add_parser('context').set_defaults(fn=cmd_context)
    sub.add_parser('kb').set_defaults(fn=cmd_kb)
    a = p.parse_args()
    a.fn(a)


if __name__ == '__main__':
    main()
