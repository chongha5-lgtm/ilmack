# 연습판(beta/)을 본판(루트)에 반영한다. 맛집은 제외, 방문 통계는 본판 것을 유지. "본판 반영"이라고 할 때만 실행.
# 사용: python3 -I tools/build-beta2.py && python3 -I tools/publish-beta.py && python3 -I tools/build-2025.py && python3 -I tools/publish-honpan.py
# 이전 본판 내용은 git 기록에 남아 있다.
import re, pathlib, shutil
R = pathlib.Path(__file__).resolve().parent.parent
_o = R / "2026" / "index.html"   # 2027 전환 뒤에는 2026 소식지가 2026/ 에 있음
old = (_o if _o.exists() else R / "index.html").read_text(encoding="utf-8")   # 지금 본판에서 방문 통계 블록을 가져옴
m = re.search(r"<!--STATS-->.*?<!--/STATS-->", old, re.S)
assert m, "방문 통계 블록을 찾지 못함"
stats = m.group(0)

def honpan(h, title, with_stats):
    h = re.sub(r'<!--BETA--><meta name="robots"[^>]*><!--/BETA-->', "", h)
    h = h.replace("../beta2/hist/", "hist/").replace("../beta/", "")
    h = h.replace(' data-beta-link="1"', "").replace("/* ===== 연습판2: ", "/* ===== ")
    h = re.sub(r'<a class="mm"[^>]*href="matjip/"[^>]*>[^<]*</a>', "", h)       # 맛집 지도 제외
    h = re.sub(r'<a class="mm hw"[^>]*href="histwork/"[^>]*>[^<]*</a>', "", h)  # 일맥역사관(작업중) 제외
    h = re.sub(r"<title>[^<]*</title>", "<title>%s</title>" % title, h, count=1)
    i = h.index("<!--BETA--><style>#beta-badge")
    j = h.index("<!--/BETA-->", i) + len("<!--/BETA-->")
    h = h[:i] + (stats + "\n" if with_stats else "") + h[j:]
    return h

idx = honpan((R / "beta/index.html").read_text(encoding="utf-8"), "2026 一脈 소식지", True)
arc = honpan((R / "beta/archive/index.html").read_text(encoding="utf-8"), "총동문회 자료실 · 제주제일고등학교 총동문회", False)
for bad in ("matjip", "beta", "연습판"):
    for name, t in (("index", idx), ("archive", arc)):
        if bad in t:
            print("경고:", name, "에 '%s' 남음:" % bad, [t[max(0, k.start()-30):k.end()+30] for k in re.finditer(bad, t)][:3])
mmp = honpan((R / "beta/manman/index.html").read_text(encoding="utf-8"), "만만장학금 · 제주제일고등학교 총동문회", False)
for bad in ("matjip", "beta", "연습판"):
    if bad in mmp:
        print("경고: manman 에 '%s' 남음" % bad)
(R / "manman").mkdir(exist_ok=True)
(R / "manman/index.html").write_text(mmp, encoding="utf-8")
pr = (R / "beta/pride/index.html").read_text(encoding="utf-8")
pr = re.sub(r'<!--BETA-->.*?<!--/BETA-->', '', pr, flags=re.S)
pr = pr.replace('<base href="../../beta/pride/">', '').replace('href="../../beta2b/"', 'href="../"')
for bad in ("beta", "연습판"):
    if bad in pr:
        print("경고: pride 에 '%s' 남음" % bad)
(R / "pride").mkdir(exist_ok=True)
(R / "pride/index.html").write_text(pr, encoding="utf-8")
shutil.copy(R / "beta/img/footstep1.jpg", R / "img/footstep1.jpg")
shutil.copy(R / "beta/img/footstep2.jpg", R / "img/footstep2.jpg")
shutil.copy(R / "beta/img/footstep4.jpg", R / "img/footstep4.jpg")
shutil.copy(R / "beta/img/footstep3.jpg", R / "img/footstep3.jpg")
(R / "index.html").write_text(idx, encoding="utf-8")   # 바로 아래 switch2026.py 가 2026/ 로 옮기고 첫 주소는 2027 안내로 바꿈
(R / "archive").mkdir(exist_ok=True)
(R / "archive/index.html").write_text(arc, encoding="utf-8")
shutil.copytree(R / "beta/hist", R / "hist", dirs_exist_ok=True)
import subprocess, sys
subprocess.run([sys.executable, "-I", str(R / "tools/build-2025.py"), "--honpan"], check=True)   # 2025판도 본판에 함께
print("index.html", len(idx), "archive/index.html", len(arc))
subprocess.run([sys.executable, "-I", str(R / "tools/switch2026.py"), str(R)], check=True)   # 첫 주소를 2027로 보내고 2026 링크 정리
