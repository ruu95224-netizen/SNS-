FONT='''@font-face{font-family:"Zen Maru Gothic";src:url("assets/fonts/ZenMaruGothic-Bold.ttf");font-weight:700}
@font-face{font-family:"Zen Maru Gothic";src:url("assets/fonts/ZenMaruGothic-Black.ttf");font-weight:900}'''
BASE='''#root{position:absolute;inset:0;font-family:"Zen Maru Gothic";color:#F7F3E8}
.t{position:absolute;left:120px;width:768px;text-align:center;font-weight:900;line-height:1.35}
.g{color:#8DBBA3}.y{color:#F2C14E}
.chip{display:inline-block;border:4px solid #8DBBA3;color:#8DBBA3;border-radius:999px;padding:6px 34px;font-weight:900}
.small{font-weight:700;opacity:.85}'''
INK="#F7F3E8"; DIM="#3B5B82"
def fig_side(pid):  # stick figure at desk, side view
    return f'''<svg id="{pid}" viewBox="0 0 700 620" style="position:absolute;left:190px;width:700px;height:620px">
<g stroke="{DIM}" stroke-width="14" stroke-linecap="round" fill="none">
<line x1="380" y1="330" x2="640" y2="330"/><line x1="610" y1="330" x2="610" y2="600"/>
<line x1="150" y1="200" x2="150" y2="420"/><line x1="150" y1="420" x2="320" y2="420"/><line x1="235" y1="420" x2="235" y2="600"/></g>
<path d="M470 330 L510 230 L610 230 L580 330 Z" fill="{DIM}"/>
<g stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none">
<line x1="210" y1="170" x2="190" y2="400"/>
<path d="M200 230 L300 300 L450 320"/>
<path d="M190 400 L360 400 L360 590"/>
<circle id="{pid}-head" cx="245" cy="110" r="56"/></g></svg>'''
def fig_front(pid):  # stick figure seated, front view; head group pivots at neck (350,230)
    return f'''<svg id="{pid}" viewBox="0 0 700 700" style="position:absolute;left:190px;width:700px;height:700px">
<g stroke="{DIM}" stroke-width="14" stroke-linecap="round" fill="none"><line x1="200" y1="520" x2="500" y2="520"/><line x1="230" y1="520" x2="230" y2="690"/><line x1="470" y1="520" x2="470" y2="690"/></g>
<ellipse id="{pid}-glow" cx="400" cy="240" rx="70" ry="45" fill="#8DBBA3" opacity="0"/>
<g stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none">
<line x1="350" y1="230" x2="350" y2="500"/>
<path d="M350 280 L260 400 L300 500"/><path d="M350 280 L440 400 L400 500"/>
<path d="M350 500 L270 510 L270 680"/><path d="M350 500 L430 510 L430 680"/>
<g id="{pid}-head"><line x1="350" y1="230" x2="350" y2="200"/><circle cx="350" cy="140" r="60"/></g></g></svg>'''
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
def out(sel,t): return f'    tl.to("{sel}", {{ opacity: 0, duration: 0.25 }}, {t});\n'
S=[]
# 1 hook 0-3
S.append(("hook",4.5,f'''{fig_side("h-fig")}
<div id="h-day" class="t" style="top:300px;font-size:44px"><span class="chip">DAY 1</span></div>
<div id="h-l1" class="t" style="top:390px;font-size:70px">首・肩のストレッチを</div>
<div id="h-l2" class="t" style="top:500px;font-size:80px"><span class="g">30日</span>つづけたら</div>
<div id="h-l3" class="t y" style="top:620px;font-size:96px">どうなる?</div>''',
"#h-fig{top:800px;height:440px} #h-fig{width:500px;left:290px}",
'    tl.fromTo("#h-l3", { scale: 0.85 }, { scale: 1, duration: 0.5, ease: "back.out(3)" }, 0.2);\n'
'    tl.fromTo("#h-fig-head", { x: 0 }, { x: -6, duration: 0.3, ease: "sine.inOut", yoyo: true, repeat: 5 }, 0.6);\n'))
# 2 study 3-6
S.append(("study",5.4,'''<svg id="s-doc" viewBox="0 0 300 380" style="position:absolute;left:390px;top:330px;width:300px;height:380px">
<rect x="10" y="10" width="280" height="360" rx="24" fill="none" stroke="#F7F3E8" stroke-width="12"/>
<g stroke="#3B5B82" stroke-width="14" stroke-linecap="round"><line x1="60" y1="90" x2="240" y2="90"/><line x1="60" y1="150" x2="240" y2="150"/><line x1="60" y1="210" x2="200" y2="210"/></g>
<rect x="60" y="260" width="180" height="60" rx="12" fill="#8DBBA3"/></svg>
<div id="s-l0" class="t" style="top:760px;font-size:58px">首の痛みがある</div>
<div id="s-l1" class="t" style="top:850px;font-size:58px">事務の仕事の人<span class="y">96人</span>で</div>
<div id="s-l2" class="t" style="top:940px;font-size:58px">確かめた研究があります</div>
<div id="s-src" class="t small" style="top:1060px;font-size:36px">Tunwattanapong ほか 2016</div>''',"",
'    tl.fromTo("#s-doc", { opacity: 0, rotation: -8, scale: 0.8 }, { opacity: 1, rotation: 0, scale: 1, duration: 0.5, ease: "back.out(2)" }, 0);\n'+up("#s-l0",0.2)+up("#s-l1",0.9)+up("#s-l2",2.2)+up("#s-src",2.6)))
# 3 method 6-11.5
weeks=''.join(f'<div id="m-w{i}" class="wk"><b>WEEK</b>{i}</div>' for i in range(1,5))
S.append(("method",7.0,f'''<div id="m-day" class="t" style="top:300px;font-size:44px"><span class="chip">DAY <span id="m-num">1</span></span></div>
<div id="m-l1" class="t" style="top:400px;font-size:80px">1日<span class="y">2回</span>・週<span class="y">5日</span></div>
<div id="m-row">{weeks}</div>
<div id="m-l2" class="t" style="top:820px;font-size:56px">どちらも資料を読み、</div>
<div id="m-l3" class="t" style="top:905px;font-size:56px">片方だけが<span class="g">ストレッチ</span>を</div>
<div id="m-l4" class="t y" style="top:990px;font-size:56px">4週間つづけた</div>''',
'''#m-row{position:absolute;top:560px;left:120px;width:768px;display:flex;justify-content:space-between}
.wk{width:170px;height:170px;border-radius:50%;border:6px solid #3B5B82;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:64px;font-weight:900;color:#F7F3E8}
.wk b{font-size:30px;color:#8DBBA3;font-weight:700}''',
up("#m-l2",0.1)+up("#m-l3",1.0)+up("#m-l1",2.0)+''.join(f'    tl.fromTo("#m-w{i}", {{ opacity: 0.25, scale: 0.85, backgroundColor: "rgba(0,0,0,0)" }}, {{ opacity: 1, scale: 1, backgroundColor: "#2E5F4B", duration: 0.35, ease: "back.out(2)" }}, {3.2+i*0.6});\n' for i in range(1,5))+
'    const c = { v: 1 }; tl.fromTo(c, { v: 1 }, { v: 28, duration: 2.4, ease: "none", onUpdate: () => { document.querySelector("#m-num").textContent = Math.round(c.v); } }, 3.6);\n'+
up("#m-l4",4.8)))
# 4 answer 11.5-17.5
S.append(("answer",7.5,'''<div id="a-l0" class="t g" style="top:300px;font-size:60px">4週間後、</div>
<div id="a-l1" class="t" style="top:390px;font-size:62px">首の痛みの点数(0〜10)は</div>
<div id="a-bars">
 <div class="col"><div class="lab">資料だけ</div><div id="a-b1" class="bar dim"></div></div>
 <div class="col"><div class="lab">ストレッチ</div><div id="a-b2" class="bar on"></div></div>
</div>
<div id="a-diff" class="t y" style="top:850px;font-size:120px">約1.4</div>
<div id="a-l2" class="t" style="top:1050px;font-size:48px">ストレッチのほうが<span class="g">多く下がった</span></div>
<div id="a-note" class="t small" style="top:1150px;font-size:32px">下がり方のイメージ図(平均)</div>''',
'''#a-bars{position:absolute;top:520px;left:250px;width:580px;height:330px;display:flex;justify-content:space-around;align-items:flex-start}
.col{width:200px;display:flex;flex-direction:column;align-items:center}
.lab{font-size:40px;font-weight:700;margin-bottom:12px}
.bar{width:130px;border-radius:0 0 20px 20px;transform-origin:top center}
.dim{height:120px;background:#3B5B82}.on{height:250px;background:#8DBBA3}
#a-diff{text-shadow:0 0 30px rgba(242,193,78,.35)}''',
up("#a-l0",0)+up("#a-l1",0.3)+
'    tl.fromTo("#a-b1", { scaleY: 0 }, { scaleY: 1, duration: 0.8, ease: "power2.out" }, 2.6);\n'
'    tl.fromTo("#a-b2", { scaleY: 0 }, { scaleY: 1, duration: 1.1, ease: "power2.out" }, 3.0);\n'
'    tl.fromTo("#a-diff", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(3)" }, 4.7);\n'+up("#a-l2",5.3)+up("#a-note",5.7)))
# 5 note 17.5-22
S.append(("note",6.3,'''<div id="n-l1" class="t" style="top:470px;font-size:74px">これは<span class="g">平均</span>の話。</div>
<div id="n-l2" class="t" style="top:590px;font-size:52px">感じ方には個人差があります。</div>
<div id="n-l3" class="t y" style="top:790px;font-size:74px">それでも、4週間で</div>
<div id="n-l4" class="t y" style="top:900px;font-size:74px">差が出ました。</div>''',"",
up("#n-l1",0.1)+up("#n-l2",1.2)+up("#n-l3",3.4)+up("#n-l4",4.2)))
# 6 move 22-30
S.append(("move",8.0,f'''<div id="v-l0" class="t small" style="top:300px;font-size:44px">やり方の一例</div>
<div id="v-l1" class="t" style="top:360px;font-size:62px">首を横に、ゆっくり倒す</div>
{fig_front("v-fig")}
<div id="v-l2" class="t" style="top:1165px;font-size:56px"><span class="g">痛くない範囲</span>で、反対側も</div>''',
"#v-fig{top:440px}",
up("#v-l0",0)+up("#v-l1",0.2)+
'    tl.fromTo("#v-fig-head", { rotation: 0, svgOrigin: "350 230" }, { rotation: -24, svgOrigin: "350 230", duration: 1.4, ease: "power2.inOut" }, 0.9);\n'
'    tl.fromTo("#v-fig-glow", { opacity: 0 }, { opacity: 0.5, duration: 0.6 }, 1.8);\n'
'    tl.to("#v-fig-head", { rotation: 0, svgOrigin: "350 230", duration: 1.0, ease: "power2.inOut" }, 3.6);\n'
'    tl.to("#v-fig-glow", { opacity: 0, duration: 0.5 }, 3.6);\n'
'    tl.to("#v-fig-head", { rotation: 24, svgOrigin: "350 230", duration: 1.4, ease: "power2.inOut" }, 4.8);\n'
'    tl.to("#v-fig-head", { rotation: 0, svgOrigin: "350 230", duration: 1.0, ease: "power2.inOut" }, 6.8);\n'+up("#v-l2",2.4)))
# 7 safety 30-34
S.append(("safety",5.9,'''<div id="f-l0" class="t g" style="top:420px;font-size:64px">こんなときは、まず受診を</div>
<div id="f-l1" class="t" style="top:580px;font-size:64px">・強い痛み</div>
<div id="f-l2" class="t" style="top:680px;font-size:64px">・腕や手のしびれ</div>
<div id="f-l3" class="t" style="top:780px;font-size:64px">・頭痛やめまい</div>''',"",
up("#f-l1",0.2)+up("#f-l2",1.0)+up("#f-l3",2.2)+up("#f-l0",3.4)))
# 8 send 34-38.5
S.append(("send",6.8,'''<div id="e-l1" class="t" style="top:420px;font-size:70px">首がつらい人に</div>
<div id="e-l2" class="t y" style="top:530px;font-size:72px">送ってあげてください</div>
<div id="e-l3" class="t small" style="top:760px;font-size:46px">次回:座りっぱなしを</div>
<div id="e-l4" class="t small" style="top:830px;font-size:46px">区切ったら、どうなる?</div>
<div id="e-l5" class="t g" style="top:1040px;font-size:48px">理学療法士ruru</div>
<div id="e-l6" class="t small" style="top:1130px;font-size:30px">VOICEVOX:青山龍星</div>''',"",
up("#e-l1",0)+'    tl.fromTo("#e-l2", { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(3)" }, 0.4);\n'+up("#e-l3",3.0)+up("#e-l4",3.3)+up("#e-l5",4.3)+up("#e-l6",4.5)))
hosts=''; voices=''; vi=0; t=0
for sid,d,body,css,js in S:
    open(f'compositions/{sid}.html','w').write(scene(sid,body,css,js))
    hosts+=f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{t}" data-duration="{d}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920"></div>\n'
    vi+=1; voices+=f'      <audio id="voice{vi}" src="assets/audio/v{vi}.wav" data-start="{round(t+0.2,2)}" data-duration="{round(d-0.25,2)}" data-track-index="3"></audio>\n'
    t+=d
total=t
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
print(total)
