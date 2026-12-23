import subprocess
FONT='''@font-face{font-family:"Zen Maru Gothic";src:url("assets/fonts/ZenMaruGothic-Bold.ttf");font-weight:700}
@font-face{font-family:"Zen Maru Gothic";src:url("assets/fonts/ZenMaruGothic-Black.ttf");font-weight:900}'''
BASE='''#root{position:absolute;inset:0;font-family:"Zen Maru Gothic";color:#F7F3E8}
.t{position:absolute;left:192px;width:696px;text-align:center;font-weight:900;line-height:1.35}
.g{color:#8DBBA3}.y{color:#F2C14E}
.chip{display:inline-block;border:4px solid #8DBBA3;color:#8DBBA3;border-radius:999px;padding:6px 34px;font-weight:900}
.small{font-weight:700;opacity:.85}
svg{position:absolute}'''
INK="#F7F3E8"; DIM="#3B5B82"; G="#8DBBA3"; Y="#F2C14E"; RED="#E8816F"
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
ORDER=[1,2,3,4,5,6,9,7,8]
V=[dur(f'voice/v{i}.wav') for i in ORDER]
O=0.1  # voice offset in each scene
D=[round(v+0.2,2) for v in V]; D[6]=round(D[6]+0.3,2); D[8]=round(D[8]+0.7,2)
def MOON(c=Y,op=1): return f'<path d="M0 -50 A50 50 0 1 0 45 22 A40 40 0 1 1 0 -50 Z" fill="{c}" opacity="{op}"/>'
def person(x, y, s=1, extra='', gid=''):
    return f'''<g {f'id="{gid}"' if gid else ''} transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" fill="none">
<circle cx="0" cy="-120" r="30"/><line x1="0" y1="-90" x2="0" y2="0"/><path d="M-40 -30 L0 -70 L40 -30"/><path d="M-30 80 L0 0 L30 80"/>{extra}</g>'''
def scene(sid, body, css, js, d, last=False):
    ex='' if last else f'    tl.to("#{sid}-wrap", {{ opacity: 0, y: -20, duration: 0.25, ease: "power1.in" }}, {round(d-0.25,2)});\n'
    return f'''<template>
  <style>
{FONT}
{BASE}
#{sid}-wrap{{position:absolute;inset:0}}
{css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920"><div id="{sid}-wrap">
{body}
  </div></div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}{ex}
    window.__timelines["{sid}"] = tl;
  </script>
</template>
'''
def T(t): return round(t+O,2)
def up(sel,t,d=0.3): return f'    tl.fromTo("{sel}", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: {d}, ease: "power2.out" }}, {T(t) if t>0 else 0});\n'
def pop(sel,t): return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(3)" }}, {T(t)});\n'
def fin(sel,t,d=0.35): return f'    tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: {d} }}, {T(t) if t>0 else 0});\n'
def out(sel,t): return f'    tl.to("{sel}", {{ opacity: 0, duration: 0.25 }}, {T(t)});\n'
def wipe(sel,t,d=0.5): return f'    tl.fromTo("{sel}", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: {d}, ease: "power3.out" }}, {T(t) if t>0 else 0});\n'
S=[]
# 1 hook: sitting up on futon, holding calf, yellow "pikit"
hook_svg=f'''<svg id="h-fig" viewBox="0 0 700 480" style="left:190px;top:720px;width:700px;height:480px">
<rect x="40" y="330" width="620" height="56" rx="28" fill="{DIM}"/><ellipse cx="110" cy="322" rx="70" ry="22" fill="#2C4868"/>
<g transform="translate(600 80)">{MOON()}</g>
<g id="h-body" stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none">
<circle cx="232" cy="118" r="45"/><line x1="228" y1="163" x2="210" y2="318"/>
<path d="M224 205 L300 250 L405 292"/><path d="M220 210 L160 268 L150 318"/>
<path d="M210 318 L355 262 L465 306 L528 330"/></g>
<path id="h-zap" d="M420 330 l-20 34 h26 l-20 34" stroke="{Y}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<path id="h-zap2" d="M452 344 l16 -12 M386 344 l-16 -12" stroke="{Y}" stroke-width="8" stroke-linecap="round"/></svg>'''
S.append(("hook",f'''<div id="h-day" class="t" style="top:300px;font-size:42px"><span class="chip">30日つづけたら、どうなる? #2</span></div>
<div id="h-l1" class="t g" style="top:395px;font-size:84px">足がつって</div>
<div id="h-l2" class="t" style="top:512px;font-size:66px">目がさめる夜、</div>
<div id="h-l3" class="t y" style="top:602px;font-size:66px">ありませんか?</div>
{hook_svg}''',"",
'    tl.fromTo("#h-l3", { scale: 0.9 }, { scale: 1, duration: 0.5, ease: "back.out(3)" }, 0);\n'
'    tl.fromTo("#h-zap,#h-zap2", { opacity: 0.6 }, { opacity: 1, duration: 0.2, yoyo: true, repeat: 11, ease: "none" }, 0);\n'
'    tl.fromTo("#h-body", { rotation: 0, svgOrigin: "210 318" }, { rotation: -7, svgOrigin: "210 318", duration: 0.3, yoyo: true, repeat: 7, ease: "sine.inOut" }, 0.1);\n'))
# 2 study
people=''.join('<g class="pp">'+person(70+i*93,140,0.62)+'</g>' for i in range(7))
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
up("#s-l1",0)+''.join(f'    tl.fromTo("#s-ppl > g.pp:nth-of-type({i+1})", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.25 }}, {round(0.15+i*0.12,2)});\n' for i in range(7))+
up("#s-l2",4.2)+up("#s-l3",5.0)+fin("#s-wl",4.3)+
''.join(f'    tl.fromTo("#s-w{i}", {{ opacity: 0.25, scale: 0.85, backgroundColor: "rgba(0,0,0,0)" }}, {{ opacity: 1, scale: 1, backgroundColor: "#2E5F4B", duration: 0.3, ease: "back.out(2)" }}, {T(4.2+i*0.45)});\n' for i in range(1,7))+
up("#s-day",4.4)+f'    const c = {{ v: 1 }}; tl.fromTo(c, {{ v: 1 }}, {{ v: 42, duration: 2.7, ease: "none", onUpdate: () => {{ document.querySelector("#s-num").textContent = Math.round(c.v); }} }}, {T(4.65)});\n'))
# 3 method
stretcher=f'''<g stroke="{INK}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" fill="none">
<circle cx="150" cy="70" r="30"/><line x1="145" y1="100" x2="120" y2="200"/><path d="M140 130 L200 150 L240 140"/>
<path d="M120 200 L160 260 L165 320"/><path d="M120 200 L60 320"/></g><ellipse cx="80" cy="285" rx="16" ry="34" transform="rotate(25 80 285)" fill="{G}" opacity=".55"/>'''
S.append(("method",f'''<div id="m-l1" class="t" style="top:300px;font-size:60px">毎晩・<span class="y">寝る直前</span>に</div>
<div id="m-lab1" class="col g" style="left:192px;top:400px;font-size:42px">ストレッチの組</div>
<div id="m-lab2" class="col" style="left:552px;top:400px;font-size:42px;opacity:.85">ふだんどおりの組</div>
<svg id="m-f1" viewBox="0 0 300 340" style="left:210px;top:490px;width:300px;height:340px">{stretcher}</svg>
<svg id="m-f2" viewBox="0 0 300 340" style="left:570px;top:490px;width:300px;height:340px">{person(150,220,1)}</svg>
<div id="m-t1" class="col" style="left:192px;top:860px;font-size:42px">ふくらはぎ<br><span class="g">+太もも裏</span></div>
<div id="m-t2" class="col" style="left:552px;top:860px;font-size:42px">決まった<br>ストレッチなし</div>
<svg id="m-moons" viewBox="0 0 700 100" style="left:190px;top:1100px;width:700px;height:100px">{''.join(f'<g id="m-mo{i}" transform="translate({70+i*112} 50) scale(.6)">{MOON(INK,0.4)}</g>' for i in range(6))}</svg>''',
".col{position:absolute;width:336px;text-align:center;font-weight:900;line-height:1.35}",
up("#m-l1",0)+up("#m-lab1",0.3)+fin("#m-f1",0.4)+up("#m-t1",2.6)+
'    tl.fromTo("#m-f1 ellipse", { opacity: 0 }, { opacity: 0.6, duration: 0.4, yoyo: true, repeat: 3 }, '+str(T(3.6))+');\n'+
up("#m-lab2",5.1)+fin("#m-f2",5.2)+up("#m-t2",6.2)+
''.join(f'    tl.fromTo("#m-mo{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {round(0.6+i*0.5,2)});\n' for i in range(6))))
# 4 answer: number at voice 1.94s
S.append(("answer",'''<div id="a-l1" class="t" style="top:320px;font-size:56px">足がつる回数の減り方の差</div>
<div id="a-l1b" class="t small" style="top:405px;font-size:44px">(ひとばんあたり・<span class="g">平均</span>)</div>
<div id="a-big" class="t y" style="top:500px;font-size:100px;line-height:1.2">約<span id="a-num" style="font-size:170px">0.0</span>回</div>
<div id="a-l2" class="t" style="top:780px;font-size:56px">ストレッチの組のほうが</div>
<div id="a-l3" class="t g" style="top:870px;font-size:64px">多く減った</div>
<div id="a-src" class="t small" style="top:1080px;font-size:40px;line-height:1.3">Hallegraeff ほか(2012)<br>J Physiother 58(1):17-22</div>''',
"#a-big{text-shadow:0 0 30px rgba(242,193,78,.35)}",
up("#a-l1",0)+up("#a-l1b",0.8)+pop("#a-big",1.8)+
f'    const n = {{ v: 0 }}; tl.fromTo(n, {{ v: 0 }}, {{ v: 1.2, duration: 0.9, ease: "power2.out", onUpdate: () => {{ document.querySelector("#a-num").textContent = n.v.toFixed(1); }} }}, {T(1.9)});\n'+
up("#a-l2",3.9)+up("#a-l3",5.9)+fin("#a-src",4.5)+
f'    tl.to("#a-big", {{ scale: 1.06, duration: 0.35, ease: "sine.inOut", yoyo: true, repeat: 1 }}, {T(5.8)});\n'))
# 5 note
S.append(("note",'''<div id="n-l1" class="t" style="top:330px;font-size:64px"><span class="g">平均</span>の話・個人差あり</div>
<div id="n-l3" class="t" style="top:520px;font-size:52px">研究によって結果はちがう</div>
<div id="n-c1" class="box" style="left:192px;top:640px"><div class="small" style="font-size:42px">この研究</div><div class="g" style="font-size:60px">差あり</div></div>
<div id="n-c2" class="box" style="left:552px;top:640px;border-color:#3B5B82"><div class="small" style="font-size:42px">別の研究</div><div style="font-size:60px;opacity:.85">差なし</div></div>
<div id="n-l5" class="t" style="top:930px;font-size:56px">結果は、そろっていない</div>
<div id="n-src" class="t small" style="top:1160px;font-size:40px">出典は説明文に記載</div>''',
".box{position:absolute;width:336px;height:220px;border:5px solid #8DBBA3;border-radius:28px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:900;line-height:1.3;gap:6px}",
up("#n-l1",0)+up("#n-l3",1.6)+wipe("#n-c1",1.8)+wipe("#n-c2",3.0)+up("#n-l5",4.6)+fin("#n-src",2.8)))
# 6 move
calf=f'''<svg id="v-f1" viewBox="0 0 700 520" style="left:190px;top:440px;width:700px;height:520px">
<rect x="575" y="20" width="30" height="490" fill="{DIM}"/><line x1="60" y1="505" x2="640" y2="505" stroke="{DIM}" stroke-width="10" stroke-linecap="round"/>
<g id="v-leg"><ellipse id="v-g1" cx="232" cy="440" rx="22" ry="52" transform="rotate(55 232 440)" fill="{G}" opacity="0"/>
<path d="M330 330 L190 490 L215 497" stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>
<g id="v-up1" stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none">
<circle cx="460" cy="120" r="44"/><line x1="430" y1="160" x2="330" y2="330"/><path d="M410 195 L490 200 L570 190"/>
<path d="M330 330 L410 410 L420 495"/></g></svg>'''
ham=f'''<svg id="v-f2" viewBox="0 0 700 520" style="left:190px;top:440px;width:700px;height:520px;opacity:0">
<line x1="60" y1="505" x2="640" y2="505" stroke="{DIM}" stroke-width="10" stroke-linecap="round"/>
<ellipse id="v-g2" cx="360" cy="482" rx="110" ry="18" fill="{G}" opacity="0"/>
<g stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none">
<path d="M210 470 L560 470 L575 420"/>
<g id="v-up"><line x1="210" y1="470" x2="366" y2="361"/><circle cx="410" cy="330" r="44"/><path d="M326 389 L540 452"/></g></g></svg>'''
S.append(("move",f'''<div id="v-l0" class="t" style="top:300px;font-size:48px">やり方の一例</div>
<div id="v-l1" class="t g" style="top:370px;font-size:62px">ふくらはぎ</div>
<div id="v-l1b" class="t g" style="top:370px;font-size:62px;opacity:0">太もも裏</div>
{calf}{ham}
<div id="v-c1" class="t" style="top:980px;font-size:44px"><span class="chip">かかとをつけたまま 30秒</span></div>
<div id="v-c2" class="t" style="top:980px;font-size:44px;opacity:0"><span class="chip">座って前へ倒す 30秒</span></div>
<div id="v-l2" class="t" style="top:1075px;font-size:40px;letter-spacing:-1px">左右とも・反動なし・痛くない範囲で</div>
<div id="v-l3" class="t small" style="top:1150px;font-size:40px">研究のやり方と同じとは限りません</div>''',"",

up("#v-l0",0)+'    tl.fromTo("#v-l1,#v-f1", { opacity: 0 }, { opacity: 0.4, duration: 0.35 }, 0.1);\n'+f'    tl.to("#v-l1,#v-f1", {{ opacity: 1, duration: 0.3 }}, {T(1.7)});\n'+
f'    tl.fromTo("#v-leg", {{ rotation: -38, svgOrigin: "330 330" }}, {{ rotation: 0, svgOrigin: "330 330", duration: 0.8, ease: "power2.inOut" }}, {T(3.85)});\n'
f'    tl.fromTo("#v-g1", {{ opacity: 0 }}, {{ opacity: 0.6, duration: 0.5 }}, {T(5.3)});\n'
f'    tl.to("#v-up1", {{ x: 8, duration: 0.6, ease: "sine.inOut", yoyo: true, repeat: 1 }}, {T(5.4)});\n'+
up("#v-c1",5.3)+fin("#v-l2",6.3)+fin("#v-l3",6.6)+
out("#v-l1",7.25)+out("#v-f1",7.25)+out("#v-c1",7.25)+up("#v-l1b",7.5)+fin("#v-f2",7.5)+
f'    tl.fromTo("#v-up", {{ rotation: -45, svgOrigin: "210 470" }}, {{ rotation: 0, svgOrigin: "210 470", duration: 1.3, ease: "power2.inOut" }}, {T(10.2)});\n'
f'    tl.to("#v-up", {{ rotation: -5, svgOrigin: "210 470", duration: 0.5, ease: "sine.inOut", yoyo: true, repeat: 1 }}, {T(11.5)});\n'
f'    tl.fromTo("#v-g2", {{ opacity: 0 }}, {{ opacity: 0.6, duration: 0.5 }}, {T(11.0)});\n'+up("#v-c2",10.3)))
# 6b save card
S.append(("save",f'''<div id="k-l0" class="t" style="top:310px;font-size:44px"><span class="chip">寝る前に見返す用</span></div>
<div id="k-card"></div>
<div id="k-l1" class="t" style="top:470px;font-size:56px">寝る直前に</div>
<div id="k-l2" class="t" style="top:580px;font-size:62px"><span class="g">ふくらはぎ</span> 30秒</div>
<div id="k-l3" class="t" style="top:680px;font-size:62px"><span class="g">太もも裏</span> 30秒</div>
<div id="k-l4" class="t small" style="top:795px;font-size:40px;letter-spacing:-1px">左右とも・反動なし・痛くない範囲で</div>
<svg id="k-bm" viewBox="0 0 80 100" style="left:262px;top:1000px;width:64px;height:80px"><path d="M8 4 H72 V96 L40 72 L8 96 Z" fill="{Y}"/></svg>
<div id="k-l5" class="t" style="top:1000px;font-size:52px;padding-left:80px">あとで見返すなら<span class="y">保存</span></div>''',
"#k-card{position:absolute;left:192px;top:430px;width:696px;height:470px;border:5px solid #3B5B82;border-radius:32px;background:rgba(14,27,46,.45)}",
fin("#k-l0",0)+fin("#k-card",0)+up("#k-l1",0)+up("#k-l2",0.15)+up("#k-l3",0.3)+up("#k-l4",0.45)+up("#k-l5",1.3)+
f'    tl.fromTo("#k-bm", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "bounce.out" }}, {T(1.5)});\n'))
# 7 safety (conditions top, action bottom)
legfig=f'''<svg id="f-fig" viewBox="0 0 700 460" style="left:190px;top:520px;width:700px;height:460px">
<ellipse id="f-red" cx="303" cy="360" rx="34" ry="60" transform="rotate(18 303 360)" fill="{RED}" opacity="0"/>
<g stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none">
<circle cx="350" cy="80" r="50"/><line x1="350" y1="130" x2="350" y2="280"/><path d="M270 250 L350 170 L430 250"/>
<path d="M350 280 L320 340 L290 440"/><path d="M350 280 L380 360 L410 440"/></g>
<g id="f-cross"><g transform="translate(560 120)"><rect x="-55" y="-55" width="110" height="110" rx="22" fill="{INK}"/><rect x="-14" y="-38" width="28" height="76" fill="{RED}"/><rect x="-38" y="-14" width="76" height="28" fill="{RED}"/></g></g></svg>'''
S.append(("safety",f'''<div id="f-l2" class="t" style="top:320px;font-size:56px">片足だけ、急にはれて、</div>
<div id="f-l3" class="t" style="top:410px;font-size:64px">赤い・痛い</div>
{legfig}
<div id="f-l0" class="t" style="top:1010px;font-size:56px">こんなときは、</div>
<div id="f-l1" class="t y" style="top:1095px;font-size:76px">急いで受診を</div>''',"",
up("#f-l2",0)+fin("#f-fig",0)+f'    tl.fromTo("#f-red", {{ opacity: 0 }}, {{ opacity: 0.75, duration: 0.45, yoyo: true, repeat: 4 }}, {T(1.0)});\n'+up("#f-l3",2.0)+
up("#f-l0",3.7)+pop("#f-l1",4.7)+f'    tl.fromTo("#f-cross", {{ scale: 1 }}, {{ scale: 1.12, svgOrigin: "560 120", duration: 0.3, yoyo: true, repeat: 1 }}, {T(4.8)});\n'))
# 8 send (no futon ending; holds)
sendsvg=f'''<svg id="e-fig" viewBox="0 0 700 300" style="left:190px;top:600px;width:700px;height:300px;overflow:visible">
{person(160,200,0.9,'<rect x="38" y="-62" width="30" height="48" rx="6" fill="#F2C14E" stroke="none"/>')}<g id="e-rcv">{person(540,200,0.9)}</g>
<rect id="e-ph" x="486" y="138" width="28" height="44" rx="6" fill="{Y}" opacity="0"/><g id="e-pl"><path d="M0 0 L60 22 L0 44 L12 22 Z" fill="{G}" transform="translate(215 95)"/></g></svg>'''
S.append(("send",f'''<div id="e-l1" class="t" style="top:300px;font-size:56px">夜に足がつる</div>
<div id="e-l2" class="t" style="top:380px;font-size:60px">家族や身近な人に</div>
<div id="e-l3" class="t y" style="top:475px;font-size:64px">送ってあげてください</div>
{sendsvg}
<div id="e-l4" class="t" style="top:900px;font-size:52px">ほかのセルフケアは</div>
<div id="e-l5" class="t" style="top:970px;font-size:52px"><span class="g">プロフィール</span>から</div>
<div id="e-l8" class="t small" style="top:1045px;font-size:40px">(<span class="y">#1</span> 首・肩の回も)</div>
<div id="e-l6" class="t g" style="top:1110px;font-size:48px">理学療法士ruru</div>
<div id="e-l7" class="t small" style="top:1175px;font-size:36px">VOICEVOX:青山龍星</div>''',"",
up("#e-l1",0)+fin("#e-fig",0)+up("#e-l2",1.9)+pop("#e-l3",3.0)+
f'    tl.fromTo("#e-pl", {{ x: 0, y: 0, scale: 1, opacity: 0, transformOrigin: "50% 50%" }}, {{ keyframes: [{{ x: 120, y: -60, scale: 1.6, opacity: 1, duration: 0.7, ease: "power1.out" }}, {{ x: 200, y: 30, scale: 1.2, duration: 0.6, ease: "power1.in" }}] }}, {T(3.2)});\n'
f'    tl.to("#e-pl", {{ opacity: 0, duration: 0.2 }}, {T(4.5)});\n'
f'    tl.fromTo("#e-ph", {{ opacity: 0, scale: 0.5, svgOrigin: "500 160" }}, {{ opacity: 1, scale: 1, svgOrigin: "500 160", duration: 0.35, ease: "back.out(3)" }}, {T(4.5)});\n'
f'    tl.to("#e-rcv", {{ y: -12, duration: 0.18, yoyo: true, repeat: 1, ease: "power1.out" }}, {T(4.5)});\n'+
up("#e-l4",4.5)+up("#e-l5",5.4)+fin("#e-l8",5.45)+up("#e-l6",4.8)+up("#e-l7",4.9)))
hosts=''; voices=''; t=0
for i,(sid,body,css,js) in enumerate(S):
    d=D[i]
    open(f'compositions/{sid}.html','w').write(scene(sid,body,css,js,d,last=(i==len(S)-1)))
    hosts+=f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{round(t,2)}" data-duration="{d}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920"></div>\n'
    voices+=f'      <audio id="voice{i+1}" src="assets/audio/v{ORDER[i]}.wav" data-start="{round(t+O,2)}" data-duration="{round(V[i],2)}" data-track-index="3"></audio>\n'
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
{hosts}      <audio id="bgm" src="assets/audio/bgm.mp3" data-start="0" data-duration="{total}" data-track-index="2" data-volume="0.20" data-fade-out="1.0"></audio>
{voices}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
''')
print(total, D)
