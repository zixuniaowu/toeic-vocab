#!/usr/bin/env python3
import json
L=[l for l in open('scripts/day63_words.txt',encoding='utf-8').read().split('\n') if l.strip()]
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
T={'tail':('词根 -tail-：切','語根 -tail-：切る'),
'typ':('词根 -typ-：印记；类型','語根 -typ-：刻印・型'),
'log':('词根 -log-：话语；道理','語根 -log-：言葉・道理'),
'dign':('词根 -dign-：值得；尊贵','語根 -dign-：値する・尊い'),
'health':('主题：健康、压力与职场福利','テーマ：健康・ストレスと職場の福利厚生'),
'event':('主题：研讨活动、出差与办公设施','テーマ：シンポジウム・出張とオフィス設備')}
G=[dict(id=k,title_zh=T[k][0],title_ja=T[k][1],words=groups[k]) for k in order]
ws=lambda k:[w['w'] for w in groups[k]]
R=lambda root,o,zh,ja,ez,ej,ex: dict(root=root,origin=o,zh=zh,ja=ja,exp_zh=ez,exp_ja=ej,examples=ex)
roots=[
R('-tail-','Old French tailler, Latin taliare','切','切る','来自古法语 tailler（切）。按尺寸切 → tailor / tailored；切成细块 → detail / detailed；限定（切断）继承 → entail。注意：curtail 本源是拉丁语 curtus（短），只是形态上受 tail 影响，不要当作“切”词根硬拆；retail（零售）原义是“切成小份卖”，已在前面学过。','古フランス語 tailler（切る）から。寸法に合わせて切る → tailor / tailored；細かく切る → detail / detailed；相続を限定（切り詰め）する → entail。注意：curtail の本来の語源はラテン語 curtus（短い）で、tail の影響を受けただけ。retail（小売り）は「小分けに切って売る」で既習。',ws('tail')),
R('-typ-','Greek typos','印记；类型','刻印；型','来自希腊语 typos（打击留下的印记）。成为样式 → typical / typify；不合样式 → atypical；固定的印版 → stereotype；最初的样式 → archetype；类型研究 → typology；铅字排印 → typography。','ギリシャ語 typos（打って残る刻印）から。型どおり → typical / typify；型に合わない → atypical；固定した版 → stereotype；最初の型 → archetype；類型の研究 → typology；活字の組版 → typography。',ws('typ')),
R('-log-','Greek logos','话语；道理','言葉；道理','来自希腊语 logos（话语、道理）。话语穿过两人之间 → dialogue；一个人的话 → monologue；按对应关系讲道理 → analogy / analogous；合乎道理 → logic / logical / logically；不合道理 → illogical。','ギリシャ語 logos（言葉・道理）から。二人の間を行き交う言葉 → dialogue；一人の言葉 → monologue；対応関係で説明する → analogy / analogous；筋が通る → logic / logical / logically；筋が通らない → illogical。',ws('log')),
R('-dign-','Latin dignus','值得；尊贵','値する；尊い','来自拉丁语 dignus（值得的、配得上的）。配得上敬重 → dignity / dignified / dignitary；使显得庄重 → dignify；觉得不配得的对待 → indignant / indignation；认为不值得 → disdain（dis- + dignari）。','ラテン語 dignus（値する）から。敬意に値する → dignity / dignified / dignitary；格を上げる → dignify；不当な扱いに憤る → indignant / indignation；値しないと見なす → disdain（dis- + dignari）。',ws('dign'))]
d=dict(day=63,date='2026-12-05',title_zh='四大词根 + 健康压力与职场福利 + 研讨活动出差与办公设施',title_ja='4つの語根＋健康・ストレスと職場の福利厚生＋シンポジウム・出張とオフィス設備',
 intro_zh='今天的词根是 -tail-（切）、-typ-（印记；类型）、-log-（话语；道理）、-dign-（值得；尊贵）；主题是健康、压力与职场福利，以及研讨活动、出差与办公设施。',
 intro_ja='今日の語根は -tail-（切る）、-typ-（刻印・型）、-log-（言葉・道理）、-dign-（値する）。テーマは健康・ストレスと職場の福利厚生、シンポジウム・出張とオフィス設備。',
 voice='en-US-AriaNeural',roots=roots,groups=G)
print(sum(len(g['words']) for g in G))
json.dump(d,open('data/day63.json','w'),ensure_ascii=False,indent=1)
