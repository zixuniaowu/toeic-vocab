#!/usr/bin/env python3
import json
L=[l for l in open('scripts/day57_words.txt',encoding='utf-8').read().split('\n') if l.strip()]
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
T={'orig':('词根 -orig- / -ori-：升起；起源','語根 -orig- / -ori-：昇る・起源'),
'fail':('词根 -fail- / -fall- / -fault-：欺骗；出错','語根 -fail- / -fall- / -fault-：欺く・誤る'),
'integr':('词根 -integr-：完整','語根 -integr-：完全'),
'bat':('词根 -bat-：打；斗','語根 -bat-：打つ・戦う'),
'perf':('主题：绩效考核与员工表彰','テーマ：人事評価と社員表彰'),
'sw':('主题：软件上线与系统升级','テーマ：ソフトウェア導入とシステム更新')}
G=[dict(id=k,title_zh=T[k][0],title_ja=T[k][1],words=groups[k]) for k in order]
ws=lambda k:[w['w'] for w in groups[k]]
R=lambda root,o,zh,ja,ez,ej,ex: dict(root=root,origin=o,zh=zh,ja=ja,exp_zh=ez,exp_ja=ej,examples=ex)
roots=[
R('-orig- / -ori-','Latin oriri, origo','升起；起源','昇る；起源','来自拉丁语 oriri（升起、出现）和 origo（起源）。起点 → origin；最初的 → original；发起 → originate；东方（日出处）→ orient，引申为“定位、熟悉环境”。','ラテン語 oriri（昇る・生じる）と origo（起源）から。起点 → origin；最初の → original；始める → originate；東（日の出）→ orient、そこから「方向づける・慣れさせる」。',ws('orig')),
R('-fail- / -fall- / -fault-','Latin fallere','欺骗；使失望；出错','欺く；失望させる；誤る','来自拉丁语 fallere（欺骗、使人落空），经古法语 faillir / faute。落空 → fail / failure；过错 → fault；会出错 → fallible；谬误 → fallacy。⚠️ fall（落下）是另一个来源，不是此词根。','ラテン語 fallere（欺く・当てを外す）から。古フランス語 faillir / faute を経由。失敗 → fail / failure；過失 → fault；誤りうる → fallible；誤り → fallacy。⚠️ fall（落ちる）は別源。',ws('fail')),
R('-integr-','Latin integer','完整；未被触碰','完全；手つかず','来自拉丁语 integer（完整的，字面“未被触碰”）。整体 → integral；合成整体 → integrate / integration；拆散 → disintegrate；entire 也经古法语来自 integer。','ラテン語 integer（完全な、字義は「手つかず」）から。全体 → integral；一つにまとめる → integrate / integration；ばらばらになる → disintegrate；entire も古フランス語経由で integer 由来。',ws('integr')),
R('-bat-','Latin battuere','击打；搏斗','打つ；戦う','来自拉丁语 battuere（击打）。互相打 → combat；打下去、减弱 → abate；战斗 → battle；debate（辩论）也是 de- + battre。⚠️ battery 来自同源，但本站已讲过。','ラテン語 battuere（打つ）から。打ち合う → combat；打ち下ろして弱める → abate；戦い → battle；debate（討論）も de- + battre。',ws('bat'))]
d=dict(day=57,date='2026-11-29',title_zh='四大词根 + 绩效考核与员工表彰 + 软件上线与系统升级',title_ja='4つの語根＋人事評価と社員表彰＋ソフトウェア導入とシステム更新',
 intro_zh='今天的词根是 -orig-（起源）、-fail-（出错）、-integr-（完整）、-bat-（打）；主题是绩效考核与员工表彰，以及软件上线与系统升级。',
 intro_ja='今日の語根は -orig-（起源）、-fail-（誤る）、-integr-（完全）、-bat-（打つ）。テーマは人事評価と社員表彰、ソフトウェア導入とシステム更新。',
 voice='en-US-AriaNeural',roots=roots,groups=G)
print(sum(len(g['words']) for g in G))
json.dump(d,open('data/day57.json','w'),ensure_ascii=False,indent=1)
