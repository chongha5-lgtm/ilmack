"""베타 표시 도우미 (tools/update.sh, tools/publish.sh 가 사용)

  build SRC INJECT OUT : 원본 index.html 에 유튜브 인라인 재생 스크립트를 넣어 OUT 으로 저장
  add FILE             : "베타" 배지 + 검색 제외 + 하위 페이지 링크를 베타 안으로
  strip FILE           : add 로 넣은 것을 모두 되돌림 (공개 반영 때)
"""
import re
import sys

SITE = "https://chongha5-lgtm.github.io/ilmack/"
START, END = "<!--BETA-->", "<!--/BETA-->"
# 2027 연도 단추: 연습판에만 보이게 감싼 구간. 2027 본판을 열 때 Y27_OPEN = True 로 바꾸면 본판에도 남음
Y27_START, Y27_END = "<!--Y27-->", "<!--/Y27-->"
Y27_OPEN = False
LINK_MARK = 'data-beta-link="1" '

HEAD = START + '<meta name="robots" content="noindex,nofollow">' + END
BADGE = START + """<style>#beta-badge{position:fixed;bottom:12px;left:12px;z-index:99999;background:#d62828;color:#fff;font:700 12px/1 'Noto Sans KR',sans-serif;padding:6px 9px;border-radius:999px;box-shadow:0 2px 8px rgba(0,0,0,.25);opacity:.92;pointer-events:auto;cursor:default}#beta-badge small{font-weight:500;opacity:.85;margin-left:4px}@media print{#beta-badge{display:none}}</style>
<span id="beta-badge" title="연습판입니다. 확인 후 본판 반영하면 본판 주소에 올라갑니다.">연습판<small>검토용</small></span><a id="gc-admin" href="https://ilmack38.goatcounter.com/" target="_blank" rel="noopener" title="본판 방문 통계 (로그인 필요, 연습판에서만 보임)" style="position:fixed;left:12px;bottom:46px;z-index:99999;background:#1d3557;color:#fff;font:700 13px/1 'Noto Sans KR',sans-serif;padding:8px 12px;border-radius:999px;box-shadow:0 2px 8px rgba(0,0,0,.3);text-decoration:none">📊 방문 통계</a>""" + END

SUB = ("manman", "pride", "shopmap", "matjip")


def read(p):
    return open(p, encoding="utf-8").read()


def write(p, h):
    open(p, "w", encoding="utf-8").write(h)


def strip(h, y27=True):
    if y27 and not Y27_OPEN:
        h = re.sub(re.escape(Y27_START) + ".*?" + re.escape(Y27_END), "", h, flags=re.S)
    h = re.sub(re.escape(START) + ".*?" + re.escape(END), "", h, flags=re.S)
    # 베타용으로 바꾼 링크를 공개 주소로 되돌림
    h = re.sub(LINK_MARK + r'href="(?:\.\./)?(' + "|".join(SUB) + r')/"',
               lambda m: 'href="' + SITE + m.group(1) + '/"', h)
    return h


def add(h, is_sub):
    h = strip(h, y27=False)
    h = re.sub(r"(<head[^>]*>)", lambda m: m.group(1) + HEAD, h, count=1)
    i = h.rfind("</body>")
    h = h[:i] + BADGE + h[i:] if i >= 0 else h + BADGE
    pre = "../" if is_sub else ""
    h = re.sub(r'href="' + re.escape(SITE) + "(" + "|".join(SUB) + ')/"',
               lambda m: LINK_MARK + 'href="' + pre + m.group(1) + '/"', h)
    return h


def main():
    cmd = sys.argv[1]
    if cmd == "build":
        src, inj, out = sys.argv[2:5]
        h, s = read(src), read(inj)
        i = h.rfind("</body>")
        write(out, h[:i] + s + h[i:] if i >= 0 else h + s)
    elif cmd == "add":
        p = sys.argv[2]
        write(p, add(read(p), "/" in p.replace("\\", "/")))
    elif cmd == "strip":
        p = sys.argv[2]
        write(p, strip(read(p)))
    else:
        sys.exit("unknown command: " + cmd)


if __name__ == "__main__":
    main()
