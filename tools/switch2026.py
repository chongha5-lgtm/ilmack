#!/usr/bin/env python3
"""본판 첫 주소(…/ilmack/)를 2027로 바꾼 뒤(2027-01-01 전환)의 링크 정리. 여러 번 실행해도 같은 결과(멱등).
- 첫 주소에 2026 소식지가 있으면 2026/index.html 로 옮기고(<base href="../">로 사진·영상 주소는 그대로 둠), 첫 주소는 2027로 보내는 안내 화면으로 바꾼다.
- 2026 안내/카톡 링크(s/…), 2025·2027·자랑스런 일고인·영상 보기의 '2026' 링크를 2026/ 로 돌린다.
사용: python3 -I tools/switch2026.py [저장소 폴더]   (publish-honpan.py, make_main_2027.py 끝에서도 자동 실행)
연습판(beta/)은 건드리지 않는다: 연습판 첫 주소는 계속 2026 연습판."""
import re, sys, pathlib

R = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent).resolve()
SITE = "https://chongha5-lgtm.github.io/ilmack"

ANCHOR_FIX = ('<script>document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest(\'a[href^="#"]\');'
              'if(!a||e.defaultPrevented)return;var id=a.getAttribute("href").slice(1);if(!id)return;e.preventDefault();'
              'var t=document.getElementById(decodeURIComponent(id));if(t){t.scrollIntoView();try{history.replaceState(null,"",location.pathname+location.search+"#"+id)}catch(x){}}});</script>')


def as2026(h):
    """첫 주소에 있던 2026 소식지 -> 2026/ 폴더용."""
    if '<base href="../">' in h:
        return h
    assert "<!--STATS-->" in h, "2026 소식지가 아님"
    h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="../">' + ANCHOR_FIX, 1)
    h = h.replace('<meta property="og:url" content="%s/">' % SITE, '<meta property="og:url" content="%s/2026/">' % SITE, 1)
    h = h.replace('<a href="./" aria-current="page">2026</a>', '<a href="2026/" aria-current="page">2026</a>', 1)
    old = 'new URL("s/"+encodeURIComponent(e.id)+"/",location.href)'
    assert old in h
    h = h.replace(old, 'new URL("../s/"+encodeURIComponent(e.id)+"/",location.href)', 1)
    return h


def og(h, key):
    m = re.search(r'<meta property="%s" content="([^"]*)">' % key, h)
    return m.group(1) if m else ""


def root_redirect(m27):
    t, d, img = og(m27, "og:title"), og(m27, "og:description"), og(m27, "og:image")
    return '''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@@T@@</title><meta name="description" content="@@D@@">
<meta property="og:type" content="website">
<meta property="og:site_name" content="제주제일고 총동문회 一脈">
<meta property="og:title" content="@@T@@">
<meta property="og:description" content="@@D@@">
<meta property="og:image" content="@@I@@">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="@@S@@/">
<meta name="twitter:card" content="summary_large_image">
<noscript><meta http-equiv="refresh" content="0;url=2027/"></noscript>
<script>
/* 첫 주소: 2026 카드 링크(?e=)는 2026 소식지로, 나머지는 2027 소식지로 보낸다. 주소 뒤 ?와 #는 그대로 넘긴다. */
(function(){var q=location.search||"",h=location.hash||"";var to=/[?&]e=/.test(q)?"2026/":"2027/";location.replace(to+q+h)})();
</script>
</head>
<body style="font-family:sans-serif;padding:24px"><p><a href="2027/">2027 一脈 소식지 보기</a> · <a href="2026/">2026 一脈 소식지 보기</a></p></body>
</html>
'''.replace('@@T@@', t).replace('@@D@@', d).replace('@@I@@', img).replace('@@S@@', SITE)


def sub_file(path, pairs):
    p = R / path
    if not p.exists():
        return
    s = p.read_text(encoding="utf-8")
    n = s
    for a, b in pairs:
        n = n.replace(a, b)
    if n != s:
        p.write_text(n, encoding="utf-8")
        print("고침:", path)


def main():
    idx = R / "index.html"
    cur = idx.read_text(encoding="utf-8")
    m27 = (R / "2027" / "index.html").read_text(encoding="utf-8")
    if "<!--STATS-->" in cur:  # 아직 2026 소식지가 첫 주소에 있음 -> 옮긴다
        (R / "2026").mkdir(exist_ok=True)
        (R / "2026" / "index.html").write_text(as2026(cur), encoding="utf-8")
        idx.write_text(root_redirect(m27), encoding="utf-8")
        print("2026/index.html 만들고 첫 주소는 2027 안내로 바꿈")
    else:
        # 첫 주소는 이미 안내 화면: 2027 미리보기 정보만 최신으로
        idx.write_text(root_redirect(m27), encoding="utf-8")
    # 2026 소식지로 돌아가는 링크들
    sub_file("2025/index.html", [('<a href="../">2026</a>', '<a href="../2026/">2026</a>')])
    sub_file("2027/index.html", [('<a href="../">2026</a>', '<a href="../2026/">2026</a>'),
                                 ('<a href="../" style="display:inline-flex', '<a href="../2026/" style="display:inline-flex')])
    sub_file("pride/index.html", [('<a href="../">‹ 2026 一脈 소식으로</a>', '<a href="../2026/">‹ 2026 一脈 소식으로</a>')])
    sub_file("watch.html", [('<a href="./">← 소식지로 돌아가기</a>', '<a href="2026/">← 소식지로 돌아가기</a>')])
    for d in sorted((R / "s").glob("*/index.html")):
        s = d.read_text(encoding="utf-8")
        n = re.sub(r"\.\./\.\./\?e=", "../../2026/?e=", s)
        if n != s:
            d.write_text(n, encoding="utf-8")
            print("고침:", d.relative_to(R))


if __name__ == "__main__":
    main()
