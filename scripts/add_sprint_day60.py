#!/usr/bin/env python3
import json, sys, re
sys.path.insert(0, 'scripts')
import make_exam_sprint as m
p = m.ROOT / 'data' / 'exam_sprint.json'
d = json.load(open(p, encoding='utf-8'))
last, cnt, lastg, cntg = {}, {}, {}, {}
for k in sorted(d['days'], key=int):
    for r in d['days'][k].get('reading', []):
        last[r['id']] = int(k); cnt[r['id']] = cnt.get(r['id'], 0) + 1
    for x in d['days'][k].get('grammar', []):
        lastg[x['id']] = int(k); cntg[x['id']] = cntg.get(x['id'], 0) + 1
c = sorted((i for i in cnt if i not in ('T2-Q151-152','T1-Q151-152')), key=lambda i: (cnt[i], last[i], i))
rd = []
for i in c[:2]:
    t, a, b = map(int, re.match(r'T(\d)-Q(\d+)-(\d+)$', i).groups())
    rd.append(m.rset(t, a, b))
cand = sorted(m.P5SRC, key=lambda tn: (cntg.get(f'T{tn[0]}-Q{tn[1]}', 0), lastg.get(f'T{tn[0]}-Q{tn[1]}', 0), tn))
sel = cand[:8]
g = m.P([(t, [n]) for t, n in sel])
d['days']['60'] = dict(date='2026-12-02', focus_zh='考后轻复习：Part 5 复习 8 题 + Part 7 两篇',
                       focus_ja='試験後の軽い復習：Part 5 復習8問＋Part 7 の2題', grammar=g, reading=rd)
p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print([x['id'] for x in g], [x['id'] for x in rd], [len(r['questions']) for r in rd])
