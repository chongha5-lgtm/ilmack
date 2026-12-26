# 연습판 2025 소식지(beta/2025)를 본판(2025/)에 반영한다. "본판 반영"이라고 할 때만 실행.
# 사용: python3 -I tools/build-2025.py && python3 -I tools/publish-2025.py
# 본판 2026(루트)·자료실·자랑스런 일고인은 건드리지 않는다. 이전 내용은 git 기록에 남아 있다.
import re, pathlib, shutil
R = pathlib.Path(__file__).resolve().parent.parent
h = (R / "beta/2025/index.html").read_text(encoding="utf-8")
h = re.sub(r"<!--BETA-->.*?<!--/BETA-->", "", h, flags=re.S)          # 연습판 표시·검색 제외·방문 통계 단추
h = h.replace('<style id="beta2-css">', '<style id="menu-css">').replace("/* ===== 연습판2: ", "/* ===== ")
h = h.replace('href="../archive/2025/"', 'href="../archive/"')           # 본판 자료실 주소
h = h.replace("/ilmack/beta/2025/", "/ilmack/2025/")                     # 카톡 미리보기 그림
h = h.replace('<meta property="og:image"', '<meta property="og:url" content="https://chongha5-lgtm.github.io/ilmack/2025/">\n<meta property="og:image"', 1)
h = h.replace("<head>", '<head><script src="/ilmack/2027/stats.js?v=1"></script>', 1)   # 다른 본판 쪽과 같은 방문 통계
for bad in ("beta", "연습판", "matjip", "goatcounter.com/\""):
    if bad in h:
        raise SystemExit("본판에 나가면 안 되는 말이 남음: %s %s" % (bad, [h[max(0, k.start()-30):k.end()+30] for k in re.finditer(re.escape(bad), h)][:3]))
out = R / "2025"
(out / "img").mkdir(parents=True, exist_ok=True)
shutil.copytree(R / "beta/2025/img", out / "img", dirs_exist_ok=True)
(out / "index.html").write_text(h, encoding="utf-8")
print("2025/index.html", len(h))
