import subprocess
FONT='''@font-face{font-family:"Zen Maru Gothic";src:url("assets/fonts/ZenMaruGothic-Bold.ttf");font-weight:700}
@font-face{font-family:"Zen Maru Gothic";src:url("assets/fonts/ZenMaruGothic-Black.ttf");font-weight:900}'''
BASE='''#root{position:absolute;inset:0;font-family:"Zen Maru Gothic";color:#F7F3E8}
.t{position:absolute;left:192px;width:696px;text-align:center;font-weight:900;line-height:1.35}
.g{color:#8DBBA3}.y{color:#F2C14E}.r{color:#E8816F}
.chip{display:inline-block;border:4px solid #8DBBA3;color:#8DBBA3;border-radius:999px;padding:6px 34px;font-weight:900}
.small{font-weight:700;opacity:.85}
svg{position:absolute}'''
INK="#F7F3E8"; DIM="#3B5B82"; G="#8DBBA3"; Y="#F2C14E"; RED="#E8816F"
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
V=[dur(f'voice/v{i}.wav') for i in range(1,9)]
D=[round(v+0.5,2) for v in V]; D[7]=round(D[7]+1.2,2)
MOON=f'<path d="M0 -50 A50 50 0 1 0 45 22 A40 40 0 1 1 0 -50 Z" fill="{Y}"/>'
def futon(pid, sitting=False):
    if sitting:
        fig=f'''<g stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none">
<circle cx="200" cy="150" r="45"/><line x1="200" y1="195" x2="215" y2="320"/>
<path d="M210 230 L300 290 L380 300"/><path d="M215 320 L420 320 L560 320"/></g>'''
    else:
        fig=f'''<g id="{pid}-body" stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none">
<circle cx="120" cy="270" r="45"/><line x1="165" y1="285" x2="380" y2="300"/>
<path d="M380 300 L470 220 L590 300"/><path d="M215 290 L330 225 L505 250"/></g>
<path id="{pid}-zz" d="M500 305 l15 -22 l15 22 l15 -22 l15 22" stroke="{G}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'''
    return f'''<svg id="{pid}" viewBox="0 0 700 480" style="left:190px;width:700px;height:480px">
<rect x="40" y="330" width="620" height="56" rx="28" fill="{DIM}"/><ellipse cx="110" cy="322" rx="70" ry="22" fill="#2C4868"/>
<g id="{pid}-moon" transform="translate(600 80)">{MOON}</g>{fig}</svg>'''
def person(x, y, s=1, extra=''):
    return f'''<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" fill="none">
<circle cx="0" cy="-120" r="30"/><line x1="0" y1="-90" x2="0" y2="0"/><path d="M-40 -30 L0 -70 L40 -30"/><path d="M-30 80 L0 0 L30 80"/>{extra}</g>'''
def scene(sid, body, css, js):
    return f'''<template>
  <style>
{FONT}
{BASE}
{css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{sid}"] = tl;
  </script>
</template>
'''
def up(sel,t,d=0.4): return f'    tl.fromTo("{sel}", {{ opacity: 0, y: 28 }}, {{ opacity: 1, y: 0, duration: {d}, ease: "power2.out" }}, {t});\n'
def pop(sel,t): return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "back.out(3)" }}, {t});\n'
def out(sel,t): return f'    tl.to("{sel}", {{ opacity: 0, duration: 0.3 }}, {t});\n'
def fin(sel,t): return f'    tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {t});\n'
S=[]
# 1 hook
S.append(("hook",f'''<div id="h-day" class="t" style="top:300px;font-size:42px"><span class="chip">30日つづけたら、どうなる? #2</span></div>
<div id="h-l1" class="t" style="top:400px;font-size:84px">夜の<span class="g">足のつり</span></div>
<div id="h-l2" class="t y" style="top:525px;font-size:66px">寝る前にのばしたら?</div>
{futon("h-fig")}''',"#h-fig{top:720px}",
up("#h-l1",0.05)+pop("#h-l2",0.6)+
'    tl.fromTo("#h-fig-zz", { opacity: 0.2 }, { opacity: 1, duration: 0.25, yoyo: true, repeat: 9, ease: "none" }, 0.2);\n'
'    tl.fromTo("#h-fig-body", { rotation: 0, svgOrigin: "380 300" }, { rotation: -3, svgOrigin: "380 300", duration: 0.3, yoyo: true, repeat: 7, ease: "sine.inOut" }, 0.2);\n'))
# 2 study
people=''.join(person(70+i*93,140,0.62) for i in range(7))
weeks=''.join(f'<div id="s-w{i}" class="wk">{i}</div>' for i in range(1,7))
S.append(("study",f'''<div id="s-l1" class="t" style="top:300px;font-size:60px">55歳以上・<span class="y">80人</span>の研究</div>
<svg id="s-ppl" viewBox="0 0 700 200" style="left:190px;top:400px;width:700px;height:200px">{people}</svg>
<div id="s-l2" class="t" style="top:640px;font-size:72px">期間は<span class="y">6週間</span></div>
<div id="s-l3" class="t small" style="top:740px;font-size:44px">(30日より少し長め)</div>
<div id="s-wl" class="t g" style="top:840px;font-size:40px">WEEK</div>
<div id="s-row">{weeks}</div>
<div id="s-day" class="t" style="top:1060px;font-size:48px"><span class="chip">DAY <span id="s-num">1</span></span></div>''',
'''#s-row{position:absolute;top:910px;left:192px;width:696px;display:flex;justify-content:space-between}
.wk{width:104px;height:104px;border-radius:50%;border:6px solid #3B5B82;display:flex;align-items:center;justify-content:center;font-size:52px;font-weight:900}''',
up("#s-l1",0.1)+fin("#s-ppl",0.6)+up("#s-l2",3.6)+up("#s-l3",4.2)+up("#s-wl",4.4)+
''.join(f'    tl.fromTo("#s-w{i}", {{ opacity: 0.25, scale: 0.85, backgroundColor: "rgba(0,0,0,0)" }}, {{ opacity: 1, scale: 1, backgroundColor: "#2E5F4B", duration: 0.3, ease: "back.out(2)" }}, {round(4.5+i*0.45,2)});\n' for i in range(1,7))+
up("#s-day",4.6)+'    const c = { v: 1 }; tl.fromTo(c, { v: 1 }, { v: 42, duration: 2.7, ease: "none", onUpdate: () => { document.querySelector("#s-num").textContent = Math.round(c.v); } }, 4.95);\n'))
# 3 method
stretcher=f'''<g stroke="{INK}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" fill="none">
<circle cx="150" cy="70" r="30"/><line x1="145" y1="100" x2="120" y2="200"/><path d="M140 130 L200 150 L240 140"/>
<path d="M120 200 L160 260 L165 320"/><path d="M120 200 L60 320"/></g><ellipse cx="80" cy="285" rx="16" ry="34" transform="rotate(25 80 285)" fill="{G}" opacity=".55"/>'''
S.append(("method",f'''<div id="m-l1" class="t" style="top:300px;font-size:60px">毎晩・<span class="y">寝る直前</span>に</div>
<div id="m-lab1" class="col" style="left:192px;top:400px"><span class="g" style="font-size:42px">ストレッチの組</span></div>
<div id="m-lab2" class="col" style="left:552px;top:400px"><span style="font-size:42px;opacity:.85">ふだんどおりの組</span></div>
<svg id="m-f1" viewBox="0 0 300 340" style="left:210px;top:490px;width:300px;height:340px">{stretcher}</svg>
<svg id="m-f2" viewBox="0 0 300 340" style="left:570px;top:490px;width:300px;height:340px">{person(150,220,1)}</svg>
<div id="m-t1" class="col" style="left:192px;top:860px;font-size:40px">ふくらはぎ・<br>太もも裏の<br><span class="g">ストレッチ</span></div>
<div id="m-t2" class="col" style="left:552px;top:860px;font-size:40px">決まった<br>ストレッチなし<br>(ふだんどおり)</div>
<svg id="m-moons" viewBox="0 0 700 100" style="left:190px;top:1100px;width:700px;height:100px">{''.join(f'<g id="m-mo{i}" transform="translate({70+i*112} 50) scale(.7)">{MOON}</g>' for i in range(6))}</svg>''',
".col{position:absolute;width:336px;text-align:center;font-weight:900;line-height:1.35}",
up("#m-l1",0.1)+up("#m-lab1",0.8)+fin("#m-f1",0.9)+up("#m-t1",1.6)+up("#m-lab2",4.3)+fin("#m-f2",4.4)+up("#m-t2",5.0)+
''.join(f'    tl.fromTo("#m-mo{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {round(1.2+i*0.9,2)});\n' for i in range(6))))
# 4 answer
S.append(("answer",'''<div id="a-l1" class="t" style="top:320px;font-size:50px">足がつる回数の減り方の差</div>
<div id="a-l1b" class="t small" style="top:400px;font-size:44px">(ひとばんあたり)</div>
<div id="a-diff" class="t y" style="top:530px;font-size:150px">差 約1.2回</div>
<div id="a-l2" class="t" style="top:800px;font-size:52px">ストレッチの組が</div>
<div id="a-l3" class="t" style="top:880px;font-size:52px"><span class="g">平均で</span> 約1.2回 多く減った</div>
<div id="a-src" class="t small" style="top:1080px;font-size:40px;line-height:1.3">Hallegraeff ほか(2012)<br>J Physiother 58(1):17-22</div>''',
"#a-diff{text-shadow:0 0 30px rgba(242,193,78,.35)}",
up("#a-l1",0.2)+up("#a-l1b",0.6)+pop("#a-diff",5.0)+up("#a-l2",5.8)+up("#a-l3",6.3)+up("#a-src",2.8)+
'    tl.to("#a-diff", { scale: 1.06, duration: 0.4, ease: "sine.inOut", yoyo: true, repeat: 3 }, 6.8);\n'))
# 5 note
hs=[70,120,40,150,95,60,130,85]
bars=''.join(f'<rect x="{30+i*85}" y="{170-h}" width="50" height="{h}" rx="8" fill="{G if i%2 else DIM}"/>' for i,h in enumerate(hs))
S.append(("note",f'''<div id="n-l1" class="t" style="top:320px;font-size:72px"><span class="g">平均</span>の話・</div>
<div id="n-l2" class="t" style="top:420px;font-size:72px">個人差あり</div>
<div id="n-l3" class="t" style="top:600px;font-size:54px">別の研究では</div>
<div id="n-l4" class="t" style="top:680px;font-size:54px">差がなかったものも</div>
<div id="n-l5" class="t y" style="top:770px;font-size:50px">(結果はそろっていない)</div>
<svg id="n-bars" viewBox="0 0 700 180" style="left:190px;top:880px;width:700px;height:180px">{bars}</svg>
<div id="n-img" class="t small" style="top:1070px;font-size:40px">イメージ図</div>
<div id="n-src" class="t small" style="top:1160px;font-size:40px">出典は説明文に記載</div>''',"",
up("#n-l1",0.1)+up("#n-l2",0.6)+fin("#n-bars",0.6)+fin("#n-img",0.8)+up("#n-l3",2.3)+up("#n-l4",3.0)+up("#n-l5",4.3)+fin("#n-src",2.3)))
# 6 move
calf=f'''<svg id="v-f1" viewBox="0 0 700 520" style="left:190px;top:440px;width:700px;height:520px">
<rect x="575" y="20" width="30" height="490" fill="{DIM}"/><line x1="60" y1="505" x2="640" y2="505" stroke="{DIM}" stroke-width="10" stroke-linecap="round"/>
<ellipse id="v-g1" cx="232" cy="440" rx="22" ry="52" transform="rotate(55 232 440)" fill="{G}" opacity="0"/>
<g stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none">
<circle cx="460" cy="120" r="44"/><line x1="430" y1="160" x2="330" y2="330"/><path d="M410 195 L490 200 L570 190"/>
<path d="M330 330 L410 410 L420 495"/><path d="M330 330 L190 490 L215 497"/><line x1="160" y1="497" x2="200" y2="497"/></g></svg>'''
ham=f'''<svg id="v-f2" viewBox="0 0 700 520" style="left:190px;top:440px;width:700px;height:520px">
<line x1="60" y1="505" x2="640" y2="505" stroke="{DIM}" stroke-width="10" stroke-linecap="round"/>
<ellipse id="v-g2" cx="330" cy="482" rx="90" ry="18" fill="{G}" opacity="0"/>
<g stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none">
<path d="M210 470 L560 470 L575 420"/>
<g id="v-up"><line x1="210" y1="470" x2="330" y2="320"/><circle cx="365" cy="270" r="44"/><path d="M310 345 L420 400 L480 450"/></g></g></svg>'''
S.append(("move",f'''<div id="v-l0" class="t small" style="top:300px;font-size:44px">やり方の一例・痛くない範囲で</div>
<div id="v-l1" class="t g" style="top:360px;font-size:62px">ふくらはぎ</div>
<div id="v-l1b" class="t g" style="top:360px;font-size:62px">太もも裏</div>
{calf}{ham}
<div id="v-c1" class="t" style="top:980px;font-size:44px"><span class="chip">かかとをつけたまま 30秒</span></div>
<div id="v-c2" class="t" style="top:980px;font-size:44px"><span class="chip">座って前へ倒す 30秒</span></div>
<div id="v-l2" class="t" style="top:1075px;font-size:44px">左右とも・反動はつけずに</div>
<div id="v-l3" class="t small" style="top:1150px;font-size:40px">研究のやり方と同じとは限りません</div>''',"",
fin("#v-l0",0)+up("#v-l1",0.8)+fin("#v-f1",0.9)+
'    tl.fromTo("#v-g1", { opacity: 0 }, { opacity: 0.6, duration: 0.6 }, 3.6);\n'+up("#v-c1",3.6)+up("#v-l2",4.4)+fin("#v-l3",4.8)+
out("#v-l1",6.6)+out("#v-f1",6.6)+out("#v-c1",6.6)+up("#v-l1b",6.9)+fin("#v-f2",6.9)+up("#v-c2",7.4)+
'    tl.fromTo("#v-up", { rotation: -35, svgOrigin: "210 470" }, { rotation: 0, svgOrigin: "210 470", duration: 1.4, ease: "power2.inOut" }, 7.3);\n'
'    tl.fromTo("#v-g2", { opacity: 0 }, { opacity: 0.6, duration: 0.6 }, 8.4);\n'
'    tl.set("#v-l1b,#v-f2,#v-c2", { opacity: 0 }, 0);\n'))
# 7 safety
legfig=f'''<svg id="f-fig" viewBox="0 0 700 460" style="left:190px;top:520px;width:700px;height:460px">
<ellipse id="f-red" cx="303" cy="360" rx="34" ry="60" transform="rotate(18 303 360)" fill="{RED}" opacity="0"/>
<g stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none">
<circle cx="350" cy="80" r="50"/><line x1="350" y1="130" x2="350" y2="280"/><path d="M270 250 L350 170 L430 250"/>
<path d="M350 280 L320 340 L290 440"/><path d="M350 280 L380 360 L410 440"/></g>
<g transform="translate(560 120)"><rect x="-55" y="-55" width="110" height="110" rx="22" fill="{INK}"/><rect x="-14" y="-38" width="28" height="76" fill="{RED}"/><rect x="-38" y="-14" width="76" height="28" fill="{RED}"/></g></svg>'''
S.append(("safety",f'''<div id="f-l0" class="t" style="top:320px;font-size:60px">こんなときは、</div>
<div id="f-l1" class="t y" style="top:410px;font-size:72px">急いで受診を</div>
{legfig}
<div id="f-l2" class="t" style="top:1010px;font-size:56px"><span class="r">片足だけ</span>、急にはれて、</div>
<div id="f-l3" class="t" style="top:1100px;font-size:64px">赤い・痛い</div>''',"",
fin("#f-fig",0.1)+up("#f-l2",0.3)+'    tl.fromTo("#f-red", { opacity: 0 }, { opacity: 0.75, duration: 0.5, yoyo: true, repeat: 5 }, 0.6);\n'+up("#f-l3",1.6)+up("#f-l0",3.3)+pop("#f-l1",3.8)))
# 8 send
d8=D[7]
sendsvg=f'''<svg id="e-fig" viewBox="0 0 700 300" style="left:190px;top:600px;width:700px;height:300px">
{person(160,200,0.9,'<rect x="38" y="-62" width="30" height="48" rx="6" fill="#F2C14E" stroke="none"/>')}{person(540,200,0.9)}
<path id="e-plane" d="M0 0 L60 22 L0 44 L12 22 Z" fill="{G}" transform="translate(220 110)"/></svg>'''
S.append(("send",f'''<div id="e-l1" class="t" style="top:300px;font-size:56px">夜に足がつる</div>
<div id="e-l2" class="t" style="top:380px;font-size:60px">家族や身近な人に</div>
<div id="e-l3" class="t y" style="top:475px;font-size:64px">送ってあげてください</div>
{sendsvg}
<div id="e-end">{futon("e-fu", True)}</div>
<div id="e-l4" class="t" style="top:920px;font-size:48px">ほかのセルフケアは</div>
<div id="e-l5" class="t" style="top:990px;font-size:48px"><span class="g">プロフィール</span>から</div>
<div id="e-l6" class="t g" style="top:1090px;font-size:48px">理学療法士ruru</div>
<div id="e-l7" class="t small" style="top:1170px;font-size:40px">VOICEVOX:青山龍星</div>''',"#e-fu{top:560px !important;height:350px !important;width:510px !important;left:285px !important}",
up("#e-l1",0.1)+up("#e-l2",0.5)+pop("#e-l3",1.2)+fin("#e-fig",0.3)+
'    tl.fromTo("#e-plane", { x: 0, y: 0, opacity: 0 }, { x: 220, y: -20, opacity: 1, duration: 1.4, ease: "power1.inOut" }, 1.8);\n'+
up("#e-l4",3.6)+up("#e-l5",4.0)+up("#e-l6",4.8)+up("#e-l7",5.0)+out("#e-fig",d8-1.6)+
f'    tl.fromTo("#e-end", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, {round(d8-1.4,2)});\n'))
hosts=''; voices=''; t=0
for i,(sid,body,css,js) in enumerate(S):
    d=D[i]
    open(f'compositions/{sid}.html','w').write(scene(sid,body,css,js))
    hosts+=f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{round(t,2)}" data-duration="{d}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920"></div>\n'
    voices+=f'      <audio id="voice{i+1}" src="assets/audio/v{i+1}.wav" data-start="{round(t+0.15,2)}" data-duration="{round(V[i],2)}" data-track-index="3"></audio>\n'
    t+=d
total=round(t,2)
open('index.html','w').write(f'''<!doctype html>
<html lang="ja">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      *{{margin:0;padding:0;box-sizing:border-box}}
      html,body{{width:1080px;height:1920px;overflow:hidden;background:#0E1B2E}}
      #root{{width:100%;height:100%;position:relative;background:radial-gradient(circle at 50% 38%,#1C3354 0%,#0E1B2E 62%)}}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
{hosts}      <audio id="bgm" src="assets/audio/bgm.mp3" data-start="0" data-duration="{total}" data-track-index="2" data-volume="0.28" data-fade-out="2"></audio>
{voices}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
''')
print(total, D)
