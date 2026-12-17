FONT='''@font-face{font-family:"Zen Maru Gothic";src:url("assets/fonts/ZenMaruGothic-Bold.ttf");font-weight:700}
@font-face{font-family:"Zen Maru Gothic";src:url("assets/fonts/ZenMaruGothic-Black.ttf");font-weight:900}'''
BASE='''#root{position:absolute;inset:0;font-family:"Zen Maru Gothic";color:#F7F3E8}
.t{position:absolute;left:192px;width:696px;text-align:center;font-weight:900;line-height:1.35}
.g{color:#8DBBA3}.y{color:#F2C14E}
.chip{display:inline-block;border:4px solid #8DBBA3;color:#8DBBA3;border-radius:999px;padding:6px 34px;font-weight:900}
.small{font-weight:700;opacity:.85}'''
INK="#F7F3E8"; DIM="#3B5B82"
def fig_side(pid, neck=False):  # stick figure at desk, side view
    return f'''<svg id="{pid}" viewBox="0 0 700 620" style="position:absolute;left:190px;width:700px;height:620px">
<g stroke="{DIM}" stroke-width="14" stroke-linecap="round" fill="none">
<line x1="380" y1="330" x2="640" y2="330"/><line x1="610" y1="330" x2="610" y2="600"/>
<line x1="150" y1="200" x2="150" y2="420"/><line x1="150" y1="420" x2="320" y2="420"/><line x1="235" y1="420" x2="235" y2="600"/></g>
<path d="M470 330 L510 230 L610 230 L580 330 Z" fill="{DIM}"/>
<g stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none">
<line x1="210" y1="170" x2="190" y2="400"/>
<path d="M200 230 L300 300 L450 320"/>
<path d="M190 400 L360 400 L360 590"/>
<circle id="{pid}-head" cx="245" cy="110" r="56"/>''' + (f'<path id="{pid}-neckarm" d="M205 225 L120 215 L185 165"/>' if neck else '') + '''</g></svg>'''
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
S.append(("hook",3.8,f'''{fig_side("h-fig", True)}
<div id="h-day" class="t" style="top:300px;font-size:44px"><span class="chip">#1 ・ DAY 1</span></div>
<div id="h-l1" class="t" style="top:390px;font-size:72px">首・肩のストレッチ</div>
<div id="h-l2" class="t" style="top:500px;font-size:80px"><span class="g">30日</span>つづけたら</div>
<div id="h-l3" class="t y" style="top:620px;font-size:96px">どうなる?</div>''',
"#h-fig{top:800px;height:440px} #h-fig{width:500px;left:290px}",
'    tl.fromTo("#h-l3", { scale: 0.85 }, { scale: 1, duration: 0.5, ease: "back.out(3)" }, 0.2);\n'
'    tl.fromTo("#h-fig-neckarm", { rotation: 0, svgOrigin: "205 225" }, { rotation: 6, svgOrigin: "205 225", duration: 0.35, ease: "sine.inOut", yoyo: true, repeat: 4 }, 0.4);\n'))
S.append(("study",3.7,'''<svg id="s-doc" viewBox="0 0 300 380" style="position:absolute;left:390px;top:330px;width:300px;height:380px">
<rect x="10" y="10" width="280" height="360" rx="24" fill="none" stroke="#F7F3E8" stroke-width="12"/>
<g stroke="#3B5B82" stroke-width="14" stroke-linecap="round"><line x1="60" y1="90" x2="240" y2="90"/><line x1="60" y1="150" x2="240" y2="150"/><line x1="60" y1="210" x2="200" y2="210"/></g>
<rect x="60" y="260" width="180" height="60" rx="12" fill="#8DBBA3"/></svg>
<div id="s-l0" class="t" style="top:770px;font-size:62px">首の痛みがある</div>
<div id="s-l1" class="t" style="top:870px;font-size:66px">事務職<span class="y">96人</span>の研究</div>
<div id="s-src" class="t small" style="top:1010px;font-size:40px">Tunwattanapong ほか 2016</div>''',"",
'    tl.fromTo("#s-doc", { opacity: 0, rotation: -8, scale: 0.8 }, { opacity: 1, rotation: 0, scale: 1, duration: 0.5, ease: "back.out(2)" }, 0);\n'+up("#s-l0",0.2)+up("#s-l1",0.9)+up("#s-src",1.6)))
weeks=''.join(f'<div id="m-w{i}" class="wk"><b>WEEK</b>{i}</div>' for i in range(1,5))
S.append(("method",6.4,f'''<div id="m-l2" class="t" style="top:300px;font-size:58px">全員が資料を読み、</div>
<div id="m-l3" class="t" style="top:390px;font-size:58px">片方だけが<span class="g">ストレッチ</span></div>
<div id="m-l1" class="t" style="top:500px;font-size:72px">1日<span class="y">2回</span>・週<span class="y">5日</span></div>
<div id="m-row">{weeks}</div>
<div id="m-day" class="t" style="top:850px;font-size:48px"><span class="chip">DAY <span id="m-num">1</span></span></div>
<div id="m-l4" class="t y" style="top:950px;font-size:72px">4週間</div>''',
'''#m-row{position:absolute;top:640px;left:192px;width:696px;display:flex;justify-content:space-between}
.wk{width:156px;height:156px;border-radius:50%;border:6px solid #3B5B82;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:64px;font-weight:900;color:#F7F3E8}
.wk b{font-size:40px;color:#8DBBA3;font-weight:700}''',
up("#m-l2",0.1)+up("#m-l3",1.2)+up("#m-l1",2.4)+''.join(f'    tl.fromTo("#m-w{i}", {{ opacity: 0.25, scale: 0.85, backgroundColor: "rgba(0,0,0,0)" }}, {{ opacity: 1, scale: 1, backgroundColor: "#2E5F4B", duration: 0.35, ease: "back.out(2)" }}, {2.6+i*0.55});\n' for i in range(1,5))+
'    const c = { v: 1 }; tl.fromTo(c, { v: 1 }, { v: 28, duration: 2.2, ease: "none", onUpdate: () => { document.querySelector("#m-num").textContent = Math.round(c.v); } }, 3.1);\n'+up("#m-day",3.0)+up("#m-l4",4.7)))
S.append(("answer",8.9,'''<div id="a-l1" class="t" style="top:292px;font-size:44px">首の痛み(10点満点)が</div>
<div id="a-l1b" class="t g" style="top:348px;font-size:56px">下がった量</div>
<div id="a-bars">
 <div class="col"><div class="lab">資料だけ</div><div id="a-b1" class="bar dim"></div></div>
 <div class="col"><div class="lab">ストレッチ</div><div id="a-b2" class="bar on"></div></div>
</div>
<div id="a-note" class="t small" style="top:725px;font-size:40px;line-height:1.3">棒の長さはイメージで、<br>実際の数字ではありません</div>
<div id="a-diff" class="t y" style="top:860px;font-size:120px">約1.4点</div>
<div id="a-l2" class="t" style="top:1040px;font-size:50px;line-height:1.3">ストレッチのほうが<br><span class="g">平均で多く下がった</span></div>''',
'''#a-bars{position:absolute;top:440px;left:250px;width:580px;height:290px;display:flex;justify-content:space-around;align-items:flex-start}
.col{width:200px;display:flex;flex-direction:column;align-items:center}
.lab{font-size:40px;font-weight:700;margin-bottom:12px}
.bar{width:130px;border-radius:0 0 20px 20px;transform-origin:top center}
.dim{height:120px;background:#3B5B82}.on{height:200px;background:#8DBBA3}
#a-diff{text-shadow:0 0 30px rgba(242,193,78,.35)}''',
up("#a-l1",0.2)+up("#a-l1b",0.5)+
'    tl.fromTo("#a-b1", { scaleY: 0 }, { scaleY: 1, duration: 0.8, ease: "power2.out" }, 1.0);\n'
'    tl.fromTo("#a-b2", { scaleY: 0 }, { scaleY: 1, duration: 1.1, ease: "power2.out" }, 1.3);\n'+up("#a-note",1.3)+
'    tl.fromTo("#a-diff", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(3)" }, 3.8);\n'+up("#a-l2",4.4)+'    tl.to("#a-diff", { scale: 1.08, duration: 0.4, ease: "sine.inOut", yoyo: true, repeat: 3 }, 6.0);\n'))
S.append(("note",6.7,'''<div id="n-l1" class="t" style="top:430px;font-size:74px"><span class="g">平均</span>の話で、</div>
<div id="n-l2" class="t" style="top:540px;font-size:64px">個人差はあります。</div>
<div id="n-l3" class="t" style="top:760px;font-size:60px">研究では4週間で、</div>
<div id="n-l4" class="t" style="top:860px;font-size:46px">グループの<span class="g">平均</span>に差が出ました</div>''',"",
up("#n-l1",0.1)+up("#n-l2",0.9)+up("#n-l3",2.6)+up("#n-l4",3.4)))
S.append(("move",10.1,f'''<div id="v-l0" class="t small" style="top:300px;font-size:44px">やり方の一例・痛くない範囲で</div>
<div id="v-l1" class="t" style="top:360px;font-size:58px">首を横に、ゆっくり倒す</div>
{fig_front("v-fig")}
<div id="v-hold" class="t" style="top:1000px;font-size:46px"><span class="chip">目安20秒ほど・左右とも</span></div>
<div id="v-l2" class="t" style="top:1100px;font-size:52px"><span class="g">肩は下げたまま</span></div>
<div id="v-l3" class="t" style="top:1175px;font-size:52px">息は止めずに</div>''',
"#v-fig{top:430px !important;left:260px !important;width:560px !important;height:560px !important}",
up("#v-l0",0)+up("#v-l1",1.4)+
'    tl.fromTo("#v-fig-head", { rotation: 0, svgOrigin: "350 230" }, { rotation: -24, svgOrigin: "350 230", duration: 1.2, ease: "power2.inOut" }, 1.8);\n'
'    tl.fromTo("#v-fig-glow", { opacity: 0 }, { opacity: 0.5, duration: 0.6 }, 2.6);\n'
'    tl.to("#v-fig-head", { rotation: 0, svgOrigin: "350 230", duration: 0.8, ease: "power2.inOut" }, 6.3);\n'
'    tl.to("#v-fig-glow", { opacity: 0, duration: 0.5 }, 6.3);\n'
'    tl.to("#v-fig-head", { rotation: 24, svgOrigin: "350 230", duration: 1.2, ease: "power2.inOut" }, 7.3);\n'
'    tl.to("#v-fig-head", { rotation: 0, svgOrigin: "350 230", duration: 0.7, ease: "power2.inOut" }, 9.2);\n'+up("#v-hold",3.4)+up("#v-l2",4.7)+up("#v-l3",5.4)))
S.append(("safety",5.7,'''<div id="f-l0" class="t g" style="top:420px;font-size:56px">こんなときは、まず受診を</div>
<div id="f-l1" class="t" style="top:580px;font-size:64px">・強い痛み</div>
<div id="f-l2" class="t" style="top:680px;font-size:64px">・腕や手のしびれ</div>
<div id="f-l3" class="t" style="top:780px;font-size:64px">・頭痛やめまい</div>''',"",
up("#f-l1",0.2)+up("#f-l2",1.0)+up("#f-l3",2.2)+up("#f-l0",3.4)))
S.append(("send",6.3,'''<div id="e-l1" class="t" style="top:400px;font-size:58px">首がつらい同僚や家族に</div>
<div id="e-l2" class="t y" style="top:510px;font-size:64px">送ってあげてください</div>
<div id="e-l3" class="t" style="top:720px;font-size:52px">ほかのセルフケアは</div>
<div id="e-l4" class="t" style="top:800px;font-size:52px"><span class="g">プロフィール</span>から</div>
<div id="e-l5" class="t g" style="top:1000px;font-size:48px">理学療法士ruru</div>
<div id="e-l6" class="t small" style="top:1080px;font-size:40px">VOICEVOX:青山龍星</div>''',"",
up("#e-l1",0.2)+'    tl.fromTo("#e-l2", { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(3)" }, 1.0);\n'+up("#e-l3",2.7)+up("#e-l4",3.0)+up("#e-l5",3.9)+up("#e-l6",4.1)))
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
