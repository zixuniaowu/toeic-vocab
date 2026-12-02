#!/usr/bin/env python3
import json
L=[l for l in open('scripts/day61_words.txt',encoding='utf-8').read().split('\n') if l.strip()]
groups={};order=[];cur=None
for l in L:
    if l.startswith('## '): cur=l[3:]; groups[cur]=[]; order.append(cur); continue
    f=l.split('|'); assert len(f)==12,f[0]
    w,pos,ipa,zh,ja,ex,exz,exj,parts,nz,nj,forms=f
    d=dict(w=w,pos=pos,ipa=ipa,zh=zh,ja=ja,ex=ex,ex_zh=exz,ex_ja=exj,
      parts=[x.split(':') for x in parts.split(';')] if parts else [],
      forms=[x.split('=') for x in forms.split(';')])
    if nz: d['note']=dict(zh=nz,ja=nj)
    groups[cur].append(d)
T={'ject':('词根 -ject-：投；扔','語根 -ject-：投げる'),
'press':('词根 -press-：压','語根 -press-：押す'),
'clud':('词根 -clud- / -clus-：关闭','語根 -clud- / -clus-：閉じる'),
'rupt':('词根 -rupt-：断；破','語根 -rupt-：破る・断つ'),
'supply':('主题：供应中断与物流延误','テーマ：供給の中断と物流の遅れ'),
'decide':('主题：会议表决与决策','テーマ：会議での採決と意思決定')}
G=[dict(id=k,title_zh=T[k][0],title_ja=T[k][1],words=groups[k]) for k in order]
ws=lambda k:[w['w'] for w in groups[k]]
R=lambda root,o,zh,ja,ez,ej,ex: dict(root=root,origin=o,zh=zh,ja=ja,exp_zh=ez,exp_ja=ej,examples=ex)
roots=[
R('-ject-','Latin jacere, jectus','投；扔','投げる','来自拉丁语 jacere（投、扔）及其过去分词 jectus。投进去 → injectable；投向对面 → objectionable；投到中间 → interjection；投到一起 → conjectural；投在下面 → subjectivity；投到前方 → projectors。','ラテン語 jacere（投げる）とその過去分詞 jectus から。中へ投げ入れる → injectable；向かって投げる → objectionable；合間に投げ入れる → interjection；投げ集める → conjectural；下に置く → subjectivity；前へ投げる → projectors。',ws('ject')),
R('-press-','Latin premere, pressus','压','押す','来自拉丁语 premere（压）及其过去分词 pressus。压回去 → repressive；从上压住 → oppressive；压上印记 → impressionable；压到一起 → compressed；解除压缩 → decompression；使处于压力下 → pressurized；压下去 → suppressant。','ラテン語 premere（押す）とその過去分詞 pressus から。押し戻す → repressive；上から押さえる → oppressive；印を押す → impressionable；まとめて押す → compressed；圧縮を解く → decompression；圧力をかける → pressurized；押さえ込む → suppressant。',ws('press')),
R('-clud- / -clus-','Latin claudere, clausus（复合词中为 -cludere, -clusus）','关闭；封闭','閉じる；閉ざす','来自拉丁语 claudere（关闭），在复合词中变为 -cludere / -clusus。分开关起来 → secluded；完全关上 → inconclusive / conclusively；关在门外 → exclusionary / exclusively；堵上 → occlusion；预先堵死 → preclusion。','ラテン語 claudere（閉じる）から。複合語では -cludere / -clusus の形になる。切り離して閉じる → secluded；すっかり閉じる → inconclusive / conclusively；外に閉め出す → exclusionary / exclusively；ふさぐ → occlusion；前もってふさぐ → preclusion。',ws('clud')),
R('-rupt-','Latin rumpere, ruptus','断；破','破る；断つ','来自拉丁语 rumpere（打破）及其过去分词 ruptus。彻底破坏 → corruptible；折断离开 → abruptness；破土而出 → erupted；破裂 → ruptured；打散 → disruptions；中途折断 → interruptions；bankruptcies 来自意大利语 banca rotta“破掉的长凳”。','ラテン語 rumpere（破る）とその過去分詞 ruptus から。すっかり壊す → corruptible；断ち切って離す → abruptness；突き破って出る → erupted；破れる → ruptured；ばらばらにする → disruptions；途中で断つ → interruptions；bankruptcies はイタリア語 banca rotta「壊れた台」から。',ws('rupt'))]
d=dict(day=61,date='2026-12-03',title_zh='四大词根 + 供应中断与物流延误 + 会议表决与决策',title_ja='4つの語根＋供給の中断と物流の遅れ＋会議での採決と意思決定',
 intro_zh='今天的词根是 -ject-（投）、-press-（压）、-clud-（关闭）、-rupt-（破）；主题是供应中断与物流延误，以及会议表决与决策。',
 intro_ja='今日の語根は -ject-（投げる）、-press-（押す）、-clud-（閉じる）、-rupt-（破る）。テーマは供給の中断と物流の遅れ、会議での採決と意思決定。',
 voice='en-US-AriaNeural',roots=roots,groups=G)
print(sum(len(g['words']) for g in G))
json.dump(d,open('data/day61.json','w'),ensure_ascii=False,indent=1)
