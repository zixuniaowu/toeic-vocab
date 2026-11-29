#!/usr/bin/env python3
import json
L=[l for l in open('scripts/day58_words.txt',encoding='utf-8').read().split('\n') if l.strip()]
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
T={'voc':('词根 -voc- / -vok-：呼叫；声音','語根 -voc- / -vok-：呼ぶ・声'),
'ambi':('词根 ambi- / amb-：周围；两边','語根 ambi- / amb-：周囲・両側'),
'dict':('词根 -dict- / -dic-：说','語根 -dict- / -dic-：言う'),
'fer':('词根 -fer-：携带','語根 -fer-：運ぶ'),
'attitude':('主题：职场能力与性格特质','テーマ：職場での能力と人柄'),
'risk':('主题：风险、计划与可行性','テーマ：リスク・計画・実現可能性')}
G=[dict(id=k,title_zh=T[k][0],title_ja=T[k][1],words=groups[k]) for k in order]
ws=lambda k:[w['w'] for w in groups[k]]
R=lambda root,o,zh,ja,ez,ej,ex: dict(root=root,origin=o,zh=zh,ja=ja,exp_zh=ez,exp_ja=ej,examples=ex)
roots=[
R('-voc- / -vok-','Latin vocare, vox','呼叫；声音','呼ぶ；声','来自拉丁语 vocare（呼唤）和 vox（声音）。内心的召唤 → vocation；召集 → convoke；唤起 → evoke；撤回 → revoke；挑动 → provoke；说法模棱两可 → equivocal。','ラテン語 vocare（呼ぶ）と vox（声）から。天職 → vocation；招集する → convoke；呼び起こす → evoke；取り消す → revoke；挑発する → provoke；どちらとも取れる → equivocal。',ws('voc')),
R('ambi- / amb-','Latin ambi-, ambire','周围；两边；绕行','周囲；両側；巡る','来自拉丁语 ambi-（周围、两边）。环绕的 → ambient；意思往两边摇 → ambiguous；两种感情拉扯 → ambivalent；四处拉票求职位 → ambition。⚠️ ambulance 来自 ambulare（行走），不是同一词根。','ラテン語 ambi-（周囲・両側）から。取り巻く → ambient；意味が両側に揺れる → ambiguous；二つの感情が引き合う → ambivalent；票を求めて歩き回る → ambition。⚠️ ambulance は ambulare（歩く）由来で別語根。',ws('ambi')),
R('-dict- / -dic-','Latin dicere, dictare','说；宣告','言う；宣言する','来自拉丁语 dicere（说）和 dictare（口述）。事先说 → predict；说相反的话 → contradict；口述 → dictate；词语集 → dictionary；发号施令的人 → dictator。','ラテン語 dicere（言う）と dictare（口述する）から。前もって言う → predict；反対のことを言う → contradict；口述する → dictate；言葉の集まり → dictionary；命令を下す人 → dictator。',ws('dict')),
R('-fer-','Latin ferre','携带；带来','運ぶ；もたらす','来自拉丁语 ferre（携带）。带到面前 → offer；往不同方向带 → differ；带回去查 → reference；带来荣誉 → confer；往后带 → defer。⚠️ fertile（肥沃）来自同一词根“结果实”，但 prefer 的 -fer 同源。','ラテン語 ferre（運ぶ）から。相手の前に運ぶ → offer；別々に運ぶ → differ；元へ運ぶ → reference；栄誉を運ぶ → confer；後ろへ運ぶ → defer。',ws('fer'))]
d=dict(day=58,date='2026-11-30',title_zh='四大词根 + 职场能力与性格特质 + 风险、计划与可行性',title_ja='4つの語根＋職場での能力と人柄＋リスク・計画・実現可能性',
 intro_zh='今天的词根是 -voc-（呼叫）、ambi-（周围）、-dict-（说）、-fer-（携带）；主题是职场能力与性格特质，以及风险、计划与可行性。',
 intro_ja='今日の語根は -voc-（呼ぶ）、ambi-（周囲）、-dict-（言う）、-fer-（運ぶ）。テーマは職場での能力と人柄、リスク・計画・実現可能性。',
 voice='en-US-AriaNeural',roots=roots,groups=G)
print(sum(len(g['words']) for g in G))
json.dump(d,open('data/day58.json','w'),ensure_ascii=False,indent=1)
