#!/usr/bin/env python3
import json
L=[l for l in open('scripts/day59_words.txt',encoding='utf-8').read().split('\n') if l.strip()]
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
T={'spect':('词根 -spect- / -spec-：看','語根 -spect- / -spec-：見る'),
'tract':('词根 -tract-：拉；拖','語根 -tract-：引く'),
'pend':('词根 -pend- / -pens- / -pond-：悬挂；称重','語根 -pend- / -pens- / -pond-：ぶら下げる・量る'),
'mit':('词根 -mit- / -miss-：送；放','語根 -mit- / -miss-：送る・放つ'),
'trait':('主题：职场态度与行事风格','テーマ：職場での態度と仕事ぶり'),
'scope':('主题：范围、位置与业务状态','テーマ：範囲・位置・業務の状態')}
G=[dict(id=k,title_zh=T[k][0],title_ja=T[k][1],words=groups[k]) for k in order]
ws=lambda k:[w['w'] for w in groups[k]]
R=lambda root,o,zh,ja,ez,ej,ex: dict(root=root,origin=o,zh=zh,ja=ja,exp_zh=ez,exp_ja=ej,examples=ex)
roots=[
R('-spect- / -spec-','Latin specere, spectare','看；观察','見る；観察する','来自拉丁语 specere（看）和 spectare（注视）。四下看 → circumspect；看透 → perspicacious；看鸟占卜 → auspicious；向内看 → introspection；回头看 → respect；外观、种类 → specialty。','ラテン語 specere（見る）と spectare（見つめる）から。周りを見る → circumspect；見通す → perspicacious；鳥を見て占う → auspicious；内側を見る → introspection；振り返って見る → respect；外観・種類 → specialty。',ws('spect')),
R('-tract-','Latin trahere, tractus','拉；拖','引く','来自拉丁语 trahere（拉）的过去分词 tractus。拉出来 → extraction；拉向自己 → attractiveness；往前拉长 → protraction；拉在一起 → contractual；抽离 → abstraction；往回拉 → retraction。','ラテン語 trahere（引く）の過去分詞 tractus から。引き出す → extraction；引き寄せる → attractiveness；前へ引き延ばす → protraction；共に引き合う → contractual；引き離す → abstraction；引き戻す → retraction。',ws('tract')),
R('-pend- / -pens- / -pond-','Latin pendere, pensare, ponderare','悬挂；称重；支付','ぶら下がる；量る；支払う','来自拉丁语 pendere（悬挂）、pensare（称重）、ponderare（掂量）。吊在下面 → dependency；挂上去 → appendage；称平 → compensatory；定期付钱 → pensioner；掂量 → ponder。','ラテン語 pendere（ぶら下がる）、pensare（量る）、ponderare（量って考える）から。下に吊るされる → dependency；付いている → appendage；釣り合わせる → compensatory；定期的な支払い → pensioner；量って考える → ponder。',ws('pend')),
R('-mit- / -miss-','Latin mittere, missus','送；放','送る；放つ','来自拉丁语 mittere（送）的过去分词 missus。放在下位 → submissive；先送出话 → promissory；被送出的信 → missive；被派出的人 → missionary。','ラテン語 mittere（送る）の過去分詞 missus から。下に置く → submissive；言葉を先に送る → promissory；送られたもの → missive；派遣された人 → missionary。',ws('mit'))]
d=dict(day=59,date='2026-12-01',title_zh='四大词根 + 职场态度与行事风格 + 范围、位置与业务状态',title_ja='4つの語根＋職場での態度と仕事ぶり＋範囲・位置・業務の状態',
 intro_zh='今天的词根是 -spect-（看）、-tract-（拉）、-pend-（悬挂；称重）、-mit-（送）；主题是职场态度与行事风格，以及范围、位置与业务状态。',
 intro_ja='今日の語根は -spect-（見る）、-tract-（引く）、-pend-（ぶら下がる・量る）、-mit-（送る）。テーマは職場での態度と仕事ぶり、範囲・位置・業務の状態。',
 voice='en-US-AriaNeural',roots=roots,groups=G)
print(sum(len(g['words']) for g in G))
json.dump(d,open('data/day59.json','w'),ensure_ascii=False,indent=1)
