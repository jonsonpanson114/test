# -*- coding: utf-8 -*-
RED='#d7262e'; BLUE='#2f4bb3'
css = r'''
*{margin:0;padding:0;box-sizing:border-box}
body{background:#777}
.slide{position:relative;width:1684px;height:1191px;overflow:hidden;margin:0 auto 20px;font-family:"NJP",sans-serif;color:#fff;background:#fff}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.abs{position:absolute}
.sh{filter:brightness(.36) saturate(1.05)}
.tag{position:absolute;left:56px;top:44px;font:700 19px "OUT";letter-spacing:.18em;text-shadow:0 1px 6px rgba(0,0,0,.7)}
.tag b{display:inline-block;width:34px;height:4px;vertical-align:middle;margin-right:14px}
.tag span{font-family:"NJP";letter-spacing:.08em;font-weight:700;margin-left:12px;font-size:20px}
.pg{position:absolute;right:40px;bottom:30px;font:600 20px "OUT";text-shadow:0 1px 4px rgba(0,0,0,.7)}
.cap{position:absolute;right:104px;bottom:32px;font:500 16px "NJP";opacity:.92;text-shadow:0 1px 4px rgba(0,0,0,.8)}
.body{position:absolute;left:60px;bottom:62px;width:900px;text-shadow:0 1px 5px rgba(0,0,0,.55)}
.body .cols{display:flex;gap:44px}
.body .col{width:428px}
.body h3{font:700 23px/1.4 "NJP";margin-bottom:8px;padding-bottom:7px;border-bottom:1px solid rgba(255,255,255,.55)}
.body p{font:400 18px/1.75 "NJP";opacity:.95}
.gain{margin-top:22px;font:700 24px/1.5 "NJP"}
.gain i{font:700 15px "NJP";font-style:normal;letter-spacing:.12em;margin-right:16px;padding-bottom:2px;border-bottom:3px solid var(--acc)}
.ins{position:absolute;bottom:92px;width:318px;height:212px;overflow:hidden;box-shadow:0 6px 22px rgba(0,0,0,.45)}
.ins img{width:100%;height:100%;object-fit:cover;display:block}
.ins .sh{position:absolute;inset:0;-webkit-mask-image:linear-gradient(to top,#000 0,transparent 70px);mask-image:linear-gradient(to top,#000 0,transparent 70px)}
.ins span{position:absolute;left:12px;bottom:9px;z-index:2;font:600 15px/1.3 "NJP";text-shadow:0 1px 3px rgba(0,0,0,.8)}
.i1{left:1002px}.i2{left:1338px}
.h{position:absolute;font-family:"NJP";font-weight:900}
.h em{font-style:normal}
.sub{font:500 22px/1.7 "NJP"}
.floor{transform-origin:0 0}
.ml{mix-blend-mode:multiply}
'''
def tag(acc,label,sub=''):
    return f'<div class="tag"><b style="background:{acc}"></b>{label}<span>{sub}</span></div>'
def body(c1,c2,gain,acc,extra=''):
    return f'''<div class="body" style="--acc:{acc}"><div class="cols">
<div class="col"><h3>{c1[0]}</h3><p>{c1[1]}</p></div>
<div class="col"><h3>{c2[0]}</h3><p>{c2[1]}</p></div></div>
<div class="gain"><i>設計で決まること</i>{gain}</div>{extra}</div>'''
def ins(a,ca,b,cb):
    return f'<div class="ins i1"><img src="img/{a}.jpg"><img class="sh" src="img/{a}.jpg"><span>{ca}</span></div><div class="ins i2"><img src="img/{b}.jpg"><img class="sh" src="img/{b}.jpg"><span>{cb}</span></div>'
import re as _re
def _shade(inner):
    m=_re.search(r'<img class="bg" src="([^"]+)"(?: style="([^"]*)")?>',inner)
    if not m: return inner
    src,st=m.group(1),(m.group(2) or '')
    def r(mo):
        kind=mo.group(1); h=mo.group(2) or ('430' if kind=='b' else '330')
        d='to top' if kind=='b' else 'to bottom'
        mk=f'linear-gradient({d},#000 0,rgba(0,0,0,.8) {int(int(h)*.45)}px,transparent {h}px)'
        return f'<img class="bg sh" src="{src}" style="{st};-webkit-mask-image:{mk};mask-image:{mk}">'
    return _re.sub(r'<div class="scrim-(b|t)"(?: style="height:(\d+)px")?></div>',r,inner)
def slide(i,inner,style=''):
    inner=_shade(inner)
    return f'<section class="slide" id="s{i}" style="{style}">{inner}</section>'

S=[]
# ---------- 1 cover ----------
S.append(slide(1,f'''
<img class="abs" src="img/i-007.jpg" style="left:0;top:0;width:842px;height:1191px;object-fit:cover;object-position:23% 50%">
<img class="abs" src="img/i-014.jpg" style="left:842px;top:0;width:842px;height:1191px;object-fit:cover;object-position:47% 50%">
{''.join(f'<img class="abs sh" src="img/{a}.jpg" style="left:{x}px;top:0;width:842px;height:1191px;object-fit:cover;object-position:{p};-webkit-mask-image:linear-gradient(to bottom,#000 0,rgba(0,0,0,.7) 250px,transparent 560px,transparent 720px,rgba(0,0,0,.8) 1191px);mask-image:linear-gradient(to bottom,#000 0,rgba(0,0,0,.7) 250px,transparent 560px,transparent 720px,rgba(0,0,0,.8) 1191px)">' for a,x,p in [('i-007',0,'23% 50%'),('i-014',842,'47% 50%')])}
<div class="abs" style="left:841px;top:0;width:2px;height:1191px;background:rgba(255,255,255,.7)"></div>
<div class="tag" style="left:56px"><b style="background:{RED}"></b>OSAKA<span>大阪　19F 会議室 Show</span></div>
<div class="tag" style="left:898px"><b style="background:#5b7bff"></b>NAGOYA<span>名古屋　KOMAZOO 会議室3</span></div>
<div class="h" style="left:56px;top:130px;font-size:104px;line-height:1.18;text-shadow:0 2px 14px rgba(0,0,0,.45)">大阪は、<br><em style="color:#fff;text-decoration:underline;text-decoration-color:#e0353b;text-decoration-thickness:8px;text-underline-offset:10px">使い倒す。</em></div>
<div class="h" style="left:898px;top:130px;font-size:104px;line-height:1.18;text-shadow:0 2px 14px rgba(0,0,0,.45)">名古屋は、<br><em style="color:#fff;text-decoration:underline;text-decoration-color:#5b7bff;text-decoration-thickness:8px;text-underline-offset:10px">動き出す。</em></div>
<div class="abs" style="left:56px;bottom:150px;width:1570px;text-shadow:0 1px 8px rgba(0,0,0,.7)">
 <div style="font:700 26px 'NJP';letter-spacing:.06em;margin-bottom:14px">小松ウオール　大阪・名古屋ショールームのご案内</div>
 <div style="font:500 26px/1.7 'NJP'">並べた展示ではなく、社員が働くオフィスで、<br>使われている間仕切と、作り分けた居場所を見に来てください。</div></div>
<div class="abs" style="left:56px;right:56px;bottom:52px;display:flex;justify-content:space-between;font:500 21px 'NJP';text-shadow:0 1px 6px rgba(0,0,0,.7)">
 <span>小松ウオール工業株式会社　奈良支店</span><span style="font-weight:700;font-size:25px">どちらも駅から徒歩3分以内</span></div>
'''))

# ---------- 2 profile ----------
S.append(slide(2,f'''
<img class="bg" src="img/i-002.jpg" style="object-position:50% 35%">
<img class="bg sh" src="img/i-002.jpg" style="object-position:50% 35%;filter:brightness(.55);-webkit-mask-image:linear-gradient(to bottom,#000 0,transparent 520px);mask-image:linear-gradient(to bottom,#000 0,transparent 520px)">
<img class="bg sh" src="img/i-002.jpg" style="object-position:50% 35%;filter:brightness(.4);-webkit-mask-image:linear-gradient(to right,#000 0,rgba(0,0,0,.7) 600px,transparent 1100px),linear-gradient(to bottom,transparent 520px,#000 700px);-webkit-mask-composite:source-in;mask-image:linear-gradient(to right,#000 0,rgba(0,0,0,.7) 600px,transparent 1100px),linear-gradient(to bottom,transparent 520px,#000 700px);mask-composite:intersect">
<div class="tag"><b style="background:#ffe08a"></b>PROFILE<span>担当の自己紹介</span></div>
<div class="h" style="left:56px;top:120px;font-size:96px;line-height:1.2;text-shadow:0 2px 16px rgba(10,30,70,.55)">はじめまして。<br>奈良支店の<em style="color:#ffe08a">平野</em>です。</div>
<div class="abs" style="left:60px;top:402px;width:780px;font:500 25px/1.8 'NJP';text-shadow:0 1px 10px rgba(10,30,70,.7)">設計事務所を回って、間仕切やトイレブースのご提案をしています。図面が固まる前の、まだふわっとした段階から声をかけてもらえるとうれしいです。</div>
<div class="abs" style="left:60px;top:640px;width:800px;color:#fff;text-shadow:0 1px 4px rgba(0,0,0,.4)">
 <table style="border-collapse:collapse;width:100%;font:500 21px/1.6 'NJP'">
  <tr><td style="width:150px;padding:9px 0;border-top:2px solid #fff;font:700 16px 'NJP';letter-spacing:.14em;color:#bcd0ff">仕事</td><td style="padding:9px 0;border-top:2px solid #fff">設計事務所への提案営業</td></tr>
  <tr><td style="padding:9px 0;border-top:1px solid rgba(255,255,255,.55);font:700 16px 'NJP';letter-spacing:.14em;color:#bcd0ff">取り組み</td><td style="padding:9px 0;border-top:1px solid rgba(255,255,255,.55)">設計者が事務所を越えて話す交流会「建築ラボ」の企画</td></tr>
  <tr><td style="padding:9px 0;border-top:1px solid rgba(255,255,255,.55);font:700 16px 'NJP';letter-spacing:.14em;color:#bcd0ff">得意なこと</td><td style="padding:9px 0;border-top:1px solid rgba(255,255,255,.55)">製品の違いを、比べやすい資料にまとめること<br>AIを積極的に活用してます！</td></tr>
  <tr><td style="padding:9px 0;border-top:1px solid rgba(255,255,255,.55);font:700 16px 'NJP';letter-spacing:.14em;color:#bcd0ff">休みの日</td><td style="padding:9px 0;border-top:1px solid rgba(255,255,255,.55)">ボルダリング、登山、雪山、ロードバイク</td></tr></table></div>
<div class="abs" style="left:60px;top:1000px;width:820px;color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.5)"><div style="font:900 36px/1.4 'NJP'">登るのは山と壁。<span style="color:#ffe08a">相談は、平地で受けます。</span></div>
 <div style="font:500 20px 'NJP';margin-top:6px">ショールームの見学も、日程の調整からお受けします。</div></div>
<div class="abs" style="right:56px;bottom:84px;text-align:right;text-shadow:0 1px 8px rgba(0,0,0,.6)"><div style="font:900 40px 'OUT';letter-spacing:.04em">TEL 0742-32-1311</div></div>
<div class="cap" style="right:104px;bottom:34px">11月 剱岳(富山・北アルプス)</div><div class="pg">02</div>
'''))

# ---------- 3 two showrooms ----------
S.append(slide(3,f'''
<div class="abs" style="left:56px;top:40px;font:500 17px 'OUT';letter-spacing:.2em;color:#666">2 SHOWROOMS</div>
<div class="abs" style="left:56px;top:68px;color:#111;font:900 50px/1.2 'NJP'">同じ小松ウオールでも、<span style="color:{RED}">見せ方</span>がちがう。</div>
<div class="abs" style="left:56px;top:180px;width:790px;height:520px;overflow:hidden"><img src="img/i-006.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 60%">
 <img class="sh" src="img/i-006.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 60%;-webkit-mask-image:linear-gradient(to bottom,#000 0,transparent 45%,transparent 62%,rgba(0,0,0,.9) 100%);mask-image:linear-gradient(to bottom,#000 0,transparent 45%,transparent 62%,rgba(0,0,0,.9) 100%)">
 <div class="abs" style="left:30px;top:24px;font:700 17px 'NJP';letter-spacing:.06em;text-shadow:0 1px 5px rgba(0,0,0,.7)"><span style="border-bottom:3px solid #d7262e;padding-bottom:3px">大阪ショールーム</span>　本町 18F・19F</div>
 <div class="h" style="left:30px;top:74px;font:900 78px/1.0 'OUT';text-shadow:0 2px 12px rgba(0,0,0,.5)">SHOW ROOM?<br>SHOW WORK!</div>
 <div class="abs" style="left:30px;bottom:28px;font:500 20px/1.7 'NJP';text-shadow:0 1px 6px rgba(0,0,0,.8)">製品は、使ってなんぼ。社員が毎日働き、間仕切を使い倒している現場です。</div></div>
<div class="abs" style="left:838px;top:180px;width:790px;height:520px;overflow:hidden"><img src="img/i-021.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 55%">
 <img class="sh" src="img/i-021.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 55%;-webkit-mask-image:linear-gradient(to bottom,#000 0,transparent 45%,transparent 62%,rgba(0,0,0,.9) 100%);mask-image:linear-gradient(to bottom,#000 0,transparent 45%,transparent 62%,rgba(0,0,0,.9) 100%)">
 <div class="abs" style="left:30px;top:24px;font:700 17px 'NJP';letter-spacing:.06em;text-shadow:0 1px 5px rgba(0,0,0,.7)"><span style="border-bottom:3px solid #5b7bff;padding-bottom:3px">名古屋ショールーム</span>　名古屋駅 ミッドランドスクエア 15F</div>
 <div class="h" style="left:30px;top:74px;font:900 90px/1.0 'OUT';text-shadow:0 2px 12px rgba(0,0,0,.5)">KOMAZOO</div>
 <div class="abs" style="left:30px;bottom:28px;font:500 20px/1.7 'NJP';text-shadow:0 1px 6px rgba(0,0,0,.8)">動物は、動き出すことで始まる。2025年に加わった新エリアで、社員が自分に合う居場所を探して働いています。</div></div>
<div class="abs" style="left:56px;top:722px;width:760px;color:#111">
 {''.join(f"""<div style="display:flex;gap:22px;padding:13px 0;border-top:1px solid #ccc"><div style="width:68px;font:700 30px 'OUT';color:{RED}">{p}</div><div><div style="font:700 25px 'NJP'">{t}</div><div style="font:400 18px/1.55 'NJP';color:#444">{d}</div></div></div>""" for p,t,d in [("P5","働く現場で、使われている間仕切を見る","家具が入り、人が使っている状態のまま。"),("P6","会議室で、隣の声を聞き比べる","Wガラスとシングルガラス。ドアは3種。"),("P7","18F で、触って、動かす","サンプルを手に取り、移動間仕切を自分で動かす。")])}
 <div style="margin-top:12px;font:700 19px/1.5 'NJP'"><span style="font-size:15px;letter-spacing:.12em;border-bottom:3px solid {RED};margin-right:14px">設計者にとっての得</span>施主に「完成後の使われ方」を見せながら、仕様を決められる。</div></div>
<div class="abs" style="left:838px;top:722px;width:790px;color:#111">
 {''.join(f"""<div style="display:flex;gap:22px;padding:13px 0;border-top:1px solid #ccc"><div style="width:76px;font:700 30px 'OUT';color:{BLUE}">{p}</div><div><div style="font:700 25px 'NJP'">{t}</div><div style="font:400 18px/1.55 'NJP';color:#444">{d}</div></div></div>""" for p,t,d in [("P9","場所ごとに、作り分けた居場所を巡る","会議室・個室・小上がり・キッチン。性格を動物になぞらえて。"),("P10","会議室で、ガラスと動く壁を比べる","ガラス2種を向かい合わせで。からくりパネル・引き戸も。"),("P11","製品の「進化の途中」を見る","製品の系統樹の壁と、ブースの標準・アレンジ。")])}
 <div style="margin-top:12px;font:700 19px/1.5 'NJP'"><span style="font-size:15px;letter-spacing:.12em;border-bottom:3px solid {BLUE};margin-right:14px">設計者にとっての得</span>「この壁、動かせないか」を、実物の前で相談できる。</div></div>
<div class="pg" style="color:#444;text-shadow:none">03</div>
'''))

# ---------- 4 Osaka intro (approved trial) ----------
S.append(slide(4,f'''
<img class="bg" src="img/i-003.jpg"><div class="scrim-t" style="height:200px"></div>
{tag(RED,'OSAKA SHOWROOM','アーバンネット御堂筋ビル 18F・19F')}
<div class="abs" style="left:330px;top:150px;width:700px;font:500 24px/1.8 'NJP';white-space:nowrap;text-shadow:0 1px 8px rgba(0,0,0,.7)">立っている間仕切を並べた部屋ではありません。<br>社員がここで毎日働き、間仕切を使い倒しています。<br>使われている姿は、新しい案のヒントになります。</div>
<div class="abs" style="left:1218px;top:676px;width:420px;transform-origin:0 0;transform:skewY(-.4deg);text-shadow:0 1px 2px rgba(0,0,0,.25)"><div style="font:900 56px/1.02 'OUT';white-space:nowrap;letter-spacing:-.01em">SHOW ROOM?<br>SHOW WORK!</div><div style="font:900 30px/1.3 'NJP';margin-top:12px">製品は、<span style="color:#fff;text-decoration:underline;text-decoration-color:#e0353b;text-decoration-thickness:3px;text-underline-offset:4px">使ってなんぼ。</span></div></div>
<div class="abs" style="left:62px;bottom:46px;display:flex;gap:46px;font:700 24px 'NJP';text-shadow:0 1px 6px rgba(0,0,0,.7)">
 <div><div style="font:600 16px 'OUT';color:#fff;opacity:.75;margin-bottom:4px">P5</div>19F 働く現場を見る</div><div><div style="font:600 16px 'OUT';color:#fff;opacity:.75;margin-bottom:4px">P6</div>19F 会議室で聞き比べる</div><div><div style="font:600 16px 'OUT';color:#fff;opacity:.75;margin-bottom:4px">P7</div>18F 触って、動かす</div></div>
<div class="cap">19F 執務エリア OSAKA</div><div class="pg">04</div>
'''))

# ---------- 5 Osaka 2/4 ----------
S.append(slide(5,f'''
<img class="bg" src="img/i-004.jpg" style="object-position:50% 50%">
<div class="scrim-b" style="height:340px"></div>
{tag(RED,'OSAKA 2/4','19F 働く現場を見る')}
<div class="h ml" style="left:1070px;top:690px;width:600px;transform-origin:0 0;transform:skewY(-2deg);color:#2a1a0e;font-size:54px;line-height:1.22">社員が働く姿を、<br><em style="color:#b3121b">ありのまま</em>見る。</div>
{body(("執務エリア OSAKA","社員が毎日働いているオフィスを、そのまま見られます。家具が入り、使われている間仕切です。"),("ラウンジ・会議室・窓ぎわの席","ブース Atrium(4タイプ)、レールで動く DECO FRAME、大会議室 COMMONS、窓ぎわの ENGAWA。"),"施主に、完成後の使われ方を見せながら説明できる",RED)}
{ins('i-005','19F DECO FRAME','i-006','19F 大会議室 COMMONS')}
<div class="cap">18F I-PLACE(自立パネル MW-70ST)</div><div class="pg">05</div>
'''))

# ---------- 6 Osaka 3/4 ----------
S.append(slide(6,f'''
<img class="bg" src="img/i-007.jpg">
<div class="scrim-b"></div>
<div class="scrim-t"></div>
{tag(RED,'OSAKA 3/4','19F 会議室で聞き比べる')}
<div class="h" style="left:56px;top:100px;font-size:72px;line-height:1.22;text-shadow:0 2px 14px rgba(0,0,0,.55)">ガラスの透け方と、<br><span style="color:#fff;text-decoration:underline;text-decoration-color:#e0353b;text-decoration-thickness:5px;text-underline-offset:7px">隣の声</span>を確かめる。</div>
{body(("会議室 Show1〜4","Wガラスとシングルガラスの会議室で、隣の声の聞こえ方を内と外から比べられます。"),("受付の GATE1〜3","ドア3種(フラット・フレームレス・Wガラス)を、並べて開け閉めできます。"),"会議室の壁とドアを、どのガラスにするか",RED)}
{ins('i-008','19F 会議室 Show3・4','i-009','19F 受付 GATE のドア')}
<div class="cap">19F 会議室 Show1〜4</div><div class="pg">06</div>
'''))

# ---------- 7 Osaka 4/4 ----------
S.append(slide(7,f'''
<img class="bg" src="img/i-010.jpg">
<div class="scrim-b"></div>
{tag(RED,'OSAKA 4/4','18F 触って、動かす')}
<div class="h" style="left:742px;top:470px;width:330px;font-size:42px;line-height:1.35;color:#1c2230">手に取り、<br><span style="color:#b3121b">自分で動かして</span><br>決める。</div>
{body(("KOMATSU INNOVATION SQUARE","移動間仕切 RW-100D(直角レール)と RW-120D(カーブレール)を動かし比べる。"),("KOMATSU Platform","トイレブース・建具・学校間仕切。メラミンのサンプルと断面を手に取れます。"),"動き出しの重さ・レール・色と表面材",RED,'<div style="margin-top:14px;font:500 17px/1.7 \'NJP\';opacity:.95"><b>体感のあとは、一緒に開発へ。</b>「こうできないか」を持ち込んでください。ここから新しい製品が生まれるかもしれません。</div>')}
{ins('i-011','18F KOMATSU Platform','i-012','19F 受付前の移動間仕切 RW-130D')}
<div class="cap">18F KOMATSU INNOVATION SQUARE</div><div class="pg">07</div>
'''))

# ---------- 8 Nagoya 1/4 (approved trial) ----------
S.append(slide(8,f'''
<img class="bg" src="img/i-001.jpg" style="object-position:60% 50%">
<div style="position:absolute;left:0;top:0;width:100%;height:100%;perspective:1100px;perspective-origin:62% 30%"><div class="floor ml" style="position:absolute;left:735px;top:700px;width:640px;transform:rotateX(52deg) rotateZ(-3deg);color:#1b1f2a">
 <div style="font:700 128px/.95 'OUT';color:{BLUE};letter-spacing:-.01em;margin-bottom:8px">KOMAZOO</div>
 <div style="font:900 44px/1.3 'NJP'">動物は、<br><span style="color:{RED}">動き出す</span>ことで始まる。</div>
 <div style="font:500 21px/1.65 'NJP';margin-top:10px;white-space:nowrap">自由なオフィスで、自分に合う場所を考え、探し、<br>見つけ出す。社員が働くその中で、製品も進化していく。<br>いま見られるのは、その途中の姿です。</div></div></div>
<div class="abs ml" style="left:50px;bottom:40px;color:#1b1f2a">
 <div style="display:flex;gap:30px;font:700 19px 'NJP';margin-bottom:12px">
  <div><div style="font:700 14px 'OUT';color:{BLUE}">P9</div>居場所を巡る</div><div><div style="font:700 14px 'OUT';color:{BLUE}">P10</div>会議室で比べる</div><div><div style="font:700 14px 'OUT';color:{BLUE}">P11</div>進化の途中を見る</div></div>
 <div style="font:500 14px/1.5 'NJP';margin-bottom:12px;width:520px">はじまりは 2023年の Show Move Hub Nagoya。コンセプト MOVE(壁が動く)を、KOMAZOO が引き継いでいます。</div>
 <div style="font:600 14px 'OUT';letter-spacing:.2em;color:{BLUE};margin-bottom:2px">NAGOYA SHOWROOM / MIDLAND SQUARE 15F</div>
 <div style="font:700 22px 'NJP'">名古屋ショールーム　2025年オープン</div></div>
<div class="pg ml" style="color:#1b1f2a;text-shadow:none">08</div>
'''))

# ---------- 9 Nagoya 2/4 ----------
S.append(slide(9,f'''
<img class="bg" src="img/i-014.jpg">
<div class="scrim-t"></div><div class="scrim-b"></div>
{tag('#5b7bff','NAGOYA 2/4','KOMAZOO 1　居場所を巡る')}
<div class="h" style="left:56px;top:96px;font-size:76px;line-height:1.22;text-shadow:0 2px 14px rgba(0,0,0,.5)">自分に合う<span style="color:#fff;text-decoration:underline;text-decoration-color:#5b7bff;text-decoration-thickness:5px;text-underline-offset:7px">居場所</span>を、<br>探して働く。</div>
{body(("場所ごとの性格を、動物で","会議室はカメ・ゴリラ・ペンギン、ワークスペースはカナリア、小上がりはウォンバット、キッチンはカメレオン。"),("場所ごとに、間仕切が違う","曲面ガラスの会議室、マット塗装の個室、自然素材の小上がり。使い方に合わせた作り分けを巡れます。"),"使い方の違う場所を、どう作り分けるか",'#5b7bff')}
{ins('i-015','ワークスペースのサイン(カナリア)','i-016','会議室4 のサイン(ペンギン)')}
<div class="cap">KOMAZOO 会議室3 曲面ガラス GFRAME・PLS</div><div class="pg">09</div>
'''))

# ---------- 10 Nagoya 3/4 ----------
S.append(slide(10,f'''
<img class="bg" src="img/i-017.jpg">
<div class="scrim-t"></div><div class="scrim-b"></div>
{tag('#5b7bff','NAGOYA 3/4','KOMAZOO 2　会議室で比べる')}
<div class="h" style="left:56px;top:96px;font-size:76px;line-height:1.22;text-shadow:0 2px 14px rgba(0,0,0,.5)">ガラスと<span style="color:#fff;text-decoration:underline;text-decoration-color:#5b7bff;text-decoration-thickness:5px;text-underline-offset:7px">動く壁</span>を、<br>並べて比べる。</div>
{body(("ガラスを向かい合わせで","会議室1・2 は STEERA と MW-SR を向かい合わせで比べられます。会議室の中の PIVO も動かせます。"),("動く壁","待合会議室のからくりパネル(MW-110)とオープンシャットウォール、通路の3連引き戸 LW-60H。開けて閉めて、部屋が変わるのを見る。"),"会議室の壁とドアを、どのガラスに。固定か、動かすか",'#5b7bff')}
{ins('i-018','待合会議室 からくりパネル','i-019','通路 3連引き戸 LW-60H')}
<div class="cap">KOMAZOO 会議室1・2</div><div class="pg">10</div>
'''))

# ---------- 11 Nagoya 4/4 ----------
S.append(slide(11,f'''
<img class="bg" src="img/i-020.jpg">
<div class="scrim-b"></div><div class="scrim-t" style="height:260px"></div>
{tag('#5b7bff','NAGOYA 4/4','KOMAZOO 3　進化の途中を見る')}
<div class="h" style="left:1370px;top:300px;width:300px;font-size:50px;line-height:1.35;text-shadow:0 2px 12px rgba(0,0,0,.65)">製品も、<br>いまも<br><span style="color:#fff;text-decoration:underline;text-decoration-color:#5b7bff;text-decoration-thickness:4px;text-underline-offset:6px">進化の</span><br><span style="color:#fff;text-decoration:underline;text-decoration-color:#5b7bff;text-decoration-thickness:4px;text-underline-offset:6px">途中。</span></div>
{body(("レガシーウォール","製品の系統樹を描いた壁。小松ウオールの、まだ知られていない製品の幅が見えます。"),("ブース Agora の標準とアレンジ","標準品とアレンジ品が並んでいます。「ここをこう変えたい」が、その場で話せます。"),"標準でいくか、アレンジするか",'#5b7bff','<div style="margin-top:12px;font:500 17px/1.7 \'NJP\'"><b>一緒に新たな発見を。</b>展示スペースでは、サンプルやモックアップを見て、触って確かめられます。</div>')}
{ins('i-021','ブース Agora','i-022','マット塗装の個室')}
<div class="cap" style="right:104px">KOMAZOO レガシーウォール(製品の系統樹)　設計：建築家・小堀哲夫氏</div><div class="pg">11</div>
'''))

html = '<!doctype html><html lang="ja"><head><meta charset="utf-8"><link rel="stylesheet" href="fonts.css"><style>'+css+'</style></head><body>'+''.join(S)+'</body></html>'
open('deck.html','w',encoding='utf-8').write(html)
print('ok', len(S))
