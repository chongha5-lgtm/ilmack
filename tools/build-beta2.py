#!/usr/bin/env python3
"""연습판2 만들기: beta/index.html 을 읽어 beta2/index.html 을 만듭니다.
본판(루트)과 연습판(beta/)은 건드리지 않습니다. 사진·영상은 ../beta/ 것을 그대로 씁니다.
사용: python3 -I tools/build-beta2.py
"""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / "src" / "index.html").read_text(encoding="utf-8")
h = src

# 1) 사진·영상·보조 페이지 길을 ../beta/ 로
h = re.sub(r'(["\'`(=])(img|vid)/', r'\1../beta/\2/', h)
h = h.replace('href="matjip/"', 'href="../beta/matjip/"')
h = h.replace('watch.html?', '../beta/watch.html?')
h = h.replace('href="thumb.jpg"', 'href="../beta/thumb.jpg"')

# 2) 방문 통계(본판용) 제거, 제목·표지 이름 바꾸기
if "<!--STATS-->" in h:
    h = h[:h.index("<!--STATS-->")] + h[h.index("<!--/STATS-->") + len("<!--/STATS-->"):]
h = h.replace("<title>2026 一脈 소식지</title>", "<title>2026 一脈 소식지 · 연습판2</title>")
h = h.replace("연습판<small>검토용</small>", "연습판2<small>검토용</small>")
h = h.replace("연습판입니다. 확인 후 본판 반영하면 본판 주소에 올라갑니다.", "연습판2입니다. 새 화면을 시험하는 곳이며 본판과 무관합니다.")

# 3) 데이터를 뒤쪽 스크립트에서도 쓸 수 있게
h = h.replace("const E=[", "const E=window.__E=[", 1)
h = h.replace('var b=ev.target.closest(".ytog");if(!b)return;ev.stopImmediatePropagation();',
              'var b=ev.target.closest(".ytog");if(!b)return;ev.stopImmediatePropagation();if(b.dataset.dr){window.open("https://drive.google.com/file/d/"+b.dataset.yt+"/view","_blank","noopener");return}', 1)
h = h.replace("const P=[", "const P=window.__P=[", 1)

# 4) 고정 메뉴: 맨 위(제호 바로 아래)로 옮기고 7개로
nav_old = re.search(r'<nav aria-label="꼭지 바로가기">.*?</nav>', h, re.S).group(0)
h = h.replace(nav_old, "")
nav_new = ('<nav id="menu" aria-label="장 바로가기"><div class="wrap">'
           '<a href="#greet">인사말</a><a href="#rep">一脈 행사</a><a href="#hist">一脈 역사관</a><a href="#year">한 해 달력</a>'
           '<a href="#org">총동문회</a><a href="#festival">축제</a><a href="#school">모교와 함께</a><a href="#give">장학과 나눔</a>'
           '<a href="#grad">졸업기념</a><a href="#class">회별기념</a><a href="#people">기타</a>'
           '<a href="#pride">자랑스런 일고인</a><a href="#heart">함께한 마음</a><a href="archive/">총동문회 자료실</a>'
           '</div></nav>')
h = h.replace("</header>", "</header>\n" + nav_new, 1)

# 4-1) 맨 위 버튼: 만만장학금 버튼은 '총동문회 자료실' 버튼으로 바꾸고, '2025년 자취' 자리에 연도 버튼(2026 | 2025). 내년엔 2027 을 더하면 됨.
#      2025 영상 팝업(y25b)은 '一脈 행사' 카드가 쓰므로 숨김 단추로 남김
h = re.sub(r'<a class="mm"[^>]*href="manman/"[^>]*>[^<]*</a>', '<a class="mm" href="archive/" target="_blank" rel="noopener">총동문회 자료실 ›</a>', h, count=1)
_yb = re.search(r'<button type="button" class="mm" id="y25b" data-f="y2025">2025년 자취 ›</button>', h)
assert _yb, "2025년 자취 단추를 찾지 못함"
h = h.replace(_yb.group(0), '<span class="yrs" role="navigation" aria-label="연도 고르기"><!--Y27--><a href="2027/">2027</a><!--/Y27--><a href="./" aria-current="page">2026</a><a href="2025/">2025</a></span>'
              '<button type="button" id="y25b" data-f="y2025" hidden></button>', 1)
h = h.replace("</style>\n</head>", ".mast .yrs{flex:none}.mast .yrs a{flex:none;white-space:nowrap;padding:6px 13px}.yrs{display:flex;gap:6px;align-self:center;order:-1}.yrs a{display:inline-flex;align-items:center;min-height:36px;padding:6px 16px;border-radius:999px;border:1.5px solid var(--blue);color:var(--blue);text-decoration:none;font-weight:800;font-size:15px}.yrs a[aria-current=page]{background:var(--blue);color:#fff}.yrs a:focus-visible{outline:3px solid var(--gold);outline-offset:2px}</style>\n</head>", 1)

# 4-2) 숫자로 보는 2026년 → 총동문회 자료실 숫자 4칸 (+자료실 링크). nEv/nVid 는 스크립트가 찾으므로 숨겨서 남김
nums_old = re.search(r'<div class="nums" aria-label="숫자로 보는 2026년">.*?</div>\n</div>', h, re.S).group(0)
nums_new = ('<div class="nums" aria-label="숫자로 보는 총동문회">'
            '<div><b>25,668</b><span>총 졸업생 (명)</span></div>'
            '<div><b>32</b><span>역대 총동문회장 · 제32대까지</span></div>'
            '<div><b>2,000+</b><span>제45회 축제의 날 참석 (명, 한라일보 보도)</span></div>'
            '<div><b>765</b><span>만만장학금 후원 동문 (명)</span></div>'
            '</div>\n<p style="margin:14px 0 0"><a class="ghost-link" href="archive/" style="display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:999px;background:var(--blue);color:#fff;font-weight:700;text-decoration:none">총동문회 자료실 보기 →</a>'
            '<span id="nEv" hidden></span><span id="nVid" hidden></span></p>')
h = h.replace(nums_old, nums_new, 1)

# 4-3) 축제 장의 긴 문구(5.7.)를 간략하게
_m = re.search(r"제2차 축제 점검과 제3차 회장단 회의\..*?다짐했습니다\.", h, re.S)
assert _m, "축제 5.7. 문구를 찾지 못함"
h = h.replace(_m.group(0), "제2차 축제 점검과 제3차 회장단 회의. 책자 412쪽에 광고가 늘고, 푸짐한 경품과 Clean 축제를 준비했습니다.", 1)


# 4-4) 회장단회의 칸 → 한 줄 (연습판 2026)
_mm = re.search(r'<div class="meet" aria-label="2026년 회장단 회의">\n((?:<div><b>.*?</div>)+)\n</div>', h, re.S)
assert _mm, "회장단회의 칸을 찾지 못함"
_ds = re.findall(r"<span>(.*?)</span>", _mm.group(1))
h = h.replace(_mm.group(0), '<p class="meetline" aria-label="2026년 회장단 회의"><b>%s</b>%s</p>' % ("일곱 차례", "".join("<span><i>%d차</i>%s</span>" % (k + 1, x) for k, x in enumerate(_ds))), 1)

# 4-5) 부서별 활동 칸 (연습판 2026): 부서 모임 카드 2장을 총동문회 칸에서 옮겨 온다
h = h.replace('{s:"org",m:3,d:"3. 27.",', '{s:"org",dp:1,m:3,d:"3. 27.",', 1)
h = h.replace('{s:"org",m:5,d:"5. 14.",', '{s:"org",dp:1,m:5,d:"5. 14.",', 1)
h = h.replace('e.s===g.dataset.sec?card(e,i):""', '(g.dataset.sec==="dept"?e.dp:(e.s===g.dataset.sec&&!e.dp))?card(e,i):""', 1)
assert 'g.dataset.sec==="dept"' in h
h = h.replace('<a href="#org">총동문회</a>', '<a href="#org">총동문회</a><a href="#dept">부서별 활동</a>', 1)
_dept = ('<section class="band" id="dept"><div class="wrap"><div class="sec-h"><h2>부서별 활동</h2>'
         '<p>각 부 임원들이 함께 모여 한 해 일을 의논했습니다.</p></div><div class="grid" data-sec="dept"></div></div></section>\n\n')
h = h.replace('<section class="band" id="festival">', _dept + '<section class="band" id="festival">', 1)


# 용어 통일: 우리 총동문회의 회관은 "총동문회관"
h = h.replace("동문회관", "총동문회관").replace("총총동문회관", "총동문회관")

# 4-6) 사진 없는 카드: 학교 색 바탕에 큰 一脈 (제목은 아래 글자로)
h = h.replace('<div class="noph">${esc(e.t)}</div>', '<div class="noph" aria-hidden="true">一脈</div>', 1)
h = h.replace('${e.img?`<h3>${esc(e.t)}</h3>`:""}', '<h3>${esc(e.t)}</h3>', 1)
assert 'aria-hidden="true">一脈' in h
h = h.replace("</style>\n</head>", """.card:not(.in-modal),.card.in-modal{container-type:inline-size}
.card .noph{align-items:center;justify-content:center;padding:0;background:var(--deep,#0d2a5c);color:#f0d68a;font:800 28cqw/1 "Nanum Myeongjo",serif!important;font-size:28cqw!important;line-height:1!important;letter-spacing:.06em!important;white-space:nowrap;aspect-ratio:16/10!important;padding:0!important}</style>\n</head>""", 1)

# 5) 올해의 자랑 (여는 글 아래)
pride = '''
<section class="band" id="pride" style="background:var(--card)"><div class="wrap">
<div class="sec-h"><h2>자랑스런 일고인</h2><p>7월 신문 광고에 실린 상반기 자랑스런 일고인 명단입니다. 옆으로 넘겨 보세요.</p></div>
<p class="plg"><i class="pbd pbd-취임">취임</i> 취임 <i class="pbd pbd-수상">수상</i> 수상 <i class="pbd pbd-수훈">수훈</i> 훈장·포장 <i class="pbd pbd-기여">기여</i> 기여 <i class="pbd pbd-승진">승진</i> 승진·진급 <i class="pbd pbd-합격">합격</i> 합격·취득</p>
<div class="rail" id="prideRail" tabindex="0" aria-label="올해의 자랑 카드 목록"></div>
</div></section>
'''

# 6) 대표행사 + 함께한 마음 (맺는 글 앞)
rep_html = '''
<section class="band" id="rep" style="background:var(--card)"><div class="wrap">
<div class="sec-h"><h2>一脈 행사</h2><p>이곳은 아래 소식들을 주제별로 모은 통합 영상으로 채워질 공간입니다. 지금은 대표 영상을 먼저 올렸습니다. 옆으로 넘겨 보세요.</p></div>
<div class="years" id="repYears" role="tablist" aria-label="연도 고르기"></div>
<div class="rail" id="repGrid"></div>
<p class="note">옛날 자료는 찾는 대로 연도를 더해 가겠습니다.</p>
</div></section>

'''

hist_html = '''
<section class="band" id="hist"><div class="wrap">
<div class="sec-h"><h2>一脈 역사관</h2><p>一脈의 역사를 1편부터 6편까지 차례로 만나 보세요. 1편부터 6편까지 모두 열려 있습니다. 옆으로 넘겨 보세요.</p></div>
<div class="rail" id="histRail" tabindex="0" aria-label="一脈 역사관 1편부터 6편"></div>
<p class="aiq">※ 일맥역사관은 제주제일고등학교 홈페이지 자료를 기반으로 제작되었습니다.<br>※ 포스터 그림은 AI가 만든 이미지입니다.</p>
</div></section>
'''
heart_html = '''
<section class="band" id="heart"><div class="wrap">
<div class="sec-h"><h2>💙 함께한 마음 · 만만장학금</h2><p>후배들을 위해 동문 만 명이 만 원 이상. 2026년 12월 16일 기준입니다.</p></div>
<div class="nums heart-nums">
<div><b>765명</b><span>올해 참여 동문</span></div>
<div><b>1,386만 원</b><span>올해 모금액</span></div>
<div><b>500만 원</b><span>5월 17일 모교에 전달</span></div>
<div><b>6,306만 원</b><span>2022년부터 누적 기부</span></div>
</div>
<div class="meter" aria-label="목표 1만 명 중 765명 참여"><div class="bar"><i style="width:7.65%"></i></div><div class="row"><span>목표 동문 <b>1만 명</b>까지</span><span><b>765명</b> · 7.7%</span></div></div>
<p style="margin:18px 0 0"><a class="vbtn ghost-link" href="manman/" target="_blank" rel="noopener">만만장학금 현황 자세히 보기 ›</a></p>
</div></section>
'''
h = h.replace('<section class="band cal" id="year">', rep_html + '\n' + hist_html + '\n<section class="band cal" id="year">', 1)
h = h.replace('<section class="band close" id="end">', pride + '\n' + heart_html + '\n<section class="band close" id="end">', 1)

# 7) CSS
css = r'''
<style id="meetline">.meetline{margin:0 0 22px;display:flex;flex-wrap:wrap;gap:8px;align-items:center}.meetline b{color:var(--blue);margin-right:6px;font-size:17px}.meetline span{background:var(--card);border:1px solid var(--line);border-radius:999px;padding:6px 14px;font-size:15px;white-space:nowrap}.meetline span i{font-style:normal;color:var(--blue);font-weight:800;margin-right:6px}</style>
<style id="beta2-css">
/* ===== 연습판2: 맨 위 고정 메뉴 ===== */
html{scroll-padding-top:70px}
nav#menu{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:2px solid var(--blue);box-shadow:0 2px 6px rgba(0,0,0,.06)}
nav#menu .wrap{display:flex;gap:8px;overflow-x:auto;padding-top:8px;padding-bottom:8px;scrollbar-width:none;-webkit-overflow-scrolling:touch}
nav#menu .wrap::-webkit-scrollbar{display:none}
nav#menu a{flex:none;min-height:44px;display:inline-flex;align-items:center;padding:0 18px;font-size:17px;font-weight:700;color:var(--ink);background:var(--card);border-radius:999px;text-decoration:none;white-space:nowrap}
nav#menu a[aria-current=true]{background:var(--blue);color:#fff}
nav#menu a:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
/* ===== 짧은 카드 (폰 2열 / PC 3열) ===== */
.grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
@media(max-width:980px){.grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}}
@media(max-width:700px){.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}
.card{position:relative}
.card:not(.in-modal){cursor:pointer;border-radius:6px;overflow:hidden;transition:transform .12s}
.card:not(.in-modal):hover{transform:translateY(-2px)}
.card:not(.in-modal):focus-visible{outline:3px solid var(--gold);outline-offset:2px}
.card:not(.in-modal) .ph{aspect-ratio:4/3!important;position:relative}
.card:not(.in-modal) .ph img{object-position:center 30%}
.card:not(.in-modal) .ph.txt{background:#e9edf5}
.card:not(.in-modal) .ph.txt img{object-fit:contain}
.card:not(.in-modal) .noph{aspect-ratio:4/3;font-size:17px;line-height:1.3;padding:12px;position:relative;overflow:hidden}
.card:not(.in-modal) .bd{padding:10px 12px 14px;gap:4px}
.card:not(.in-modal) .bd>*:not(.date):not(h3):not(.pfh){display:none!important}
.card:not(.in-modal) h3{font-size:17px;line-height:1.35;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.card:not(.in-modal) .pfh h3{margin-top:0}
.card:not(.in-modal) .pf{width:56px;height:68px}
.card:not(.in-modal) .pfh{position:relative}
@media(min-width:701px){.card:not(.in-modal) h3{font-size:19px}}
.date{font-size:15px}
.vb{position:absolute;right:8px;bottom:8px;z-index:2;display:inline-flex;align-items:center;gap:5px;min-height:44px;padding:4px 16px;border:0;border-radius:999px;background:rgba(196,42,47,.95);color:#fff;font:700 16px/1 "Noto Sans KR",sans-serif;cursor:pointer;box-shadow:0 1px 5px rgba(0,0,0,.4)}
.vb:focus-visible{outline:3px solid var(--gold)}
.vb[hidden]{display:none!important}
.vb.inline{position:static;display:inline-flex;margin-top:8px;box-shadow:none}
.pfh .vb{bottom:0}
/* ===== 팝업 (폰은 아래에서 올라오는 창) ===== */
#pop{position:fixed;inset:0;z-index:200;display:flex;align-items:flex-end;justify-content:center;background:rgba(6,14,32,.72)}
#pop[hidden]{display:none}
#pop .sheet{width:min(760px,100%);max-height:92vh;max-height:92dvh;display:flex;flex-direction:column;background:var(--bg);border-radius:18px 18px 0 0;overflow:hidden;animation:up .22s ease-out}
@media(min-width:701px){#pop{align-items:center;padding:24px}#pop .sheet{border-radius:14px;max-height:90vh}}
@keyframes up{from{transform:translateY(40px);opacity:.4}to{transform:none;opacity:1}}
@media(prefers-reduced-motion:reduce){#pop .sheet{animation:none}}
#pop .bar{flex:none;display:flex;justify-content:flex-end;align-items:center;gap:10px;padding:10px 14px;border-bottom:1px solid var(--line);background:var(--bg)}
#pop .bar button{min-height:48px;padding:0 18px;border:0;border-radius:999px;font:700 17px/1 "Noto Sans KR",sans-serif;cursor:pointer}
#pop .back{background:var(--card);color:var(--ink);width:100%;min-height:52px}
#pop .foot{flex:none;padding:10px 14px calc(10px + env(safe-area-inset-bottom));border-top:1px solid var(--line);background:var(--bg)}
#pop .foot button{border:0;border-radius:999px;font:700 17px/1 "Noto Sans KR",sans-serif;cursor:pointer}
#pop .xx{background:var(--blue);color:#fff}
#pop .body{overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch}
#pop .body>.card{background:transparent}
.card.in-modal{display:flex;flex-direction:column}
.card.in-modal .bd{display:contents}
.card.in-modal .ph{order:1;aspect-ratio:auto!important}
.card.in-modal .ph img{height:auto;object-fit:contain}
.card.in-modal .noph{order:1}
.card.in-modal .vplay,.card.in-modal .ytplay{order:0;margin:0}
.card.in-modal .vplay video{border-radius:0}
.card.in-modal .ytplay .ytbox{border-radius:0}
.card.in-modal .ytplay>a,.card.in-modal .vplay>a{margin:6px 18px}
.card.in-modal .bd>*:not(.vplay):not(.ytplay){margin-left:18px;margin-right:18px}
.card.in-modal .date{order:2;margin-top:16px;font-size:16px}
.card.in-modal h3{order:3;font-size:clamp(22px,4.6vw,28px);margin-top:4px}
.card.in-modal .pfh{order:2;margin-top:16px}
.card.in-modal .vids{order:4;margin-top:12px;padding-top:0}
.card.in-modal p{order:5;font-size:18px;line-height:1.75;margin-top:12px}
.card.in-modal .gph{order:6}
.card.in-modal .bd>*:last-child{margin-bottom:28px}
body.pop-open{overflow:hidden}
.vbtn,.vlink{font-size:16px}
.vbtn{min-height:48px}
/* ===== 올해의 자랑 (옆으로 넘기는 카드) ===== */
#repGrid .rt{white-space:pre-line}
a.pc,a.pc *{text-decoration:none!important}a.pc{color:inherit}
#prideRail .pi.ph{position:relative;display:flex;align-items:flex-end;justify-content:center;background:#e9eefb;overflow:hidden}
#prideRail .pi.ph{align-items:center}
#prideRail .pi.ph img{width:132px;height:132px;max-width:none;border-radius:50%;object-fit:cover;object-position:50% 18%;border:4px solid #fff;box-shadow:0 0 0 5px #c9d6f5,0 4px 10px rgba(30,60,140,.18)}
#prideRail .pi.ph.team img{width:100%;height:100%;border-radius:0;border:0;box-shadow:none;object-position:50% 50%}
.pbd{display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:50%;font:800 14px/1 var(--ff,sans-serif);font-style:normal;color:#fff;letter-spacing:-.04em;box-shadow:0 1px 4px rgba(0,0,0,.25);flex:none}
#prideRail .pi.ph .pbd{position:absolute;left:8px;top:8px}
.plg{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;font-size:15px;margin:2px 0 12px;color:var(--soft,#555)}
.plg .pbd{width:30px;height:30px;font-size:11px;box-shadow:none}
.pbd-취임{background:#1f4aa8}.pbd-수상{background:#c9282d}.pbd-수훈{background:#7a3fc0}.pbd-기여{background:#1c8a4e}.pbd-승진{background:#d9731a}.pbd-합격,.pbd-취득{background:#0f8f94}
.rail{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x proximity;padding:4px 2px 14px;-webkit-overflow-scrolling:touch}
.rail .pc{flex:none;width:min(240px,64vw);scroll-snap-align:start;background:var(--bg);border-radius:8px;overflow:hidden;display:flex;flex-direction:column;cursor:pointer;border:1px solid var(--line);text-align:left;font:inherit;color:inherit;padding:0}
.rail .pc:focus-visible{outline:3px solid var(--gold)}
.rail .pc .pi{position:relative;aspect-ratio:4/3;background:var(--blue);overflow:hidden;display:flex;align-items:center;justify-content:center;color:#fff;font:800 22px/1.2 "Nanum Myeongjo",serif;padding:10px;text-align:center}
.rail .pc .pi img{width:100%;height:100%;object-fit:cover;object-position:center 25%}
.rail .pc .pi.wide{background:#07131c}.rail .pc .pi.wide img{object-fit:contain;object-position:center}
.rail .pc .pt{padding:10px 12px 14px;display:flex;flex-direction:column;gap:3px}
.rail .pc b{font:800 19px/1.3 "Nanum Myeongjo",serif}
.rail .pc small{color:var(--red);font-weight:700;font-size:15px}
.rail .pc span{font-size:15.5px;line-height:1.45}
.rail .pc .art{margin-top:6px;font-size:15px;font-weight:700;color:var(--blue);text-decoration:underline}
.rail .pc.more{background:var(--deep);color:#fff;justify-content:center;align-items:center;text-align:center;padding:20px;gap:8px;text-decoration:none}
.rail .pc.more b{font-size:22px}
/* ===== 대표행사 ===== */
.years{display:flex;gap:10px;margin-bottom:20px;flex-wrap:wrap}
.years button{min-height:48px;padding:0 24px;border-radius:999px;border:2px solid var(--blue);background:var(--bg);color:var(--blue);font:800 19px/1 "Nanum Myeongjo",serif;cursor:pointer}
.years button[aria-selected=true]{background:var(--blue);color:#fff}
.rep-grid .rc{background:var(--card);border-radius:6px;overflow:hidden;cursor:pointer;display:flex;flex-direction:column;border:0;padding:0;text-align:left;font:inherit;color:inherit;position:relative}
.rep-grid .rc:focus-visible{outline:3px solid var(--gold)}
.rep-grid .rc .pi{aspect-ratio:4/3;overflow:hidden;position:relative;background:var(--line)}
.rep-grid .rc .pi img{width:100%;height:100%;object-fit:cover}
.rep-grid .rc .pt{padding:10px 12px 14px;display:flex;flex-direction:column;gap:4px}
.rep-grid .rc .kind{font-size:14px;font-weight:700;color:var(--red)}
.rep-grid .rc b{font:800 19px/1.35 "Nanum Myeongjo",serif}
/* ===== 2차 손질: 사진 크기 고정 · 아래 글자 한 단계 작게 ===== */
.card:not(.in-modal) h3{font-size:16px}
.card:not(.in-modal) .date{font-size:14px}
@media(min-width:701px){.card:not(.in-modal) h3{font-size:18px}}
.card:not(.in-modal) .noph{font-size:16px}
.card:not(.in-modal) .pfh{display:flex;flex-direction:column-reverse;gap:0;margin:-10px -12px 0}
.card:not(.in-modal) .pfh>div{padding:10px 12px 0}
.card:not(.in-modal) .pf{width:100%;height:auto;aspect-ratio:4/3;object-fit:contain;object-position:center;background:#e9edf5;border-radius:0}
.card:not(.in-modal) .pfh .vb{bottom:auto;top:8px}
.card.in-modal .ph{aspect-ratio:4/3!important;background:#111827}
.card.in-modal .ph img{width:100%;height:100%;object-fit:contain}
.rail .pc b{font-size:17px}
.rail .pc small{font-size:14px}
.rail .pc span{font-size:14.5px}
.rail .pc .art{font-size:14px}
.rail .pc .rt{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.rail .pc .vb{bottom:8px;right:8px}
.rail .pc.hc .pi{display:flex;align-items:center;justify-content:center;background:#0f1d3d;color:#fff;aspect-ratio:3/4;padding:0}
.rail .pc.hc .pi img{object-position:center}
.hintro{padding:12px 16px 18px;text-align:center}.hintro img{display:block;width:auto;max-width:min(300px,72vw);max-height:46vh;object-fit:contain;margin:0 auto;border-radius:6px}.hintro .aiq{margin:8px 0 0}#pop.intro .foot{display:none}#pop.intro .sheet{max-height:none}@media(max-width:700px){#pop.intro .sheet{border-radius:18px 18px 0 0}}.aiq{font-size:14px;color:var(--soft);margin:10px 0 0}.hintro .row{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:16px}.hintro .row button{min-height:48px;padding:0 22px;font-size:18px;font-weight:700;border-radius:999px;border:0;cursor:pointer}.hintro .go{background:var(--red);color:#fff}.hintro .no{background:var(--card);color:var(--ink);border:1px solid var(--line)!important}
.rail .pc.hc .hn{font:800 40px/1 "Nanum Myeongjo",serif}
.rail .pc.hc.soon{cursor:default;opacity:.85}
.rail .pc.fsoon{cursor:default}.rail .pc.fsoon .pi{aspect-ratio:16/9}.rail .pc.fsoon .pi img{width:100%;height:100%}
.rail .pc .vb.soonb{background:rgba(0,0,0,.45);box-shadow:none}
@media(max-width:700px){
.mast .wrap{padding-top:8px;padding-bottom:6px;gap:2px 12px}
.mast b{font-size:22px}
.mast span{font-size:12.5px}
.mast .mmg{flex-wrap:nowrap;overflow-x:auto;gap:6px;width:100%;padding-bottom:2px;scrollbar-width:none}
.mast .mmg::-webkit-scrollbar{display:none}
.mast .mm{min-height:36px;padding:4px 12px;font-size:13.5px}
nav#menu .wrap{padding-top:6px;padding-bottom:6px}
nav#menu a{min-height:40px}
}
.rail,nav#menu .wrap{-webkit-mask-image:linear-gradient(to right,#000 calc(100% - 36px),transparent);mask-image:linear-gradient(to right,#000 calc(100% - 36px),transparent)}
.rail.at-end,nav#menu .wrap.at-end{-webkit-mask-image:none;mask-image:none}
.steps .vlink{display:inline-flex;align-items:center;min-height:40px;margin-left:8px;padding:0 14px;border-radius:999px;background:var(--red);color:#fff!important;text-decoration:none!important;font-weight:700;font-size:15px;white-space:nowrap;vertical-align:middle}
.steps .vlink::before{content:"\25b6";font-size:11px;margin-right:6px}
@media(prefers-color-scheme:dark){nav#menu a[aria-current=true],.years button[aria-selected=true],#pop .xx,.ghost-link{color:#0b1120!important}}
/* 동문 동정 목록: 제목과 기사 보기만 (설명 줄은 숨김) */
.people .pd{display:block;font-size:0;line-height:0;margin:0}
.people .pd a{display:inline-flex;align-items:center;min-height:40px;margin-top:4px;font-size:15px;line-height:1.4;font-weight:700;color:var(--red)}
/* ===== 함께한 마음 ===== */
.heart-nums{grid-template-columns:repeat(4,minmax(0,1fr))}
@media(max-width:700px){.heart-nums{grid-template-columns:repeat(2,minmax(0,1fr))}}
.heart-nums b{font-size:clamp(24px,3.4vw,38px)}
.meter{margin-top:16px}
.meter .bar{height:16px;background:var(--line);border-radius:8px;overflow:hidden}
.meter .bar i{display:block;height:100%;background:var(--blue);border-radius:8px}
.meter .row{display:flex;justify-content:space-between;font-size:15px;color:var(--soft);margin-top:6px}
.ghost-link{background:var(--blue)!important;color:#fff!important}
.ghost-link::before{display:none!important}
</style>
'''
h = h.replace("</head>", css + "</head>", 1)

# 8) 스크립트 (맨 끝, 영상 재생 스크립트 뒤)
import json as _json, re as _re2
_pp = (ROOT / "src/pride/index.html").read_text(encoding="utf-8")
_rows = _re2.findall(r'^\["([^"]*)",(\d+),"([^"]*)","([^"]*)"(?:,"([^"]*)")?\]', _pp, _re2.M)
assert len(_rows) >= 30, len(_rows)
PRIDE_JSON = _json.dumps([[t, int(g) or "", n, c, u, i + 1] for i, (t, g, n, c, u) in enumerate(_rows)], ensure_ascii=False)
js = r'''
<div id="pop" hidden role="dialog" aria-modal="true" aria-label="소식 자세히 보기"><div class="sheet"><div class="bar"><button type="button" class="xx" aria-label="닫기">✕ 닫기</button></div><div class="body" id="popBody"></div><div class="foot"><button type="button" class="back">← 목록으로</button></div></div></div>
<script>
(function(){
  var E=window.__E||[];
  var pop=document.getElementById("pop"),body=document.getElementById("popBody"),cur=null,ph=null,lastFocus=null,custom=false;
  var esc=function(s){return String(s).replace(/[&<>"']/g,function(c){return({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[c]})};
  function stopMedia(root){
    root.querySelectorAll('[aria-expanded="true"]').forEach(function(b){b.click()});
    root.querySelectorAll("video").forEach(function(v){v.pause()});
    root.querySelectorAll(".ytbox").forEach(function(b){b.innerHTML=""});
  }
  function open(card,autoplay){
    if(!card)return;
    close(true);
    lastFocus=document.activeElement;
    ph=document.createElement("div");ph.style.height=card.offsetHeight+"px";ph.className="card-ph";
    card.parentNode.insertBefore(ph,card);
    card.classList.add("in-modal");card.removeAttribute("tabindex");card.removeAttribute("role");
    var b=card.querySelector(".vb");if(b)b.hidden=true;
    body.appendChild(card);cur=card;custom=false;
    pop.hidden=false;document.body.classList.add("pop-open");body.scrollTop=0;
    if(autoplay){var t=card.querySelector(".vids .vtog,.vids .ytog");if(t&&!t.dataset.dr&&t.getAttribute("aria-expanded")!=="true")t.click()}
    pop.querySelector(".xx").focus();
  }
  function openHTML(html){
    close(true);lastFocus=document.activeElement;
    body.innerHTML=html;custom=true;cur=null;
    pop.hidden=false;document.body.classList.add("pop-open");body.scrollTop=0;
    pop.querySelector(".xx").focus();
  }
  function close(quiet){
    pop.classList.remove("intro");
    if(pop.hidden&&!cur&&!custom)return;
    if(cur){
      stopMedia(cur);
      cur.classList.remove("in-modal");cur.setAttribute("tabindex","0");cur.setAttribute("role","button");
      var b=cur.querySelector(".vb");if(b)b.hidden=false;
      if(ph&&ph.parentNode){ph.parentNode.insertBefore(cur,ph);ph.remove()}
      cur=null;ph=null;
    }
    if(custom){body.innerHTML="";custom=false}
    pop.hidden=true;document.body.classList.remove("pop-open");
    if(!quiet&&lastFocus&&lastFocus.focus)try{lastFocus.focus({preventScroll:true})}catch(e){}
  }
  window.__openCard=function(i,autoplay){open(document.getElementById("e"+i),autoplay)};
  pop.querySelector(".back").addEventListener("click",function(){close()});
  pop.querySelector(".xx").addEventListener("click",function(){close()});
  pop.addEventListener("click",function(e){if(e.target===pop)close()});
  document.addEventListener("keydown",function(e){if(e.key==="Escape"&&!pop.hidden)close()});

  /* 카드를 짧게: 영상 표시(▶)와 누르면 팝업 */
  document.querySelectorAll(".grid .card").forEach(function(card){
    var h3=card.querySelector("h3"),noph=card.querySelector(".noph"),title=(h3?h3.textContent:noph?noph.textContent:"");
    card.setAttribute("tabindex","0");card.setAttribute("role","button");card.setAttribute("aria-label",title+" 자세히 보기");
    var ph=card.querySelector(".ph");if(ph&&ph.style.aspectRatio)ph.classList.add("txt");
    var vb=card.querySelector(".vids .vbtn,.vids .vlink");
    if(vb){
      var m=vb.textContent.match(/\((\d+분\s*\d+초|\d+분|\d+초)\)/);
      var btn=document.createElement("button");btn.type="button";btn.className="vb";btn.textContent="▶ "+(m?m[1]:"영상");btn.setAttribute("aria-label",title+" 영상 바로 보기");
      var host=ph||noph;if(host){if(getComputedStyle(host).position==="static")host.style.position="relative";host.appendChild(btn)}else{var pt=card.querySelector(".pfh>div");if(pt){btn.classList.add("inline");pt.appendChild(btn)}}
    }
  });
  document.addEventListener("click",function(e){
    var card=e.target.closest(".grid .card");if(!card||card.classList.contains("in-modal"))return;
    var vb=e.target.closest(".vb");
    open(card,!!vb);
  });
  document.addEventListener("keydown",function(e){
    if((e.key==="Enter"||e.key===" ")&&e.target.classList&&e.target.classList.contains("card")&&!e.target.classList.contains("in-modal")){e.preventDefault();open(e.target,false)}
  });

  /* 올해의 자랑 */
  var rail=document.getElementById("prideRail"),ph2="";
  var PR=__PRIDE_JSON__;
  ph2+='<a class="pc" href="pride/" target="_blank" rel="noopener"><span class="pi"><img loading="lazy" src="../beta/pride/img/2026h1_1.jpg" alt="7월 신문 광고"></span><span class="pt"><b>7월 신문 광고</b><small>2026 상반기</small><span>삼다일보·한라일보·제민일보 양면 광고</span><span class="art">전체 명단 보기</span></span></a>';
  PR.forEach(function(p){
    var gi=p[1]?p[1]+"회":"",inner='<span class="pi ph'+(p[2].indexOf("축구부")===0?" team":"")+'"><img loading="lazy" src="../beta/pride/img/p'+("0"+p[5]).slice(-2)+'.jpg" alt="'+esc(p[2])+'"><i class="pbd pbd-'+esc(p[0])+'">'+esc(p[0])+'</i></span><span class="pt"><b>'+esc(p[2])+'</b><small>'+esc(gi)+'</small><span>'+esc(p[3])+'</span>'+(p[4]?'<span class="art">기사 보기</span>':'')+'</span>';
    ph2+=p[4]?'<a class="pc" href="'+esc(p[4])+'" target="_blank" rel="noopener">'+inner+'</a>':'<button type="button" class="pc" data-no="1">'+inner+'</button>';
  });
  ph2+='<a class="pc more" href="pride/" target="_blank" rel="noopener"><b>7월 신문 광고<br>전체 명단 보기 ›</b><span>상반기 자랑스런 일고인 명단</span></a>';
  rail.innerHTML=ph2;
  rail.addEventListener("click",function(e){
    var b=e.target.closest(".pc[data-i]");if(!b)return;
    var i=+b.dataset.i,en=E[i];
    if(en.u&&e.target.closest(".art")){window.open(en.u,"_blank","noopener");return}
    window.__openCard(i,false);
  });

  /* 一脈 행사: 1분이 넘는 영상을 옆으로 넘겨 보기 (한 해 영상 포함) */
  var yb=document.getElementById("repYears"),rg=document.getElementById("repGrid");
  var secOf=function(t){var mi=String(t).replace(/^\d+[부차]\s*/,"").match(/(\d+)분/),se=String(t).replace(/^\d+[부차]\s*/,"").match(/(\d+)초/);return (mi?+mi[1]*60:0)+(se?+se[1]:0)};
  var fmt=function(s){var m=Math.floor(s/60),r=s%60;return m?(m+"분"+(r?" "+r+"초":"")):(r+"초")};
  var dayOf=function(d){var m=String(d).match(/(\d+)\.\s*(\d+)/);return m?(+m[1])*100+(+m[2]):0};
  /* 올릴 영상은 자동으로 고르지 않고, 기범오빠가 정한 것만 아래 목록에 적습니다.
     img = 소식 카드의 사진 이름(E 목록), 날짜 순서대로 적으면 그 순서로 보입니다. */
  var PICK26=["FOOT1","FEST","FOOT3","FOOT4","BAEKHO","ilgoin37b"];
  var list26=[];
  PICK26.forEach(function(k){
    if(k==="FOOT1"){list26.push({t:"2026 一脈 발자취\n① 총동문회 활동",d:"2026 한 해",len:"영상",img:"footstep1",yt:"ous1xpTeyPs",wide:1,txt:"함께 걸어온 한 해, 하나로 이어지는 길"});return}
    if(k==="FOOT3"){list26.push({soon:true,t:"2026 一脈 발자취\n③ 모교와 함께 장학과 나눔",d:"졸업식 이후 업로드 예정",len:"영상 준비 중",img:"footstep3",txt:""});return}
    if(k==="FOOT4"){list26.push({t:"2026 一脈 발자취\n④ 졸업기념과 기수별 행사",d:"2026 한 해",len:"영상",img:"footstep4",yt:"8MR-jNLE3RM",wide:1,txt:"다시 만난 동창들. 졸업 60주년부터 관악산까지"});return}
    if(k==="BAEKHO"){list26.push({t:"백호기, 세대를 잇는 응원",d:"4. 9.~12.",len:"영상",img:"baekho",yt:"_UpxXsDKTFI",txt:"출정식과 OB축구단 격려, 결승 응원까지. 모교 축구부가 백호기 정상에 서기까지 선후배가 한 목소리로 응원했습니다."});return}
    if(k==="FEST"){list26.push({fest:true,t:"2026 一脈 발자취\n② 일고인 축제의 날",d:"5. 17.",len:"영상",img:"footstep2",yt:"0qNOIAB_uYk",wide:1,go:"#festival",txt:"다시, 우리는 일고인. 모교 운동장에서 열린 제45회 일고인 축제의 날"});return}
    var i=E.findIndex(function(e){return e.img===k});if(i<0)return;var e=E[i];
    list26.push({card:i,t:e.t,d:e.d,len:fmt(secOf(e.v[0][1])),img:e.pf||e.img});
  });
  var REP={"2026":list26,"2025":[{t:"2025 一脈 영상집",d:"2025년 1월~12월 · 제작 17회 고종익",poster:"y2025",len:"7분 35초",y25:true}]};
  function showYear(y){
    yb.querySelectorAll("button").forEach(function(b){b.setAttribute("aria-selected",b.dataset.y===y)});
    rg.innerHTML=REP[y].map(function(r,k){
      if(r.soon)return '<button type="button" class="pc fsoon" data-k="'+k+'" aria-disabled="true"><span class="pi wide" style="aspect-ratio:16/9;background:#07131c;display:block;padding:0"><img loading="lazy" style="object-fit:contain" src="../beta/img/'+r.img+'.jpg" alt="'+esc(r.t)+'"><span class="vb soonb" style="pointer-events:none;background:#c0272d;color:#fff;font-weight:800">'+esc(r.len)+'</span></span><span class="pt"><small>'+esc(r.d)+'</small><b class="rt">'+esc(r.t)+'</b></span></button>';
      var im=r.poster?"../beta/vid/"+r.poster+".jpg":"../beta/img/"+r.img+".jpg";
      return '<button type="button" class="pc" data-k="'+k+'"><span class="pi'+(r.wide?' wide':'')+'"><img loading="lazy" src="'+im+'" alt="'+esc(r.t)+'"><span class="vb" style="pointer-events:none">▶ '+esc(r.len)+'</span></span><span class="pt"><small>'+esc(r.d)+'</small><b class="rt">'+esc(r.t)+'</b></span></button>';
    }).join("");
    rg.dataset.y=y;rg.scrollLeft=0;
  }
  Object.keys(REP).sort().reverse().forEach(function(y){
    var b=document.createElement("button");b.type="button";b.dataset.y=y;b.setAttribute("role","tab");b.textContent=y+"년";
    b.addEventListener("click",function(){showYear(y)});yb.appendChild(b);
  });
  showYear("2026");
  rg.addEventListener("click",function(e){
    var b=e.target.closest(".pc");if(!b)return;
    var r=REP[rg.dataset.y][+b.dataset.k];
    if(r.soon)return;
    if(r.card>=0&&r.card!==undefined){window.__openCard(r.card,true);return}
    if(r.y25){document.getElementById("y25b").click();return}
    if(r.yt){
      openHTML('<div class="ytplay" style="display:block"><div class="ytbox" style="position:relative;width:100%;aspect-ratio:16/9;background:#000"><iframe style="position:absolute;inset:0;width:100%;height:100%;border:0" src="https://www.youtube.com/embed/'+r.yt+'?autoplay=1&playsinline=1&rel=0" title="영상" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div></div><div style="padding:16px 18px 28px"><span class="date">'+esc(r.d)+'</span><h3 style="font-size:clamp(22px,4.6vw,28px);margin-top:4px;white-space:pre-line">'+esc(r.t)+'</h3><p style="font-size:18px;margin:12px 0 0">'+esc(r.txt||"")+'</p>'+(r.go?'<p style="margin:16px 0 0"><a class="vbtn" id="goFest" href="'+r.go+'">특집 기사 읽기</a></p>':'')+'</div>');
      var g=document.getElementById("goFest");if(g)g.addEventListener("click",function(){close(true)});
    }
  });

  /* 一脈 역사관 1~6편: 공개 시각(한국시간, at)이 지나면 자동으로 '보기'가 켜집니다. 주소·제목·공개일은 아래 목록에서만 고치면 됩니다 */
  var HIST=[
    {n:1,p:"../beta2/hist/hist1.jpg",t:"교실 한 칸 없이 시작된 전설",at:"2026-12-10T19:00:00+09:00",yt:"QNRVCVTe9-E"},
    {n:2,p:"../beta2/hist/hist2.jpg",t:"광양벌에 울려 퍼진 승리의 메아리",at:"2026-12-14T09:00:00+09:00",yt:"bzDIAgbxjQk"},
    {n:3,p:"../beta2/hist/hist3.jpg",t:"제일정신을 기르는 머나먼 여로, 원보훈련",at:"2026-12-17T09:00:00+09:00",yt:"-PP7YnJ-BCw"},
    {n:4,p:"../beta2/hist/hist4.jpg",t:"가교사에서 노형벌까지, 일고 교사의 변천",at:"2026-12-21T09:00:00+09:00",yt:"apQoVPAWroI"},
    {n:5,p:"../beta2/hist/hist5.jpg",t:"자주·창조·협동, 제일정신의 뿌리",at:"2026-12-24T09:00:00+09:00",yt:"l9H8UbJ6aT4"},
    {n:6,p:"../beta2/hist/hist6.jpg",t:"모교와 함께 걸어온 세월, 一脈 총동문회",at:"2026-12-25T03:00:00+09:00",yt:"R32dRYZMV34"}
  ];
  var hr=document.getElementById("histRail");
  function hOpen(x){return Date.now()>=new Date(x.at).getTime()}
  function hWhen(x){
    var y=+x.at.slice(0,4),m=+x.at.slice(5,7),d=+x.at.slice(8,10),h=+x.at.slice(11,13);
    var w="일월화수목금토".charAt(new Date(Date.UTC(y,m-1,d)).getUTCDay());
    return m+"/"+d+"("+w+") "+(h<12?"오전 ":"오후 ")+(h%12||12)+"시";
  }
  function hDraw(){
    if(!hr)return;
    hr.innerHTML=HIST.map(function(x,k){
      var on=hOpen(x);
      return '<button type="button" class="pc hc'+(on?'':' soon')+'" data-k="'+k+'"'+(on?'':' aria-disabled="true"')+'><span class="pi"><img src="'+x.p+'" alt="일맥역사관 '+x.n+'편 안내 포스터" loading="lazy">'+(on?'<span class="vb" style="pointer-events:none">▶ 보기</span>':'<span class="vb soonb" style="pointer-events:none">'+hWhen(x)+' 공개</span>')+'</span><span class="pt"><small>一脈 역사관'+(on?'':' · 공개 예정')+'</small><b class="rt">'+esc(x.t)+'</b></span></button>';
    }).join("");
  }
  if(hr){
    hDraw();setInterval(hDraw,60000);
    function hPlay(x){
      openHTML('<div class="ytplay" style="display:block"><div class="ytbox" style="position:relative;width:100%;aspect-ratio:16/9;background:#000"><iframe style="position:absolute;inset:0;width:100%;height:100%;border:0" src="https://www.youtube.com/embed/'+x.yt+'?autoplay=1&playsinline=1&rel=0" title="一脈 역사관 '+x.n+'편" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div></div><div style="padding:16px 18px 28px"><span class="date">一脈 역사관 '+x.n+'편 · '+hWhen(x)+' 공개</span><h3 style="font-size:clamp(22px,4.6vw,28px);margin-top:4px">'+esc(x.t)+'</h3><p style="margin:16px 0 0"><a class="vbtn" href="https://youtu.be/'+x.yt+'" target="_blank" rel="noopener">영상이 안 나오면 유튜브에서 보기</a></p></div>');
    }
    hr.addEventListener("click",function(e){
      var b=e.target.closest(".hc");if(!b)return;
      var x=HIST[+b.dataset.k];if(!hOpen(x))return;hPlay(x);
    });
    /* 안내 팝업: 가장 최근에 공개된 편의 포스터를 처음 방문할 때 한 번 보여 줍니다(같은 기기에서는 새 편이 열릴 때까지 다시 안 뜸) */
    var last=null;HIST.forEach(function(x){if(hOpen(x))last=x});
    if(last){
      var seen=0;try{seen=+localStorage.getItem("histSeen")||0}catch(_){}
      if(last.n>seen){
        setTimeout(function(){
          openHTML('<div class="hintro"><img src="'+last.p+'" alt="일맥역사관 '+last.n+'편 안내 포스터"><p class="aiq">※ 포스터 그림은 AI가 만든 이미지입니다.</p><div class="row"><button type="button" class="go" id="hiGo">\u25b6 '+last.n+'편 보기</button></div></div>');
          pop.classList.add("intro");
          try{localStorage.setItem("histSeen",String(last.n))}catch(_){}
          document.getElementById("hiGo").addEventListener("click",function(){hPlay(last)});
        },700);
      }
    }
  }
  /* 옆으로 넘기는 줄: 끝까지 가면 흐림 제거 */
  [].slice.call(document.querySelectorAll(".rail,#menu .wrap")).forEach(function(el){
    var f=function(){el.classList.toggle("at-end",el.scrollLeft+el.clientWidth>=el.scrollWidth-4)};
    el.addEventListener("scroll",f,{passive:true});window.addEventListener("resize",f);setTimeout(f,300);f();
  });
  /* 팝업 안에서 Tab 키가 밖으로 나가지 않게 */
  pop.addEventListener("keydown",function(e){
    if(e.key!=="Tab")return;
    var f=[].slice.call(pop.querySelectorAll('button,a[href],[tabindex="0"]')).filter(function(x){return x.offsetParent!==null&&!x.hidden});
    if(!f.length)return;var a=f[0],z=f[f.length-1];
    if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}
  });
  /* 메뉴: 지금 보는 장에 파란 둥근 표시 (화면 위쪽 30% 선을 지난 마지막 장) */
  var links=[].slice.call(document.querySelectorAll("#menu a[href^='#']"));
  var secs=links.map(function(a){return document.getElementById(a.getAttribute("href").slice(1))});
  var lastOn=null,tick=false;
  function spy(){
    tick=false;var y=window.innerHeight*0.3,cur=0;
    secs.forEach(function(sc,i){if(sc&&sc.getBoundingClientRect().top<=y)cur=i});
    if(window.innerHeight+window.scrollY>=document.documentElement.scrollHeight-4)cur=secs.length-1;
    links.forEach(function(a,i){a.setAttribute("aria-current",i===cur?"true":"false")});
    if(cur!==lastOn){lastOn=cur;var on=links[cur];if(on&&on.parentNode)on.parentNode.scrollTo({left:on.offsetLeft-16,behavior:"smooth"})}
  }
  window.addEventListener("scroll",function(){if(!tick){tick=true;requestAnimationFrame(spy)}},{passive:true});
  window.addEventListener("resize",spy);spy();
})();
</script>
'''
js = js.replace("__PRIDE_JSON__", PRIDE_JSON)
h = h.replace("<!--BETA--><style>#beta-badge", js + "<!--BETA--><style>#beta-badge", 1)


out = ROOT / "_gen" / "beta2"
out.mkdir(parents=True, exist_ok=True)
(out / "index.html").write_text(h.replace('<a href="2025/">2025</a>', "", 1), encoding="utf-8")  # 2025판은 2안(beta2b)에만 있음
print("beta2/index.html", len(h))

# ===== 디자인 2안·3안: 같은 내용에 글씨체 한 가지(프리텐다드)와 새 옷만 입힘 =====
FONT_LINK = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">'
COMMON = r"""
:root{--ff:"Pretendard Variable",Pretendard,"Noto Sans KR",system-ui,sans-serif}
html *{font-family:var(--ff)!important}
body{font-weight:400;letter-spacing:-.01em}
h1,h2,h3,.rail .pc b,.heart-nums b,.nums b,.meet b,.years button,.noph{font-weight:800!important;letter-spacing:-.03em}
.card h3{font-weight:700!important}
.date,.vbtn,.vlink,.vb,.plist-btn,nav#menu a,.mm,.pc small,.rt{font-weight:700}
.rail .pc b,.card:not(.in-modal) h3{line-height:1.35}
.nums b,.meet b,.heart-nums b{font-weight:800!important}
"""
THEMES = {
 "beta2b": ("2안 · 맑은 앱 느낌", r"""
:root{--bg:light-dark(#ffffff,#0b1120);--card:light-dark(#f5f7fb,#121a2d);--line:light-dark(#e6eaf2,#222c42);--soft:light-dark(#5d6678,#a7b2c6)}
.mast{background:var(--bg)!important;color:var(--blue)!important;border-bottom:1px solid var(--line)!important}
.mast b{font-weight:800}.mast span{color:var(--soft);opacity:1}
.mast .mm,.mast button.mm{background:var(--card)!important;color:var(--blue)!important}
nav#menu{border-bottom:1px solid var(--line);box-shadow:none}
nav#menu a{background:transparent;color:var(--soft)}
nav#menu a[aria-current=true]{background:var(--blue);color:#fff}
.hero{margin:14px max(3vw,10px);border-radius:26px;overflow:hidden}
.hero .cap{padding-top:140px}
.band{padding-top:clamp(48px,7vw,88px);padding-bottom:clamp(48px,7vw,88px)}
.sec-h{border-bottom:0;margin-bottom:28px}
.sec-h h2{font-size:clamp(28px,3.6vw,42px)}
.sec-h h2::before{content:"";display:block;width:40px;height:4px;border-radius:2px;background:var(--red);margin-bottom:12px}
.card:not(.in-modal){background:var(--bg);border-radius:20px;box-shadow:0 2px 16px rgba(16,24,40,.09)}
#org .card:not(.in-modal),#class .card:not(.in-modal),#give .card:not(.in-modal){background:var(--bg)}
.cal{background:var(--card)!important;color:var(--ink)!important}
.cal .sub{opacity:1;color:var(--soft)}
.mo{background:var(--bg);border-top:3px solid var(--line);border-radius:12px}
.mo.hot{border-top-color:var(--blue)}
.dot.c-org{box-shadow:inset 0 0 0 1.5px #aab4c8}
.legend{color:var(--ink)}
.nums{background:transparent;border:0;gap:12px}
.nums div{background:var(--card);border-radius:18px;padding:20px 22px}
.rail .pc{border:0;border-radius:20px;box-shadow:0 2px 16px rgba(16,24,40,.1)}
.rail .pc .pi{background:var(--card);padding:0}
.rail .pc .pi img{border-radius:0}
.years button{border-width:1px}
.vbtn{border-radius:999px}
footer{border-top:0}
.mast{border-bottom:1px solid var(--line)}
#pop .sheet{border-radius:26px 26px 0 0}
#heart,#pride,#rep{background:var(--card)!important}
"""),
 "beta2c": ("3안 · 따뜻한 잡지 느낌", r"""
:root{--bg:light-dark(#fbf7f0,#0b1120);--card:light-dark(#f3ece0,#121a2d);--line:light-dark(#e5dac8,#222c42);--ink:light-dark(#1c2230,#e9eef8);--soft:light-dark(#6a6252,#a7b2c6);--blue:light-dark(#173a7a,#6f9bff);--deep:light-dark(#122b5c,#0e1d40)}
.mast{background:var(--bg)!important;color:light-dark(#122b5c,#e9eef8)!important;border-bottom:1px solid var(--line)!important}
.mast span{color:var(--soft);opacity:1}
.mast .mm,.mast button.mm{background:transparent!important;color:light-dark(#122b5c,#e9eef8)!important;border:1.5px solid light-dark(#122b5c,#e9eef8)!important}
nav#menu{background:var(--bg);border-bottom:1px solid var(--line);box-shadow:none}
nav#menu a{background:transparent;color:var(--soft);border-radius:0;padding:0 14px;border-bottom:3px solid transparent}
nav#menu a[aria-current=true]{background:transparent!important;color:light-dark(#122b5c,#e9eef8)!important;border-bottom-color:var(--red)}
.hero img{border-radius:0}
.band{padding-top:clamp(52px,7vw,96px);padding-bottom:clamp(52px,7vw,96px)}
.sec-h{border-bottom:0;margin-bottom:30px}
.sec-h h2{font-size:clamp(30px,4vw,48px);color:light-dark(#122b5c,#e9eef8)}
.sec-h h2::before{content:"";display:block;width:44px;height:4px;background:var(--red);margin-bottom:14px}
.card:not(.in-modal){background:transparent;border-radius:0;overflow:visible;box-shadow:none}
.card:not(.in-modal) .ph,.card:not(.in-modal) .noph{border-radius:16px;overflow:hidden}
.card:not(.in-modal) .bd{padding:12px 2px 6px}
.card:not(.in-modal) .pfh{margin:0}
.card:not(.in-modal) .pf{border-radius:16px}
.card:not(.in-modal) .pfh>div{padding:10px 2px 0}
.cal{background:var(--card)!important;color:var(--ink)!important}
.cal .sub{opacity:1;color:var(--soft)}
.mo{background:var(--bg);border-top:3px solid var(--line);border-radius:0}
.mo.hot{border-top-color:var(--red)}
.dot.c-org{box-shadow:inset 0 0 0 1.5px #b3a68f}
.legend{color:var(--ink)}
.nums{background:transparent;border:0;border-top:2px solid var(--deep);gap:0}
.nums div{background:transparent;border-bottom:1px solid var(--line);padding:16px 4px}
.rail .pc{background:transparent;border:0;border-radius:0}
.rail .pc .pi{background:var(--card);padding:0;border-radius:16px;overflow:hidden}
.rail .pc .pt{padding:12px 2px}
.years button{border-radius:0;border-width:0 0 3px 0;background:transparent;padding:0 6px;color:var(--soft)}
.years button[aria-selected=true]{background:transparent!important;color:light-dark(#122b5c,#e9eef8)!important;border-bottom-color:var(--red)}
.vbtn{border-radius:8px}
.date{letter-spacing:0}
footer{border-top:0}
#pop .sheet{border-radius:22px 22px 0 0}
#heart{background:var(--card)}
#pride,#rep{background:var(--bg)!important}
#rep{border-top:1px solid var(--line)}
"""),
}
for name,(label,css) in THEMES.items():
    t = h.replace("</head>", FONT_LINK + "<style id='theme'>" + COMMON + css + "</style></head>", 1)
    t = t.replace("연습판2<small>검토용</small>", "연습판2<small>" + label + "</small>")
    t = t.replace("<title>2026 一脈 소식지 · 연습판2</title>", "<title>2026 一脈 소식지 · 연습판2 " + label.split(' ')[0] + "</title>")
    if name != "beta2b":
        t = t.replace('<a href="2025/">2025</a>', "", 1)
    d = ROOT / "_gen" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(t, encoding="utf-8")
    print(name + "/index.html", len(t))

import runpy
# (자료실·만만장학금은 이제 본판 파일을 바탕으로 tools/publish-beta.py 가 만듦. build-archive.py 는 더 쓰지 않음)
runpy.run_path(str(ROOT / "tools" / "build-pride.py"))
