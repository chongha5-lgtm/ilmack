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


# 소식지·자랑스런 일고인은 build-beta2.py 가 만든 2안에서, 자료실·만만장학금은 본판 파일(손으로 고친 숫자·사진이 들어 있음)에서 가져온다
import subprocess, sys
for sub in ("", "archive", "manman", "pride"):
    d = B / sub
    d.mkdir(parents=True, exist_ok=True)
    out = d / "index.html"
    if sub in ("archive", "manman"):
        t = (R / sub / "index.html").read_text(encoding="utf-8")
        if sub == "archive":
            t = dues_split(t)
        out.write_text(t, encoding="utf-8")
        subprocess.run([sys.executable, "-I", str(R / "tools/beta-mark.py"), "add", str(out)], check=True)
        t = out.read_text(encoding="utf-8")
    else:
        t = fix((G / sub / "index.html").read_text(encoding="utf-8"))
        for bad in ("../beta", "beta2/", "beta2b/", "beta2c/"):
            assert bad not in t, (sub, bad, t[t.index(bad) - 40: t.index(bad) + 40])
        out.write_text(t, encoding="utf-8")
    print("beta/%s/index.html" % sub, len(t))
