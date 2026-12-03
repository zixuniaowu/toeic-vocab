#!/usr/bin/env python3
import json
L=[l for l in open('scripts/day62_words.txt',encoding='utf-8').read().split('\n') if l.strip()]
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
T={'mort':('词根 -mort-：死','語根 -mort-：死'),
'son':('词根 -son-：声音','語根 -son-：音'),
'sper':('词根 -sper- / -spair-：希望','語根 -sper- / -spair-：希望'),
'crit':('词根 -crit-：判断；分辨','語根 -crit-：判断する・見分ける'),
'service':('主题：客户投诉与服务补救','テーマ：顧客の苦情とサービスの挽回'),
'event':('主题：会议活动与现场安排','テーマ：会議・イベントと会場運営')}
G=[dict(id=k,title_zh=T[k][0],title_ja=T[k][1],words=groups[k]) for k in order]
ws=lambda k:[w['w'] for w in groups[k]]
R=lambda root,o,zh,ja,ez,ej,ex: dict(root=root,origin=o,zh=zh,ja=ja,exp_zh=ez,exp_ja=ej,examples=ex)
roots=[
R('-mort-','Latin mors, mortis','死','死','来自拉丁语 mors（死亡），属格 mortis。与死有关的状态 → mortality；不会死 → immortal；使羞得想死 → mortify；将死的 → moribund；死后的检查 → postmortem（职场里指项目复盘）。','ラテン語 mors（死）、属格 mortis から。死に関わる状態 → mortality；死なない → immortal；死ぬほど恥ずかしくさせる → mortify；死にかけの → moribund；死後の検査 → postmortem（職場ではプロジェクトの振り返り）。',ws('mort')),
R('-son-','Latin sonus','声音','音','来自拉丁语 sonus（声音）。声音回响 → resonate；声音不合 → dissonance；声音一起 → consonant；一个声音 → unison；超出声音 → ultrasonic / supersonic。','ラテン語 sonus（音）から。音が響き返す → resonate；音が合わない → dissonance；音が一緒に鳴る → consonant；一つの音 → unison；音を超える → ultrasonic / supersonic。',ws('son')),
R('-sper- / -spair-','Latin sperare, spes','希望','希望','来自拉丁语 sperare（希望）和 spes（希望）。顺着希望发展 → prosper / prosperity / prosperous；失去希望 → desperate / despair / desperation。','ラテン語 sperare（望む）、spes（希望）から。望みどおりに進む → prosper / prosperity / prosperous；希望を失う → desperate / despair / desperation。',ws('sper')),
R('-crit-','Greek krinein, kritikos','判断；分辨','判断する；見分ける','来自希腊语 krinein（分辨、判断）和 kritikos（善于判断的）。做判断 → criticize / critique；判断的标准 → criteria；需要判断的关头 → critical；不做判断 → uncritical；判断过头 → hypercritical。','ギリシャ語 krinein（見分ける・判断する）、kritikos（判断に長けた）から。判断を下す → criticize / critique；判断の基準 → criteria；判断が迫られる局面 → critical；判断しない → uncritical；判断が行き過ぎ → hypercritical。',ws('crit'))]
d=dict(day=62,date='2026-12-04',title_zh='四大词根 + 客户投诉与服务补救 + 会议活动与现场安排',title_ja='4つの語根＋顧客の苦情とサービスの挽回＋会議・イベントと会場運営',
 intro_zh='今天的词根是 -mort-（死）、-son-（声音）、-sper-（希望）、-crit-（判断）；主题是客户投诉与服务补救，以及会议活动与现场安排。',
 intro_ja='今日の語根は -mort-（死）、-son-（音）、-sper-（希望）、-crit-（判断する）。テーマは顧客の苦情とサービスの挽回、会議・イベントと会場運営。',
 voice='en-US-AriaNeural',roots=roots,groups=G)
print(sum(len(g['words']) for g in G))
json.dump(d,open('data/day62.json','w'),ensure_ascii=False,indent=1)
