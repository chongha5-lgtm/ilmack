#!/usr/bin/env python3
"""연습판(beta/) 만들기: build-beta2.py 가 만든 2안(_gen/beta2b/)을 beta/ 로 옮깁니다.
연습판 주소 하나(/ilmack/beta/)만 씁니다. 화면은 본판과 같은 2안입니다.
사용: python3 -I tools/build-beta2.py && python3 -I tools/publish-beta.py && python3 -I tools/build-2025.py
"""
import pathlib, re

R = pathlib.Path(__file__).resolve().parent.parent
G = R / "_gen" / "beta2b"
B = R / "beta"

BADGE_TITLE = "연습판입니다. 확인 후 본판 반영하면 본판 주소에 올라갑니다."


def fix(h):
    h = h.replace("../beta2/hist/", "hist/").replace("../beta/", "")
    h = h.replace("../../beta2b/", "../")
    h = re.sub(r'<base href="[^"]*">', "", h)
    h = re.sub(r"<title>([^<]*?) · 연습판2( 2안)?</title>", r"<title>\1</title>", h)
    h = re.sub(r'(id="beta-badge" title=")[^"]*(">)연습판2?<small>[^<]*</small>', r"\g<1>" + BADGE_TITLE + r"\g<2>연습판<small>검토용</small>", h)
    return h


def dues_split(h):
    """연회비는 만만장학금과 성격이 달라 자료실 메뉴에서 따로 둔다 (소식지 · 졸업생 수 · 역대 회장 · 연회비 · 만만장학금)"""
    if 'id="dues"' in h:
        return h
    m = re.search(r'<section class="sec2">.*?</section>\n?', h, re.S)
    assert m, "연회비 칸을 찾지 못함"
    h = h.replace(m.group(0), "", 1)
    body = m.group(0).replace('<section class="sec2">', "<div>", 1).rsplit("</section>", 1)[0]
    body = body.replace("<h2>2026년 연회비", '<h2 style="font-size:21px">2026년 연회비', 1)
    dues = '<section id="dues" style="padding-top:26px">\n<h2 class="part">연회비</h2>\n' + body + "</div>\n</section>\n\n"
    k = '<h2 class="part" id="manman"'
    assert k in h
    h = h.replace(k, dues + k, 1)
    a = '<a href="#pres">역대 회장</a><a href="#manman">만만장학금</a>'
    assert a in h
    return h.replace(a, '<a href="#pres">역대 회장</a><a href="#dues">연회비</a><a href="#manman">만만장학금</a>', 1)


YEAR_CSS = (".yrbar{display:flex;gap:10px;margin:18px 0 6px}.yrbar a{font:inherit;font-size:18px;font-weight:800;padding:10px 22px;border-radius:999px;"
            "border:2px solid var(--blue);background:#fff;color:var(--blue);text-decoration:none;min-height:44px;display:inline-flex;align-items:center}"
            ".yrbar a[aria-current=page]{background:var(--blue);color:#fff}.yrbar a:focus-visible{outline:3px solid var(--gold);outline-offset:2px}"
            ".pend{background:var(--card);border-radius:14px;padding:18px 20px;margin:14px 0;color:var(--soft)}")


def year_bar(cur):
    a26 = '<a href="%s"%s>2026년</a>' % ("./" if cur == 2026 else "../", ' aria-current="page"' if cur == 2026 else "")
    a25 = '<a href="%s"%s>2025년</a>' % ("2025/" if cur == 2026 else "./", ' aria-current="page"' if cur == 2025 else "")
    return '<div class="yrbar" role="navigation" aria-label="연도 고르기">' + a26 + a25 + "</div>\n"


def need(h, a, b, count=1):
    assert a in h, "찾지 못함: " + a[:60]
    return h.replace(a, b, count)


def archive_2026(h):
    h = h.replace("</style>\n</head>", YEAR_CSS + "</style>\n</head>", 1) if "</style>\n</head>" in h else need(h, "</head>", "<style>" + YEAR_CSS + "</style></head>")
    h = need(h, "졸업생 수, 역대 회장, 만만장학금까지.", "졸업생 수, 역대 회장, 연회비, 만만장학금까지.")
    return need(h, '<main class="wrap">\n', '<main class="wrap">\n' + year_bar(2026))


def archive_2025(h):
    """2025년 자료실: 2026 자료가 섞이지 않게, 확실한 2025년 숫자만 보여 주고 나머지는 '정리 중'으로 둔다.
    (자세한 2025 연회비·만만장학금 자료가 오면 이 함수의 문구·숫자만 바꾸면 된다)"""
    import re as _re
    h = archive_2026(h)
    h = need(h, '<a href="#dues">연회비</a>', '<a href="#dues">연회비</a>')
    h = need(h, '<main class="wrap">\n' + year_bar(2026), '<main class="wrap">\n' + year_bar(2025))
    h = need(h, '<a class="back" href="../">← 소식지</a>', '<a class="back" href="../../2025/">← 2025 소식지</a>')
    h = need(h, "<title>총동문회 자료실 ·", "<title>총동문회 자료실 2025 ·")
    # 졸업생 수: 69회는 2026년 1월 졸업이라 뺀다
    g = _re.search(r"const G=\[([^\]]*)\];", h)
    vals = [int(x) for x in g.group(1).split(",")]
    assert len(vals) == 69 and sum(vals) == 25668
    h = h.replace(g.group(0), "const G=[" + ", ".join(map(str, vals[:68])) + "];", 1)
    tot, last = sum(vals[:68]), vals[67]
    h = need(h, "1회부터 69회까지", "1회부터 68회까지")
    h = need(h, '<div class="v">25,668<small>명</small></div><div class="s">1회(1958)~69회(2026)</div>', '<div class="v">{:,}<small>명</small></div><div class="s">1회(1958)~68회(2025)</div>'.format(tot))
    h = need(h, '<div class="l">올해 졸업</div><div class="v">381<small>명</small></div><div class="s">69회, 2026년</div>', '<div class="l">2025년 졸업</div><div class="v">%d<small>명</small></div><div class="s">68회, 2025년</div>' % last)
    h = need(h, "(합계 25,668명)", "(1~68회 합계 {:,}명)".format(tot))
    h = need(h, "표로 보기 (69개 기수)", "표로 보기 (68개 기수)")
    # 역대 회장: 2025년의 '현재'는 제31대
    h = need(h, "현재 제32대 회장님부터", "제31대 회장님부터")
    h = _re.sub(r'<li class="pc2 cur">.*?</li>\n?', "", h, count=1, flags=_re.S)
    m = _re.search(r'<li class="pc2">(<span class="av"><img[^>]*p31\.jpg[^>]*></span><b>31대</b><span>강지윤</span>)</li>', h)
    assert m, "31대 회장 칸을 찾지 못함"
    h = h.replace(m.group(0), '<li class="pc2 cur">' + m.group(1) + "<em>현재 회장</em></li>", 1)
    # 연회비: 2025년은 연간 합계만
    h = need(h, "<h2 style=\"font-size:21px\">2026년 연회비(3만 원) 납부 현황</h2>", "<h2 style=\"font-size:21px\">2025년 연회비(3만 원) 납부 현황</h2>")
    h = need(h, "2026년 1월 1일부터 11월 30일까지, 평생회비는 제외한 숫자입니다.", "2025년 한 해 연회비 합계입니다(자료실의 년도별 납부금 현황). 평생회비는 제외한 숫자입니다.")
    h = need(h, '<div class="l">올해 납부 동문</div><div class="v">231<small>명</small></div><div class="s">11월 30일 기준</div>', '<div class="l">2025년 납부 동문</div><div class="v">292<small>명</small></div><div class="s">한 해 합계</div>')
    h = need(h, '<div class="l">올해 납부액(계산)</div><div class="v">693<small>만원</small></div><div class="s">231명 × 3만 원</div>', '<div class="l">2025년 납부액</div><div class="v">893<small>만원</small></div><div class="s">년도별 납부금 현황 기준</div>')
    h = need(h, " <small style=\"font-size:15px;font-weight:400;color:var(--soft)\">(옅은 막대 2026은 11월 30일까지)</small>", "")
    h = need(h, ',["2026",693,"231명",1]]', "]")
    a = '<h2 style="margin-top:26px;font-size:21px">올해 연회비, 기수대별</h2>'
    b = '<p class="note">2023~2025년은 자료실의 년도별 납부금 현황입니다.'
    i, j = h.index(a), h.index(b)
    h = h[:i] + '<div hidden>' + h[i:j] + '</div>\n<div class="pend">2025년 기수대별 연회비 자료는 정리 중입니다.</div>\n' + h[j:]
    h = need(h, "2023~2025년은 자료실의 년도별 납부금 현황입니다. 올해 납부액은 인원에 3만 원을 곱한 계산값입니다.", "2023~2025년은 자료실의 년도별 납부금 현황입니다.")
    # 만만장학금: 2025년은 연간 합계(해마다 그래프)만
    h = need(h, '<button type="button" class="tblgo">표로 보기</button>', "")
    h = need(h, "만만장학금은 해마다 새로 시작합니다. 연도를 눌러 지난해 자료도 볼 수 있습니다.", "2025년 한 해 합계입니다. 달마다·기수별 자세한 자료는 정리 중입니다.")
    h = _re.sub(r'<div class="ytabs".*?</div>\n', "", h, count=1, flags=_re.S)
    a = "<section>\n<h2>한눈에 보기</h2>"
    i = h.index(a)
    j = h.index('<details id="tblbox">')
    glance = ('<section>\n<h2>한눈에 보기</h2>\n<p class="lead">2025년 한 해 합계 (총동문회 자료실)</p>\n<div class="tiles">\n'
              ' <div class="tile"><div class="l">2025년 참여 동문</div><div class="v">870<small>명</small></div><div class="s">한 해 합계</div></div>\n'
              ' <div class="tile"><div class="l">2025년 모금액</div><div class="v">1,500<small>만원</small></div><div class="s">한 해 합계</div></div>\n'
              ' <div class="tile"><div class="l">2022~2025 누적 기부</div><div class="v">4,920<small>만원</small></div><div class="s">4년 합계 2,983명</div></div>\n</div>\n</section>\n\n')
    h = h[:i] + glance + h[j:]
    a = '<details id="tblbox">'
    b = "<section>\n<h2>해마다 얼마나 모였을까</h2>"
    i, j = h.index(a), h.index(b)
    h = h[:i] + '<div hidden>' + h[i:j] + '</div>\n<div class="pend">달마다·금액대별·기수별 2025년 자료는 정리 중입니다.</div>\n\n' + h[j:]
    h = need(h, " 옅은 막대(2026)는 11월 30일까지입니다.", "")
    h, _n = _re.subn(r',\["2026",\d+,"\d+명",1\]\],"만",true\)', '],"만",true)', h, count=1)  # 2026 막대(숫자가 바뀌어도 동작)
    assert _n == 1, "2026 막대를 찾지 못함"
    c = _re.search(r'<div class="callout l2">2022~2025년.*?</div>', h, _re.S)
    h = h.replace(c.group(0), '<div class="callout l2">2022~2025년 <b>4년 합계 2,983명 · 4,920만 원</b>입니다.</div>', 1)
    h = _re.sub(r'<p class="note">올해 금액에는 지난해 이월액.*?</p>\n?', "", h, count=1, flags=_re.S)
    a = "<section>\n<h2>어느 기수가 많이 참여했을까</h2>"
    b = '</div>\n<div id="mm2027"'
    i, j = h.index(a), h.index(b)
    h = h[:i] + '<div hidden>' + h[i:j] + '</div>\n' + h[j:]
    h = _re.sub(r"자료: 2026 제32대 총동문회 임원방.*?올해 전체 금액입니다\.<br>", "자료: 총동문회 자료실 년도별 납부금·만만장학금 현황(2025년은 한 해 합계).<br>", h, count=1, flags=_re.S)
    h = need(h, "(제32대)", "(제31대)")
    return h


# 소식지·자랑스런 일고인은 build-beta2.py 가 만든 2안에서, 자료실·만만장학금은 본판 파일(손으로 고친 숫자·사진이 들어 있음)에서 가져온다
import subprocess, sys
import importlib.util as _iu
_sp = _iu.spec_from_file_location("add_lifetime", R / "tools/add-lifetime.py")
_m = _iu.module_from_spec(_sp); _sp.loader.exec_module(_m)
_lifetime = _m.add_lifetime
_sp2 = _iu.spec_from_file_location("add_fund", R / "tools/add-fund.py")
_m2 = _iu.module_from_spec(_sp2); _sp2.loader.exec_module(_m2)
_fund = _m2.add_fund
for sub in ("", "archive", "manman", "pride"):
    d = B / sub
    d.mkdir(parents=True, exist_ok=True)
    out = d / "index.html"
    if sub in ("archive", "manman"):
        t = (R / sub / "index.html").read_text(encoding="utf-8")
        if sub == "archive":
            t = dues_split(t)
            t25 = archive_2025(t).replace('src="../img/', 'src="../../img/')
            t = archive_2026(t)
            t = _lifetime(t)  # 평생회비 칸은 2026 자료실에만
            t = _fund(t)      # 건립기금 현황 칸(연습판 먼저)
            o25 = d / "2025" / "index.html"
            o25.parent.mkdir(exist_ok=True)
            o25.write_text(t25, encoding="utf-8")
            subprocess.run([sys.executable, "-I", str(R / "tools/beta-mark.py"), "add", str(o25)], check=True)
        out.write_text(t, encoding="utf-8")
        subprocess.run([sys.executable, "-I", str(R / "tools/beta-mark.py"), "add", str(out)], check=True)
        t = out.read_text(encoding="utf-8")
    else:
        t = fix((G / sub / "index.html").read_text(encoding="utf-8"))
        for bad in ("../beta", "beta2/", "beta2b/", "beta2c/"):
            assert bad not in t, (sub, bad, t[t.index(bad) - 40: t.index(bad) + 40])
        t = t.replace("</head>", (R / "tools/modal-fit.css").read_text(encoding="utf-8") + "</head>", 1)
        out.write_text(t, encoding="utf-8")
        subprocess.run([sys.executable, "-I", str(R / "tools/beta-mark.py"), "add", str(out)], check=True)  # 연습판 표시 + 📊 방문 통계 버튼(연습판 전용)
        t = out.read_text(encoding="utf-8")
    print("beta/%s/index.html" % sub, len(t))
