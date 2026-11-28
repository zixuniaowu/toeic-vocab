#!/usr/bin/env python3
import json, sys
sys.path.insert(0, 'scripts')
import make_exam_sprint as m
p = m.ROOT / 'data' / 'exam_sprint.json'
d = json.load(open(p, encoding='utf-8'))
used = {r['id'] for v in d['days'].values() for r in v.get('reading', []) + v.get('part6', [])}
rd = [m.rset(3, 156, 157), m.rset(2, 158, 160)]
for r in rd:
    assert r['id'] not in used, r['id']
# every Part 5 item has been used already -> take the 8 least recently used (never-reused-in-a-row)
last, cnt = {}, {}
for k in sorted(d['days'], key=int):
    for x in d['days'][k].get('grammar', []):
        last[x['id']] = int(k); cnt[x['id']] = cnt.get(x['id'], 0) + 1
cand = sorted(m.P5SRC, key=lambda tn: (cnt.get(f'T{tn[0]}-Q{tn[1]}', 0), last.get(f'T{tn[0]}-Q{tn[1]}', 0), tn))
sel = cand[:8]
print([(tn, cnt.get(f'T{tn[0]}-Q{tn[1]}'), last.get(f'T{tn[0]}-Q{tn[1]}')) for tn in sel])
g = m.P([(t, [n]) for t, n in sel])
d['days']['57'] = dict(date='2026-11-29', focus_zh='考后轻复习：Part 5 复习 8 题 + Part 7 两篇（Test 3 / Test 2）',
                       focus_ja='試験後の軽い復習：Part 5 復習8問＋Part 7 の2題（Test 3 / Test 2）',
                       grammar=g, reading=rd)
p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print([x['id'] for x in g], [x['id'] for x in rd])
