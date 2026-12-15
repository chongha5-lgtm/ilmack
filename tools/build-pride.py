# 자랑스런 일고인 페이지(beta/pride)를 소식지와 같은 글씨체(Pretendard)로 맞춘 판을 만든다.
#  - 연습판2: beta2/ beta2b/ beta2c/ 의 pride/ (사진은 beta/pride/img 를 <base> 로 그대로 사용)
#  - 본판 루트 pride/index.html 은 tools/publish-honpan.py 가 이 결과를 가져가 만든다.
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / "src/pride/index.html").read_text(encoding="utf-8")

FONT_LINK = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">'
FONT_CSS = ('<style id="theme">:root{--ff:"Pretendard Variable",Pretendard,"Noto Sans KR",system-ui,sans-serif}'
            'html *{font-family:var(--ff)!important}h1,h2,.mast b,.h .nm{font-weight:800!important;letter-spacing:-.03em}</style>')

def themed(h):
    h = re.sub(r'<link href="https://fonts\.googleapis\.com/css2[^>]*>', '', h)
    h = h.replace('<link rel="preconnect" href="https://fonts.googleapis.com">', '').replace('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>', '')
    assert "</head>" in h
    return h.replace("</head>", FONT_LINK + FONT_CSS + "</head>", 1)

base = themed(src)
for name in ("beta2", "beta2b", "beta2c"):
    t = base.replace("<head>", '<head><base href="../../beta/pride/">', 1)
    t = t.replace('href="../"', 'href="../../%s/"' % name, 1)
    d = ROOT / "_gen" / name / "pride"
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(t, encoding="utf-8")
    print(name + "/pride/index.html", len(t))
