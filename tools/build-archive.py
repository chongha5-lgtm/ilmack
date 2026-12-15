# 총동문회 자료실 페이지 생성 (연습판2: beta2 / beta2b / beta2c 의 archive/)
# 만만장학금 현황 페이지(beta/manman)를 그대로 가져와 그 위에 '졸업생 수'와 '역대 회장' 장을 얹는다.
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / "src/manman/index.html").read_text(encoding="utf-8")

# '표로 보기 (현황 25회)' 접기 단추를 맨 밑에서 '한눈에 보기' 바로 아래로 올린다
import re as _re
_m = _re.search(r'<details><summary>표로 보기 \(현황 25회\)</summary>.*?</details>\n?', src, _re.S)
assert _m, "현황 표 접기 블록을 찾지 못함"
src = src.replace(_m.group(0), "", 1)
_i = src.index("</section>") + len("</section>")
src = src[:_i] + "\n\n" + _m.group(0).rstrip("\n").replace("<details>","<details id=\"tblbox\">",1) + src[_i:]
_how = _re.search(r'<section>\s*<div class="how">.*?</section>', src, _re.S)
assert _how, "함께하기 칸을 찾지 못함"
HOW = _how.group(0)

# 기수별 졸업생 수 (총동문회 사무국 게시판, 1회~69회, 합계 25,668명 = 게시판 총 졸업자수와 일치)
G = [58,47,39,16,32,66,59,132,136,173,180,216,211,229,224,251,314,356,386,363,333,439,427,501,547,
     542,554,560,566,512,527,510,531,510,498,475,453,425,426,399,431,429,448,426,389,364,372,394,374,351,
     398,412,384,457,466,475,539,534,529,471,481,434,452,413,464,409,352,416,381]
assert len(G) == 69 and sum(G) == 25668

# 역대 총동문회장 (게시판 사진에서 옮겨 적음 — 확인 중인 이름은 None)
# (대수 표기, 이름, 고인 여부)
P = [("초대","고점상",1),("2·3·5대",None,1),("4대","홍춘기",1),("6대","윤한수",1),("7대","김하종",0),
     ("8대","문승배",1),("9대","고상린",1),("10대","이용희",0),("11대","고영섭",0),("12대","현승탁",0),
     ("13대","한경훈",0),("14대","김만순",1),("15대",None,1),("16대",None,1),("17·18대","부평국",0),
     ("19대","조한신",0),("20대","이상윤",0),("21대","현성우",1),("22대","강관보",0),("23대","이연봉",0),
     ("24대","현용행",0),("25대","우용구",0),("26대","정승영",0),("27대","이기창",0),("28대","문성종",0),
     ("29대","양경필",0),("30대","김양근",0),("31대","강지윤",0),("32대","강희석",0)]

pcards = []
for d, n, dead in reversed(P):
    cur = d == "32대"
    name = ("故 " if dead else "") + n if n else "이름 확인 중"
    cls = "pc2" + (" cur" if cur else "") + ("" if n else " tbd")
    pcards.append(
        '<li class="%s"><span class="av" aria-hidden="true"><svg viewBox="0 0 48 48"><circle cx="24" cy="18" r="9"/><path d="M6 46c1-11 9-17 18-17s17 6 18 17z"/></svg></span>'
        '<b>%s</b><span>%s</span><em>%s</em></li>' % (cls, d, name, "현재 회장" if cur else "사진 준비 중"))

css = """
.part{font-size:26px;margin:0 0 4px}
nav.sub{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:1px solid var(--line)}
nav.sub .wrap{display:flex;gap:8px;overflow-x:auto;padding-top:8px;padding-bottom:8px;scrollbar-width:none}
nav.sub .wrap::-webkit-scrollbar{display:none}
nav.sub a{flex:none;min-height:44px;display:inline-flex;align-items:center;padding:0 18px;font-size:17px;font-weight:700;color:var(--ink);background:var(--card);border-radius:999px;text-decoration:none;white-space:nowrap}
nav.sub a.back{background:transparent;color:var(--soft)}
nav.sub a:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
.gchart{background:var(--card);border-radius:12px;padding:14px 10px 6px;position:relative}
.gchart svg{display:block;width:100%;height:auto;overflow:visible}
.gchart text{font-family:inherit;fill:var(--soft);font-size:12px}
.gchart .val{fill:var(--ink);font-weight:700;font-size:13px}
.plist2{list-style:none;margin:0;padding:0 0 10px;display:grid;grid-template-rows:repeat(2,auto);grid-auto-flow:column;grid-auto-columns:132px;gap:10px;overflow-x:auto;scroll-snap-type:x proximity;-webkit-overflow-scrolling:touch}.plist2 .pc2{scroll-snap-align:start}
.pc2{background:var(--card);border-radius:12px;padding:12px 10px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:2px}
.pc2 .av{width:64px;height:64px;border-radius:50%;background:var(--line);display:flex;align-items:flex-end;justify-content:center;overflow:hidden;margin-bottom:6px}
.pc2 .av svg{width:56px;height:56px;fill:var(--soft);opacity:.55}
.pc2 b{font-size:14px;color:var(--blue)}
.pc2 span:not(.av){font-size:17px;font-weight:700}
.pc2 em{font-style:normal;font-size:13px;color:var(--soft)}
.pc2.cur{outline:2px solid var(--blue)}
.pc2.tbd span:not(.av){color:var(--soft);font-weight:500;font-size:15px}
.mast a.back{color:#fff;opacity:.85;font-size:14px}
@media(max-width:600px){.tiles{grid-template-columns:1fr 1fr}.tile{padding:14px}.tile .v{font-size:28px}.tile .v small{font-size:15px}}
hr.sp{border:0;border-top:1px solid var(--line);margin:34px 0 0}
.ytabs{display:flex;gap:10px;margin:12px 0 6px}
.ytabs button{font:inherit;font-size:18px;font-weight:800;padding:10px 22px;border-radius:999px;border:2px solid var(--blue);background:#fff;color:var(--blue);cursor:pointer;min-height:44px}
.ytabs button[aria-selected="true"]{background:var(--blue);color:#fff}
.tblgo{font:inherit;font-size:15px;font-weight:800;margin-left:12px;padding:6px 14px;border-radius:999px;border:0;background:var(--blue)!important;color:#fff!important;cursor:pointer;vertical-align:middle;min-height:36px;letter-spacing:0}
.ynew{background:var(--card,#fff);border:1px solid var(--line);border-radius:16px;padding:26px 22px;margin:14px 0;text-align:center;font-size:18px;line-height:1.6}
"""

nav = ('<nav class="sub" aria-label="자료실 바로가기"><div class="wrap">'
       '<a class="back" href="../">← 소식지</a><a href="#grad">졸업생 수</a><a href="#pres">역대 회장</a><a href="#dues">연회비</a><a href="#manman">만만장학금</a></div></nav>')

top = '''
<section id="grad">
<h2 class="part">기수별 졸업생 수</h2>
<p class="lead">1회부터 69회까지, 졸업생이 이렇게 이어져 왔습니다. 막대를 누르면 그 기수의 숫자가 나옵니다.</p>
<div class="tiles">
 <div class="tile"><div class="l">총 졸업생</div><div class="v">25,668<small>명</small></div><div class="s">1회(1958)~69회(2026)</div></div>
 <div class="tile"><div class="l">가장 많은 기수</div><div class="v">29회<small></small></div><div class="s">566명 (1986년 졸업)</div></div>
 <div class="tile"><div class="l">첫 졸업생</div><div class="v">58<small>명</small></div><div class="s">1회, 1958년</div></div>
 <div class="tile"><div class="l">올해 졸업</div><div class="v">381<small>명</small></div><div class="s">69회, 2026년</div></div>
</div>
<div class="gchart" id="g1" style="margin-top:14px"></div>
<p class="note">졸업 연도는 기수에 1957을 더한 값입니다(1회=1958). 자료: 총동문회 사무국 기수별 졸업 내역(합계 25,668명).</p>
<details><summary>표로 보기 (69개 기수)</summary><table id="gtbl"><tr><th>기수</th><th>졸업 연도</th><th>졸업생(명)</th></tr></table></details>
</section>
<hr class="sp">
<section id="pres">
<h2 class="part">역대 총동문회장</h2>
<p class="lead">현재 제32대 회장님부터 초대까지 이어 온 회장님입니다. 옆으로 넘겨 보세요. 사진은 원본을 받는 대로 바꿔 넣습니다.</p>
<ul class="plist2">%s</ul>
<p class="note">故는 고인이 되신 분입니다. 이름이 &lsquo;확인 중&rsquo;인 곳은 총동문회 사무국 확인 후 채웁니다.</p>
</section>
<hr class="sp">
<h2 class="part" id="manman" style="padding-top:26px">만만장학금<button type="button" class="tblgo">표로 보기</button></h2>
<p class="lead">만만장학금은 해마다 새로 시작합니다. 연도를 눌러 지난해 자료도 볼 수 있습니다.</p>
<div class="ytabs" role="tablist" aria-label="만만장학금 연도 고르기"><button type="button" role="tab" data-y="2026" aria-selected="true">2026년</button><button type="button" role="tab" data-y="2027" aria-selected="false">2027년</button></div>
<div id="mm2026">
''' % "".join(pcards)

script = '''
<script>
(function(){
const G=%s;
function gdraw(){
 const box=document.getElementById("g1");box.innerHTML="";
 const W=Math.max(300,box.clientWidth-20),H=250,L=40,R=10,Tp=26,B=30,n=G.length,bw=(W-L-R)/n;
 const svg=el("svg",{viewBox:"0 0 "+W+" "+H,role:"img","aria-label":"기수별 졸업생 수 막대그래프"},box);
 const max=600,y=v=>Tp+(H-Tp-B)*(1-v/max);
 for(let k=0;k<=3;k++){const v=200*k;el("line",{x1:L,x2:W-R,y1:y(v),y2:y(v),stroke:"var(--line)"},svg);el("text",{x:L-6,y:y(v)+4,"text-anchor":"end"},svg).textContent=v}
 const pk=G.indexOf(Math.max.apply(null,G));
 const bars=G.map((g,i)=>{const w=Math.max(1.5,bw-1),x0=L+i*bw,r=el("rect",{x:x0,y:y(g),width:w,height:y(0)-y(g),fill:i===pk?"var(--red)":"var(--blue)",rx:1},svg);return[r,x0+w/2,y(g)]});
 [1,10,20,30,40,50,60,69].forEach(k=>{const i=k-1;el("text",{x:L+i*bw+bw/2,y:H-10,"text-anchor":"middle"},svg).textContent=k+"회"});
 el("text",{x:bars[pk][1],y:bars[pk][2]-6,"text-anchor":"middle",class:"val"},svg).textContent="29회 566명";
 const tip=tipFor(box),hl=el("rect",{width:0,height:0,fill:"none",stroke:"var(--ink)","stroke-width":1.5},svg);
 const ov=el("rect",{x:L,y:0,width:W-L-R,height:H,fill:"transparent"},svg);
 const mv=e=>{const r=svg.getBoundingClientRect(),sx=(e.clientX-r.left)*W/r.width;let i=Math.floor((sx-L)/bw);i=Math.max(0,Math.min(n-1,i));const b=bars[i][0];hl.setAttribute("x",b.getAttribute("x"));hl.setAttribute("y",b.getAttribute("y"));hl.setAttribute("width",b.getAttribute("width"));hl.setAttribute("height",b.getAttribute("height"));const sc=r.width/W;tip("<b>"+(i+1)+"회</b> ("+(1958+i)+"년)<br>"+G[i]+"명",bars[i][1]*sc,bars[i][2]*sc+8)};
 ov.addEventListener("pointermove",mv);ov.addEventListener("pointerdown",mv);ov.addEventListener("pointerleave",()=>{tip(null);hl.setAttribute("width",0)});
}
document.querySelectorAll(".tblgo").forEach(b=>b.addEventListener("click",()=>{const t=document.querySelector('.ytabs button[data-y="2026"]');if(t)t.click();const x=document.getElementById("tblbox");x.open=true;x.scrollIntoView({behavior:"smooth",block:"start"})}));
document.querySelectorAll(".ytabs button").forEach(b=>b.addEventListener("click",()=>{document.querySelectorAll(".ytabs button").forEach(x=>x.setAttribute("aria-selected",x===b));["2026","2027"].forEach(y=>{document.getElementById("mm"+y).hidden=(y!==b.dataset.y)})}));
gdraw();let rw=innerWidth;addEventListener("resize",()=>{if(Math.abs(innerWidth-rw)>40){rw=innerWidth;gdraw()}});
const gt=document.getElementById("gtbl");G.forEach((g,i)=>{const r=gt.insertRow();[(i+1)+"회",1958+i,g].forEach(v=>r.insertCell().textContent=v)});
})();
</script>
''' % json.dumps(G)

h = src
h = h.replace("<title>2026 만만장학금 현황</title>", "<title>총동문회 자료실 · 연습판2</title>")
h = h.replace("</style>\n</head>", css + "</style>\n</head>", 1)
h = h.replace('<header class="mast"><div class="wrap">\n<small>제주제일고등학교 총동문회 · 一脈</small>\n<h1>2026 만만장학금 현황</h1>\n<p>후배들을 위해 동문 <b class="k">만</b> 명이 <b class="k">만</b> 원 이상. 1년에 딱 한 번, 2022년 4월 15일부터 이어온 일맥인의 자부심입니다.</p>\n</div></header>',
  '<header class="mast"><div class="wrap">\n<small>제주제일고등학교 총동문회 · 一脈</small>\n<h1>총동문회 자료실</h1>\n<p>졸업생 수, 역대 회장, 만만장학금까지. 총동문회의 기록을 한곳에 모았습니다.</p>\n</div></header>\n' + nav, 1)
assert "총동문회 자료실</h1>" in h
h = h.replace('<main class="wrap">\n<section>\n<h2>한눈에 보기</h2>', '<main class="wrap">\n' + top + '<section>\n<h2>한눈에 보기</h2>', 1)
assert 'id="pres"' in h
h = h.replace("<h2>참여는 이렇게 늘었어요</h2>", "<h2>참여는 이렇게 늘었어요</h2>", 1)
h = h.replace("</script>\n<!--BETA-->", "</script>\n" + script + "<!--BETA-->", 1)
assert "gdraw" in h
h = h.replace("제주은행 39-01-016313", "제주은행 39-01-016313")
h = h.replace("</main>", '</div>\n<div id="mm2027" hidden><div class="ynew"><b>2027년 만만장학금</b><br>새해에 새로 시작합니다.<br>참여 현황은 시작하는 대로 이곳에 올립니다.</div>' + HOW + '</div>\n</main>', 1)
assert 'id="mm2027"' in h

FONT_LINK = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">'
FONT_CSS = ('<style id="theme">:root{--ff:"Pretendard Variable",Pretendard,"Noto Sans KR",system-ui,sans-serif}'
            'html *{font-family:var(--ff)!important}h1,h2{font-weight:800!important;letter-spacing:-.03em}'
            '.mast{background:var(--bg)!important;color:var(--blue)!important;border-bottom:1px solid var(--line)!important}'
            '.mast small,.mast p{color:var(--soft)!important;opacity:1!important}.mast b.k{color:var(--red)!important}'
            '.mast a.back{color:var(--soft)!important}</style>')
# 연회비는 만만장학금과 성격이 달라 자료실 메뉴에서 따로 둔다: '연회비' 장을 만만장학금 앞으로 옮김
_d = _re.search(r'<section class="sec2">.*?</section>\n?', h, _re.S)
assert _d, "연회비 칸을 찾지 못함"
h = h.replace(_d.group(0), "", 1)
_dues = '<section id="dues" style="padding-top:26px">\n<h2 class="part">연회비</h2>\n' + _d.group(0).replace('<section class="sec2">', '<div>', 1).rsplit('</section>', 1)[0].replace('<h2>2026년 연회비', '<h2 style="font-size:21px">2026년 연회비', 1) + '</div>\n</section>\n\n'
_k = '<h2 class="part" id="manman"'
assert _k in h
h = h.replace(_k, _dues + _k, 1)
for name, label, themed in (("beta2", "검토용", False), ("beta2b", "2안", True), ("beta2c", "3안", True)):
    t = h
    if themed:
        t = t.replace("</head>", FONT_LINK + FONT_CSS + "</head>", 1)
    t = t.replace("연습판<small>검토용</small>", "연습판2<small>자료실 " + ("" if not themed else label) + "</small>")
    d = ROOT / "_gen" / name / "archive"
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(t, encoding="utf-8")
    print(name + "/archive/index.html", len(t))


# ---- 만만장학금 단독 페이지 (소식지 위쪽 '자세히 보기' 단추가 가는 곳): 글씨체·모양을 소식지와 맞추고 연도 단추를 단다.
mm = src
mm = mm.replace("<title>2026 만만장학금 현황</title>", "<title>만만장학금 · 제주제일고등학교 총동문회</title>")
mm = mm.replace("</style>\n</head>", css + "</style>\n</head>", 1)
mm = mm.replace("<h1>2026 만만장학금 현황</h1>", '<h1>만만장학금<button type="button" class="tblgo">표로 보기</button></h1>', 1)
mm = mm.replace('<small>제주제일고등학교 총동문회 · 一脈</small>', '<a class="back" href="../">← 소식지</a><br><small>제주제일고등학교 총동문회 · 一脈</small>', 1)
mm = mm.replace('<main class="wrap">\n<section>', '<main class="wrap">\n' + (
    '<div class="ytabs" role="tablist" aria-label="만만장학금 연도 고르기"><button type="button" role="tab" data-y="2026" aria-selected="true">2026년</button>'
    '<button type="button" role="tab" data-y="2027" aria-selected="false">2027년</button></div>\n<div id="mm2026">\n<section>'), 1)
assert 'id="mm2026"' in mm
mm = mm.replace("</main>", '</div>\n<div id="mm2027" hidden><div class="ynew"><b>2027년 만만장학금</b><br>새해에 새로 시작합니다.<br>참여 현황은 시작하는 대로 이곳에 올립니다.</div>' + HOW + '</div>\n'
                '<p class="note" style="margin-top:22px"><a href="../archive/#grad">총동문회 자료실에서 졸업생 수·역대 회장도 보기 →</a></p>\n</main>', 1)
tabjs = ('<script>' + '''document.querySelectorAll(".tblgo").forEach(b=>b.addEventListener("click",()=>{const t=document.querySelector('.ytabs button[data-y="2026"]');if(t)t.click();const x=document.getElementById("tblbox");x.open=true;x.scrollIntoView({behavior:"smooth",block:"start"})}));''' + '\n' + 'document.querySelectorAll(".ytabs button").forEach(b=>b.addEventListener("click",()=>{'
         'document.querySelectorAll(".ytabs button").forEach(x=>x.setAttribute("aria-selected",x===b));'
         '["2026","2027"].forEach(y=>{document.getElementById("mm"+y).hidden=(y!==b.dataset.y)})}));</script>\n')
mm = mm.replace("<!--BETA--><style>#beta-badge", tabjs + "<!--BETA--><style>#beta-badge", 1)
assert "ytabs button" in mm
for name, label, themed in (("beta2", "검토용", False), ("beta2b", "2안", True), ("beta2c", "3안", True)):
    t = mm
    if themed:
        t = t.replace("</head>", FONT_LINK + FONT_CSS + "</head>", 1)
    t = t.replace("연습판<small>검토용</small>", "연습판2<small>만만장학금 " + ("" if not themed else label) + "</small>")
    d = ROOT / "_gen" / name / "manman"
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(t, encoding="utf-8")
    print(name + "/manman/index.html", len(t))
