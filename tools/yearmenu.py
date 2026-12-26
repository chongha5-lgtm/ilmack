"""위쪽 연도 메뉴(2027 ▾ 누르면 2027·2026·2025 목록)를 소식지 페이지에 넣는 도우미.
2027 소식지의 메뉴와 같은 모양. 같은 페이지에 여러 번 적용해도 한 번만 들어간다.
사용: import yearmenu; html = yearmenu.apply(html, 2025)   (cur: 이 페이지의 해)
"""
import re

HREF = {  # 이 페이지(해)에서 본 각 해 소식지의 상대 주소
    2027: {2027: "./", 2026: "../", 2025: "../2025/"},
    2026: {2027: "2027/", 2026: "./", 2025: "2025/"},
    2025: {2027: "../2027/", 2026: "../", 2025: "./"},
}

CSS = """<style id="yearmenu">
.mast .wrap{position:relative}.mast .yrs{position:relative;opacity:1;font-size:inherit;display:block;order:-1;align-self:center}
.mast .yrs .yb{display:inline-flex;align-items:center;gap:6px;min-height:36px;padding:6px 14px;border-radius:999px;border:1.5px solid var(--blue);background:var(--card);color:var(--blue);font:800 15px/1 inherit;font-family:inherit;cursor:pointer}
body.fs .mast .yrs .yb{background:#fff;color:#0d2a5c;border-color:#fff}
.mast .yrs .ym{position:absolute;left:0;top:100%;margin-top:6px;z-index:60;min-width:130px;padding:6px;border-radius:14px;background:#fff;box-shadow:0 8px 24px rgba(0,0,0,.28);opacity:1}
.mast .yrs .ym[hidden]{display:none}
.mast .yrs .ym a,body.fs .yrs .ym a{display:flex;justify-content:space-between;gap:14px;min-height:44px;align-items:center;padding:0 16px;border:0;border-radius:10px;background:none;color:#0d2a5c!important;font-weight:800;font-size:16px;text-decoration:none}
.mast .yrs .ym a[aria-current=page]::after{content:"✓"}
.mast .yrs .ym a:hover{background:#eef2fb}
@media(max-width:700px){.mast .mmg{overflow:visible;flex-wrap:wrap;width:100%}}
</style>
"""
JS = """<script id="yearmenu-js">(function(){var b=document.getElementById("yb"),m=document.getElementById("ym");if(!b||!m)return;function c(){m.hidden=true;b.setAttribute("aria-expanded","false");b.lastElementChild.textContent="▾"}b.addEventListener("click",function(e){e.stopPropagation();var o=m.hidden;m.hidden=!o;b.setAttribute("aria-expanded",String(o));b.lastElementChild.textContent=o?"▴":"▾"});document.addEventListener("click",function(e){if(!m.contains(e.target))c()});document.addEventListener("keydown",function(e){if(e.key==="Escape")c()})})();</script>
"""


def markup(cur):
    h = HREF[cur]
    links = "".join('<a href="%s"%s>%d</a>' % (h[y], ' aria-current="page"' if y == cur else "", y) for y in (2027, 2026, 2025))
    return ('<span class="yrs" role="navigation" aria-label="연도 고르기"><button type="button" class="yb" aria-haspopup="true" aria-expanded="false" id="yb">'
            '%d <i aria-hidden="true">▾</i></button><span class="ym" id="ym" hidden>%s</span></span>' % (cur, links))


def apply(html, cur):
    html = re.sub(r'<style id="yearmenu">.*?</style>\n?', "", html, flags=re.S)
    html = re.sub(r'<script id="yearmenu-js">.*?</script>\n?', "", html, flags=re.S)
    m = re.search(r'<(span|div) class="yrs"', html)
    old25 = '<button type="button" class="mm" id="y25b" data-f="y2025">2025년 자취 ›</button>'
    if m:
        i = m.start()
        if 'id="yb"' in html[i:i + 400]:           # 이미 목록형: 닫는 </span></span> 까지
            j = html.index("</span></span>", i) + len("</span></span>")
        else:                                       # 예전 알약 단추형
            j = html.index("</%s>" % m.group(1), i) + len("</%s>" % m.group(1))
        html = html[:i] + markup(cur) + html[j:]
    elif old25 in html:                             # 본판 2026: 2025 자취 단추 자리에
        html = html.replace(old25, markup(cur) + '<button type="button" id="y25b" data-f="y2025" hidden></button>', 1)
    else:
        raise SystemExit("연도 메뉴를 넣을 자리를 찾지 못함")
    html = html.replace("</head>", CSS + "</head>", 1)
    html = html.replace("</body>", JS + "</body>", 1)
    return html


if __name__ == "__main__":
    import sys
    p, cur = sys.argv[1], int(sys.argv[2])
    t = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(apply(t, cur))
