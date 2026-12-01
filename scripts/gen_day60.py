#!/usr/bin/env python3
import json
L=[l for l in open('scripts/day60_words.txt',encoding='utf-8').read().split('\n') if l.strip()]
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
T={'port':('词根 -port-：搬运；携带','語根 -port-：運ぶ'),
'duc':('词根 -duc- / -duct-：引导；带领','語根 -duc- / -duct-：導く'),
'script':('词根 -scrib- / -script-：写','語根 -scrib- / -script-：書く'),
'vert':('词根 -vert- / -vers-：转','語根 -vert- / -vers-：回す・向きを変える'),
'nego':('主题：谈判、分歧与妥协','テーマ：交渉・意見の相違・妥協'),
'cost':('主题：预算、节俭与浪费','テーマ：予算・倹約・浪費')}
G=[dict(id=k,title_zh=T[k][0],title_ja=T[k][1],words=groups[k]) for k in order]
ws=lambda k:[w['w'] for w in groups[k]]
R=lambda root,o,zh,ja,ez,ej,ex: dict(root=root,origin=o,zh=zh,ja=ja,exp_zh=ez,exp_ja=ej,examples=ex)
roots=[
R('-port-','Latin portare','搬运；携带','運ぶ；携える','来自拉丁语 portare（搬运）。运进来 → importation；跨越搬运 → transportable；运离 → deportation；把消息带回 → reportage；带着自己走 → comport。注意：proportional 来自 portio（份额），opportunistic 来自 portus（港口），都不是“搬运”，只作对比。','ラテン語 portare（運ぶ）から。運び入れる → importation；越えて運ぶ → transportable；運び去る → deportation；情報を持ち帰る → reportage；自分を運ぶ → comport。注意：proportional は portio（取り分）、opportunistic は portus（港）由来で「運ぶ」ではなく、対比のために載せた。',ws('port')),
R('-duc- / -duct-','Latin ducere, ductus','引导；带领；拉','導く；率いる；引く','来自拉丁语 ducere（引导）及其过去分词 ductus。可被拉长 → ductile；引出结论 → deducible；引向一般 → inductive；再次产出 → reproducible；向前引出 → producer；引离正道 → seductive。','ラテン語 ducere（導く）とその過去分詞 ductus から。引き伸ばせる → ductile；導き出せる → deducible；一般へ導く → inductive；再び生み出せる → reproducible；前へ導き出す → producer；正道から引き離す → seductive。',ws('duc')),
R('-scrib- / -script-','Latin scribere, scriptus','写','書く','来自拉丁语 scribere（写）及其过去分词 scriptus。写在下面 → subscript；照写好的 → scripted；公开写上名单禁止 → proscribe；在周围画线 → circumscribed；能写下来 → describable。','ラテン語 scribere（書く）とその過去分詞 scriptus から。下に書く → subscript；書かれたとおり → scripted；名簿に公示して禁じる → proscribe；周囲に線を引く → circumscribed；書き表せる → describable。',ws('script')),
R('-vert- / -vers-','Latin vertere, versus','转；转向','回す；向きを変える','来自拉丁语 vertere（转）及其过去分词 versus。多方转向 → versatility；整个转过来 → conversely；转向对立面 → controvert；向内转 → introverted；从下翻转 → subversive；转回去 → irreversible；转开 → averse；朝向对方 → adversarial。','ラテン語 vertere（回す）とその過去分詞 versus から。いろいろな方向へ向く → versatility；ひっくり返して → conversely；反対側へ向ける → controvert；内向きに回す → introverted；下から覆す → subversive；元へ戻せない → irreversible；顔を背ける → averse；相手に顔を向ける → adversarial。',ws('vert'))]
d=dict(day=60,date='2026-12-02',title_zh='四大词根 + 谈判、分歧与妥协 + 预算、节俭与浪费',title_ja='4つの語根＋交渉・意見の相違・妥協＋予算・倹約・浪費',
 intro_zh='今天的词根是 -port-（搬运）、-duc-（引导）、-scrib-（写）、-vert-（转）；主题是谈判、分歧与妥协，以及预算、节俭与浪费。',
 intro_ja='今日の語根は -port-（運ぶ）、-duc-（導く）、-scrib-（書く）、-vert-（回す）。テーマは交渉・意見の相違・妥協、予算・倹約・浪費。',
 voice='en-US-AriaNeural',roots=roots,groups=G)
print(sum(len(g['words']) for g in G))
json.dump(d,open('data/day60.json','w'),ensure_ascii=False,indent=1)
