#!/usr/bin/env python3
"""2025 一脈 소식지를 본판(루트 index.html)과 같은 디자인으로 만듭니다.

디자인(CSS)·팝업 스크립트는 루트 index.html 에서 그대로 가져오므로, 본판 디자인이 바뀌면
이 스크립트를 다시 돌리면 2025판도 같이 맞춰집니다.

사용:
  python3 -I tools/build-2025.py            # 연습판  beta/2025/   (주소 .../ilmack/beta/2025/)
  python3 -I tools/build-2025.py --honpan   # 본판    2025/        (기범이 "본판 반영"이라고 할 때만)

원고 출처: 「제45회 일고인 축제의 날」 책자 26~29쪽 「2025년 31대 총동문회 소사」
"""
import datetime
import html
import json
import pathlib
import re
import subprocess
import sys

R = pathlib.Path(__file__).resolve().parent.parent
HONPAN = "--honpan" in sys.argv
OUT = R / ("2025" if HONPAN else "beta/2025")
VID = "../vid/"
SRC_IMG = R / "beta/2025/img"

# 분류(달력 점 색): org 총동문회 · fest 축제·행사 · school 모교 · give 장학 · grad 졸업기념 · etc 모임·기타 · people 동정
# (월, 일, 끝날짜 또는 None, 제목, 설명, 사진, 분류)
EV = [
 (1, 15, None, "31대 총동문회 회장단 상견례", "영월가든 18:30", None, "org"),
 (1, 24, None, "양승보(17) 제주국제관악제 조직위원장 선임", "2025 제주국제관악제조직위원회가 아스타호텔에서 정기총회를 열고 신임 조직위원장에 17회(음악부 1기) 양승보 동문을 선임했습니다.", None, "people"),
 (1, 25, None, "이사회 정기총회 · 회장 이·취임식 · 신년하례회", "메종글래드호텔 컨벤션홀. 30대 김양근(25) 회장 이임, 31대 강지윤(26) 회장 취임. 한라일보·제주일보·뉴제주일보·제민일보 전면광고와 노형오거리 옥외 영상으로 일고인 유공동문 홍보. 만만장학금(2024년도 2차분) 700만원 기탁(누적 3,420만원, 2월 5일 모교 장학금 통장으로 송금). 17회 축구부 기금 200만원, 26회 총동문회관건립 기금 1,000만원, 27회 졸업40주년 장학금 200만원 기탁.", "0125", "org"),
 (2, 13, None, "31대 회장단회의(1차)", "총동문회 사무실 19시 · 13명 · 2025 주요 사업계획과 5월 18일 축제의 날 개최 논의", "0213", "org"),
 (2, 14, None, "31대 각 부 임원 모임 시작", "만부정 18:30 · 장학부(고동완31)·봉사부(김기한37) 합동 모임부터 4월 21일 지역부(송기택35) 모임까지", None, "org"),
 (2, 19, None, "양경필(24) 29대 회장 · 오승훈(24) 동문 장학금 기탁", "2월 19일 오전 11시 모교를 찾아 고동현(28) 교장에게 모교사랑 학교발전 장학금 700만원을 기탁했습니다. 양경필 300만원, 한대삼·오승훈·한재익·김윤홍 각 100만원. 양경필 동문은 2002년부터 해마다 입학식 전에 장학금을 기부해 누적 7,170만원, 한대삼 동문은 2012년부터 누적 2,100여만원입니다. 올해도 지정기탁 대신 학교가 자유롭게 쓰도록 맡겼습니다.", None, "give"),
 (2, 27, None, "재대전 제주일고동문회 1차 모임", "2월 27일 18시 · 16명 참석 · 19회 강대임 고문의 UST 제6대 총장 취임 축하, 정영준(25) 회장 연임(2년) 알림", None, "etc"),
 (2, 28, None, "제44회 일고인 축제의 날 준비 사전 간담회", "총동문회 사무실 · 7명 · 강지윤 회장, 강희석 수석부회장, 주관기수 32회 강승일 회장·장석훈 총무·현경철 준비위원장, 김성현(31) 문화공연 기획. 슬로건과 기념품, 행사 진행 방향을 논의하고 3월 말 전체 준비회의를 알렸습니다.", None, "fest"),
 (3, 4, None, "71기 모교 입학식 · 축하 화분", "3월 4일 모교 71기 입학식에 총동문회 축하 화분을 보냈습니다.", None, "school"),
 (3, 4, None, "28회 동창회(회장 이성일) 모교사랑 장학금 300만원", "졸업 40주년을 맞아 고동현 교장(28회) 부임을 축하하며 입학식에 맞춰 기탁", "0304", "give"),
 (3, 7, None, "38회 변동진·임진우·조주명 축구부 장학금", "각 100만원. 한 번이 아니라 10년을 목표로 이어가겠다는 약속", "0307", "give"),
 (3, 14, None, "37회 김기한·정재호·한정호 후배사랑 장학금", "각 100만원. 고1 독일어 은사이신 교장 선생님과의 인연으로 기탁", "0314", "give"),
 (3, 22, None, "일맥대학생 연합회 신입생 환영회", "천둥소리 19시 · 올해 졸업한 68회 새내기 25학번 80여 명 참석 · 김태선(64) 연합회장 · 총동문회 강지윤 회장 등 임원 6명이 참석해 인사와 건배를 나눴습니다.", None, "etc"),
 (3, 31, None, "축제의 날 임원 · 기수별 회장(총무) 준비회의", "천둥소리 19시 · 100명 · 2회 문창조 동문과 9·10회 동문도 참석 · 슬로건 「70년 일맥의 기상, 제일로 빛나라」 발표, 기수별 분납금 책정", "0331", "fest"),
 (4, 4, 5, "백호기 청소년 축구대회 모교 축구부 격려", "종합경기장 주경기장 · 강지윤 회장 격려금 전달, 축구부 동문회 격려. 응원 현수막(「그래도 역시, 일고!」 「PRIDE IN JEIL」)을 내걸었습니다.", None, "school"),
 (4, 10, None, "박경린(22) 초대 제주RISE센터장 임명", "제주테크노파크가 4월 10일 제주벤처마루에서 초대 제주RISE센터장 임명장 수여식을 열었습니다. 박경린 제주대 교수(22회)가 임명됐습니다.", None, "people"),
 (4, 16, None, "축제의 날 모교 방문 협의와 책자·홍보 준비", "총동문회 3명(김재식29·김성현31·현경철32)과 모교 4명이 만나 협조를 논의했습니다. 화장실 3곳 개방, 5월 15일 본관 외벽 대형 현수막, 5월 17일 천막 설치, 5월 18일 새벽 조기축구 없음, 쓰레기 완벽 처리. 책자 광고는 5월 9일 마감, 일간지 홍보는 5월 12~16일, 옥외 현수막 6곳과 전광판 영상도 준비했습니다.", None, "fest"),
 (4, 16, None, "역대 총동문회장과의 모임", "서원 토종닭 · 70주년 축제의 날 도움 방안 논의", None, "org"),
 (4, 26, None, "8회 동창회 졸업 60주년 기념 행사", "아젠토피오레 15시", "0426", "grad"),
 (5, 17, None, "18회 동창회(회장 한석도) 졸업 50주년", "오리엔탈호텔 한라홀 17시", "0517a", "grad"),
 (5, 17, None, "28회 동창회(회장 이성일) 졸업 40주년", "가파도", "0517b", "grad"),
 (5, 18, None, "개교 70주년 제44회 일고인 축제의 날", "「70년 일맥의 기상, 제일로 빛나라」", None, "fest"),
 (6, 23, None, "역대 총동문회장과의 모임", "서원 토종닭", None, "org"),
 (6, 30, None, "31대 회장단회의(5차)", "축제의 날 결산 보고 사전 회의", None, "org"),
 (7, 19, None, "제33회 백록기 전국 고교축구대회", "8월 2일까지 · 서귀포 강창학구장 일원 · 모교 축구부(감독 허제정39) 참가", None, "school"),
 (7, 22, None, "일맥골프회 JIBS 고교동문 골프최강전 격려", "회장 정승영(21) · 선수단 문석환26, 김상영29, 김창홍30, 신상훈32", None, "etc"),
 (7, 17, None, "백록기 출전 모교 축구부 격려", "모교 운동장 16:30 · 강석반(28) 총무부 회장, 고동현(28) 교장, 김재식(29) 총무이사 · 경제포럼 출장 중인 회장과 수석부회장을 대신해 선수단을 응원하고 코치진 격려금도 전했습니다.", None, "school"),
 (7, 29, None, "제24회 일맥 음악부동문회 정기연주회", "회장 김창준(35) · 문예회관 대극장 · 19시 30분 · 음악부 동문들이 함께 연주했습니다.", None, "etc"),
 (8, 10, None, "제주시 배드민턴 원우회 회장(강택주22) 취임 축하 화환", "중앙초 체육관 14시", None, "etc"),
 (8, 13, None, "일맥골프회 정기총회", "비원 19시", None, "etc"),
 (8, 22, None, "총동문회 회장단 · 모교 교장 간담회", "", None, "school"),
 (9, 4, None, "재대전 제주일고동문회 모임", "회장 정영준(25) · 대전 삼오식당 · 24명 · “뭉치고 모이면 오래갑니다”", None, "etc"),
 (9, 14, None, "31대 전체 임원단 모임", "서호건설 이앤씨 16시 · 고동현 교장(28), 운영위원 등 참석", "0914", "org"),
 (10, 19, None, "일맥야구단 격려 방문", "전도 고교동문 생활체육 야구대회 · 단장 김희복(22), 감독 이훈(41) · 한림읍 금악근장", None, "etc"),
 (10, 23, None, "2026학년도 수능 응원 현수막 게시", "“일맥69기! 파이팅. 더 화창하게 빛날 앞날을 응원합니다”", None, "school"),
 (10, 29, None, "제21대 현성우(16회) 전 총동문회장 별세", "재임 2015.1.31~2016.1.8 · 총동문회의 토대와 발전을 위해 헌신", None, "people"),
 (11, 7, None, "일맥대학연합회 모교사랑 장학금 100만원", "회장 김태선(64) 등", "1107", "give"),
 (11, 15, None, "38회 동창회 졸업 30주년 「제일의 인연, 30년의 감사」", "회장 변성환 · 화목원 · 150여 명 · 회관건립기금 전달(기수분담금 완납), 모교 축구부 후원금 300만원", "1115", "grad"),
 (11, 25, None, "37회 고덕훈·김한상·윤형준 학교발전기금 600만원", "", "1125", "give"),
 (11, 24, None, "고동완(31) 한국전기공사협회 제주도회 신사옥 착공식", "11시 · 제주시 연삼로 336 · 총동문회 장학부 회장이기도 한 고동완 동문이 도회장으로 있는 협회의 신사옥 착공식입니다. 쌀화환으로 보내 독거노인 등 이웃을 돕는 데 썼습니다.", None, "people"),
 (11, 27, None, "재대전 제주일고동문회 송년회", "11월 27일(목) 오후 6시 · 대전 선사 동천홍 · 7명 참석(양유찬19, 정영준25 회장, 강영철26, 문사언28, 김은탁32 운영총무, 송재일32, 김경범46) · 독감이 유행해 조촐한 자리였지만 모일 수 있음에 감사했습니다.", None, "etc"),
 (12, 3, None, "용맥회 · 청맥회 합동 송년모임", "천둥소리 19시 · 34명(용맥회 19, 청맥회 14, 모교 교장) · 박종길(20) 용맥회 회장, 장은식(30) 청맥회 회장 인사 · 올해 환갑을 맞은 강희석(27) 동문에게 피규어 전달 · 양문석(20) 동문 민주평통 제주 부의장 임명 소식 · 송년 모임 정례화 예정", "1203", "etc"),
 (12, 5, None, "제36회 일고인의 밤", "서울 양재역 엘타워 그랜드홀 18:30 · 재경총동문회(회장 유병규26) 주관 · 총동문회 강지윤 회장, 강희석 수석부회장, 강석반(28) 총무부 회장 등 임원 다수 참석", None, "org"),
 (12, 15, None, "역대 총동문회장과의 모임", "천둥소리 19시 · 21명(역대 회장 7, 현 회장단 9, 총무부 3, 모교 2) · 차기 회장 후보자(강희석27) 자격 검증, 31대 회장단 마무리 · 2026 정기총회·신년하례회 1월 24일 안내", None, "org"),
 (12, 8, None, "제69회 졸업식 참석 (2026. 1. 8.)", "총동문회 화환, 총동문회장상 수여", None, "school"),
 (3, 14, None, "제44회 동창회 모임", "3월 14일 제44회 동창회가 모임을 가졌습니다.", None, "etc"),
 (3, 26, 29, "백호기 4연패 기원 · 39회 제빙기, 46회 동창회 격려", "백호기 4연패를 기원하며 39회 동창회가 제빙기와 격려금을 전했고(3월 26일), 장창용(34) 동문과 46회 동창회도 응원을 보탰습니다(3월 26·29일).", None, "school"),
 (6, 4, None, "재대전 제주일고동문회 2차 모임", "6월 4일 대전에서 모였습니다.", None, "etc"),
 (11, 18, None, "용맥회 모교사랑 장학금 기부", "11월 18일 용맥회가 모교에 모교사랑 장학금을 기부했습니다. 모교발전기금 200만 원(누적 1,800만 원)입니다.", None, "give"),
 (12, 18, None, "한석만 동문 모교사랑 장학금 500만원", "12월 18일 모교사랑 장학금 500만원을 기부했습니다.", None, "give"),
 (12, 26, None, "2025학년도 학교발전기금 장학증서 수여식", "12월 26일 모교에서 학교발전기금 장학증서 수여식이 열렸습니다.", None, "give"),
 (11, 7, None, "31대 회장단회의(8차)", "11월 7일", None, "org"),
 (12, 30, None, "34회 모교사랑 장학금 기부", "12월 30일 34회 골프동호회가 장학금을 후원했습니다. (신문 기사 기준)", None, "give"),
]
# 부서별 활동: (부서, [(월, 일, 표시)], 함께한 부서, 영상 장면 번호, 덧붙임)
# 지운 카드(사진 없는 회장단회의 3건, 날짜는 위 회장단회의 칸 MEET에 그대로 있음). 되살리려면 아래 줄을 EV 안으로 옮기세요.
REMOVED_EV = [
 (3, 10, None, "31대 회장단회의(2차)", "13명 · 축제의 날 기념품 선정", None, "org"),
 (4, 9, None, "31대 회장단회의(3차)", "10명", None, "org"),
 (5, 14, None, "31대 회장단회의(4차)", "축제의 날 최종 점검", None, "org"),
]

DEPT = [  # 같은 날 합동으로 모인 부서는 카드 1장: ([부서들], [(월, 일, 표시)], 영상 장면 번호, 덧붙임)
    (["장학부", "봉사부"], [(2, 14, "")], [13], "장학부 부장 고동완(31) · 봉사부 부장 김기한(37) · 만부정 18:30"),
    (["기획부", "홍보부"], [(3, 5, "")], [22], ""),
    (["의전부", "회관건립부"], [(3, 7, "")], [24], ""),
    (["조직부", "사업부"], [(3, 12, "")], [25, 26], ""),
    (["총무부", "재정부", "직능부"], [(3, 14, "")], [30, 31], ""),
    (["문화부", "체육부", "뉴미디어부"], [(3, 17, "")], [32, 33], ""),
    (["청년부"], [(2, 25, "1차"), (4, 14, "2차")], [15, 56, 57], "임원 모임"),
]
MEET = [("1차", "2. 13."), ("2차", "3. 10."), ("3차", "4. 9."), ("4차", "5. 14."),
        ("5차", "6. 30."), ("6차", "8. 25."), ("7차", "10. 24."), ("8차", "11. 7.")]
WD = "월화수목금토일"
# 영상 연결: (월, 일) -> (주소, 이름, 제작)
LINKS = [  # (월, 일, 제목에 들어 있는 말, [[주소, 이름, 제작(없으면 "")], ...])
    (5, 18, "축제의 날", [["https://youtu.be/ss5mudQzeVs", "개회식 영상 보기", "17회 고종익"]]),
    (1, 25, "이사회", [["https://youtu.be/RQhsApEFE0U", "이·취임식 영상 보기", ""]]),
    (7, 29, "음악부동문회", [["https://www.headlinejeju.co.kr/news/articleView.html?idxno=574588", "기사 보기 (헤드라인제주)", ""]]),
    (1, 24, "양승보", [["https://www.headlinejeju.co.kr/news/articleView.html?idxno=562269", "기사 보기 (헤드라인제주)", ""]]),
]


# 사진첩: tools/album-2025.json  {"월-일-제목앞6글자": ["g/0426/1.jpg", ...]}
_albp = R / "tools/album-2025.json"
ALB = json.loads(_albp.read_text(encoding="utf-8")) if _albp.exists() else {}


def wd(m, d, y=2025):
    return WD[datetime.date(y, m, d).weekday()]


def build_events():
    out = []
    for m, d, d2, t, p, img, s in sorted(EV, key=lambda x: (13, 1) if x[3].endswith("(2026. 1. 8.)") else (x[0], x[1])):
        if t.endswith("(2026. 1. 8.)"):  # 졸업식은 2026년
            dt = "2026. 1. 8.(%s)" % wd(1, 8, 2026)
            t = t.replace(" (2026. 1. 8.)", "")
        elif d2:
            dt = "%d. %d.(%s)~%d.(%s)" % (m, d, wd(m, d), d2, wd(m, d2))
        else:
            dt = "%d. %d.(%s)" % (m, d, wd(m, d))
        o = {"m": m, "s": s, "d": dt, "t": t, "p": p, "img": img}
        alb = next((v for k, v in ALB.items() if k.startswith("%d-%d-" % (m, d)) and t.startswith(k.split("-", 2)[2])), None)
        if alb:
            o["alb"] = alb
            if any(f.startswith("g/v/") for f in alb):
                o["vc"] = 1
        for lm, ld, w, ls in LINKS:
            if (m, d) == (lm, ld) and w in t:
                o["v"] = ls
        if t.startswith("개교 70주년 제44회"):
            o["main"] = 1
        out.append(o)
    # 부서별 활동: 부서마다 카드 1장 (모임 날짜 + 사진)
    for names, meets, frames, extra in DEPT:
        name = " · ".join(names)
        ds = " · ".join("%d. %d.(%s)%s" % (mm, dd, wd(mm, dd), (" " + lab) if lab else "") for mm, dd, lab in meets)
        m0 = meets[0][0]
        txt = "%s 모임: %s" % (name, ", ".join("%d월 %d일%s" % (mm, dd, (" " + lab) if lab else "") for mm, dd, lab in meets))
        if len(names) > 1:
            txt += " · 함께 모였습니다"
        if extra:
            txt += " · " + extra
        o = {"m": m0, "s": "dept", "d": ds, "t": name, "p": txt, "img": None, "alb": ["g/v/%03d.jpg" % f for f in frames], "vc": 1}
        out.append(o)
    return out


src = (R / ("index.html" if HONPAN else "beta/index.html")).read_text(encoding="utf-8")

# ── 본판에서 가져오는 부분 ──────────────────────────────────────────
css_i = src.index("<style>")
css_j = src.index("</head>")
css = src[css_i:css_j]
# 본판 2025 영상 모달·방문 통계 등은 필요 없음. 연도 칸 스타일만 따로 더함
pop_html = re.search(r'<div id="pop" hidden.*?</div></div></div>', src, re.S).group(0)
pj = src.index("<script>\n(function(){\n  var E=window.__E||[];")
pj_end = src.index("/* 올해의 자랑 */", pj)
pop_js = src[pj:pj_end] + "})();\n</script>"

EXTRA_CSS = """<style>
.meetline{margin:0;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.meetline b{color:var(--blue);margin-right:6px;font-size:17px}
.meetline span{background:var(--card);border:1px solid var(--line);border-radius:999px;padding:6px 14px;font-size:15px;white-space:nowrap}
.meetline span i{font-style:normal;color:var(--blue);font-weight:800;margin-right:6px}
.card:not(.in-modal),.card.in-modal{container-type:inline-size}
.card .noph{align-items:center;justify-content:center;padding:0;background:var(--deep,#0d2a5c);color:#f0d68a;font:800 28cqw/1 "Nanum Myeongjo",serif!important;font-size:28cqw!important;line-height:1!important;letter-spacing:.06em!important;white-space:nowrap;aspect-ratio:16/10!important;padding:0!important}
.mast .yrs{flex:none}.mast .yrs a{flex:none;white-space:nowrap;padding:6px 13px}
.subh{margin:34px 0 14px;font-size:20px}
.feat .vcr{margin-top:10px}
.vcred{display:block;margin:8px 4px 0;font-size:14px;color:rgba(255,255,255,.85)}
.vl{order:9;align-self:flex-start;display:inline-flex;flex-direction:column;margin-top:10px;padding:9px 14px;border-radius:10px;background:var(--blue);color:#fff!important;font-weight:700;text-decoration:none;font-size:15px}
.vcr{font-size:12.5px;color:#667;margin-top:8px}
.vl small{font-weight:500;font-size:12.5px;opacity:.85}
/* ===== 2025판 전용 ===== */
.yrs{display:flex;gap:6px;align-self:center}
.yrs a{display:inline-flex;align-items:center;min-height:36px;padding:6px 16px;border-radius:999px;border:1.5px solid var(--blue);color:var(--blue);text-decoration:none;font-weight:800;font-size:15px}
.yrs a[aria-current=page]{background:var(--blue);color:#fff}
.yrs a:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
.h25{margin:14px max(3vw,10px);border-radius:26px;overflow:hidden;background:var(--deep);color:#fff}
.h25 .wrap{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:clamp(20px,4vw,48px);align-items:center;padding-top:clamp(36px,6vw,72px);padding-bottom:clamp(36px,6vw,72px)}
.h25 h1{font-size:clamp(30px,4.6vw,50px);max-width:14em}
.h25 p{margin:14px 0 0;max-width:36em;opacity:.93;font-size:17px}
.h25 .q{font-family:"Nanum Myeongjo",serif!important;color:#f0d68a;font-size:19px;margin-top:18px}
.h25 .pics{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.h25 .pics img{width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:12px}
.h25 .pics img:first-child{grid-column:1/-1;aspect-ratio:2/1}
.h25 .vbtn{margin-top:20px;background:#fff;color:var(--deep);border:0;cursor:pointer;font-family:inherit}
.h25 .vbtn::before{border-left-color:var(--deep)}
.meet8{grid-template-columns:repeat(8,minmax(0,1fr))}
@media(max-width:980px){.meet8{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(max-width:760px){.h25 .wrap{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){.meet8{grid-template-columns:repeat(2,minmax(0,1fr))}}
.mon .sec-h h2 small{font-size:.55em;font-weight:700;color:var(--soft);margin-left:10px}
.src25{margin-top:22px}
/* 단체사진은 잘리지 않게: 카드 사진을 16:9 칸에 통째로 넣는다(가로로 긴 사진이라 양옆이 잘리던 문제) */
.card:not(.in-modal) .ph{aspect-ratio:16/9!important;background:var(--line)}
.card:not(.in-modal) .ph img{object-fit:contain!important;object-position:center!important}
.card:not(.in-modal) .noph{aspect-ratio:16/9}
/* 사진첩: 카드에서는 대표 사진 한 장, 눌러서 열면 옆으로 넘겨 봄 */
.card .ph{position:relative}
.card .cnt{position:absolute;right:8px;bottom:8px;background:rgba(0,0,0,.62);color:#fff;font-size:13px;font-weight:700;padding:3px 10px;border-radius:999px}
.card .alb,.card .albn{display:none}
.card.in-modal.has-alb .ph{display:none}
.card.in-modal .alb{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;background:#111;border-radius:14px;-webkit-overflow-scrolling:touch}
.card.in-modal .alb img{flex:0 0 100%;width:100%;aspect-ratio:4/3;object-fit:contain;scroll-snap-align:center}
.card.in-modal .albn{display:flex;align-items:center;justify-content:center;gap:16px;margin:10px 0 4px;font-weight:700}
.card.in-modal .albn button{width:44px;height:44px;border-radius:50%;border:1.5px solid var(--blue);background:#fff;color:var(--blue);font-size:24px;line-height:1;cursor:pointer}
</style>"""

ev = build_events()
months = {}
for i, e in enumerate(ev):
    months.setdefault(e["m"], []).append(i)
js_data = json.dumps(ev, ensure_ascii=False)

# 2026판과 같은 메뉴: 총동문회 · 축제 · 모교와 함께 · 장학과 나눔 · 졸업기념 · 기타
CATS = [("org", ["org"], "총동문회"), ("dept", ["dept"], "부서별 활동"), ("festival", ["fest"], "축제"), ("school", ["school"], "모교와 함께"),
        ("give", ["give"], "장학과 나눔"), ("grad", ["grad"], "졸업기념"), ("people", ["etc", "people"], "기타")]
menu = "".join('<a href="#%s">%s</a>' % (cid, nm) for cid, _, nm in CATS)
TITLE = {"org": ("총동문회 이렇게 일했습니다", "회장단회의 여덟 차례의 날짜는 위에 모았고, 사진이 있는 모임과 역대 회장단 모임, 일고인의 밤을 카드로 남겼습니다."),
         "dept": ("부서별 활동", "31대 각 부 임원 모임을 부서별로 모았습니다. 같은 날 함께 모인 부서는 카드 한 장에 담았습니다.")}
fi = next(i for i, e in enumerate(ev) if e.get("main"))
FEST = """<span id="e%d"></span>
<div class="feat"><div>
<div class="big"><img src="img/g/v/069.jpg" alt="2025 제44회 일고인 축제의 날 안내 포스터"></div>
<div class="pair"><img src="img/g/v/070.jpg" alt="축제의 날 책자와 현수막 사진 모음"><img src="img/0331.jpg" alt="축제의 날 준비회의 단체사진"></div>
</div><div>
<span class="date">2025. 5. 18.(일)</span>
<h3>「70년 일맥의 기상, 제일로 빛나라」</h3>
<p>개교 70주년을 맞은 5월 18일(일), 제44회 일고인 축제의 날이 열렸습니다. 오전 9시에 행사가 시작되고 10시에 개회식을 가졌습니다.</p>
<p>2월 28일 사전 간담회와 3월 31일 100명 준비회의, 4월 16일 모교 협의를 거쳐 주관기수 32회와 총동문회가 함께 준비했습니다. 준비 과정은 아래 카드로 모았습니다.</p>
<div class="vids"><a class="vbtn" href="https://youtu.be/ss5mudQzeVs" target="_blank" rel="noopener">개회식 영상 보기</a></div>
<p class="vcr">영상 제작 17회 고종익 · 사진 일부 17회 고종익</p>
</div></div>
<h3 class="subh">축제를 준비한 과정</h3>""" % fi
secs = []
for k, (cid, keys, nm) in enumerate(CATS):
    bg = ' style="background:var(--card)"' if k % 2 else ""
    n = sum(1 for e in ev if e["s"] in keys)
    ttl, sub = TITLE.get(cid, (nm, ""))
    if cid == "festival":
        ttl, sub = "특집 · 개교 70주년 제44회 일고인 축제의 날", ""
    subp = "<p>%s</p>" % sub if sub else ""
    pre = FEST if cid == "festival" else ""
    secs.append(
        '<section class="band mon" id="%s"%s><div class="wrap"><div class="sec-h"><h2>%s<small>%d건</small></h2>%s</div>%s'
        '<div class="grid" data-c="%s"></div></div></section>' % (cid, bg, ttl, n - (1 if cid == "festival" else 0), subp, pre, ",".join(keys)))

meet = "".join("<span><i>%s</i>%s</span>" % (a, b) for a, b in MEET)

archive_href = "../archive/" if HONPAN else "../archive/2025/"
pride_href = "../pride/"
back_href = "../"
y27 = "" if HONPAN else '<!--Y27--><a href="../2027/">2027</a><!--/Y27-->'  # 2027 본판이 열리기 전엔 본판에 나오지 않음(본판 반영 때 이 표시 구간이 빠짐)

body = f"""<body>
<header class="mast"><div class="wrap"><b>一脈 소식</b><span>제주제일고등학교 총동문회 · 제31대 · 2025년</span><div class="mmg">
<div class="yrs" role="navigation" aria-label="연도 고르기">{y27}<a href="{back_href}">2026</a><a href="./" aria-current="page">2025</a></div>
<a class="mm" href="{pride_href}" target="_blank" rel="noopener">자랑스런 일고인 ›</a><a class="mm" href="{archive_href}" target="_blank" rel="noopener">총동문회 자료실 ›</a></div></div></header>
<nav id="menu" aria-label="장 바로가기"><div class="wrap"><a href="#greet">소개</a><a href="#year">한 해 달력</a><a href="#meet">회장단회의</a>{menu}<a href="{archive_href}">총동문회 자료실</a></div></nav>

<section class="h25"><div class="wrap"><div>
<h1>2025년, 31대 총동문회가 걸어온 한 해</h1>
<p>강지윤(26) 회장 취임부터 개교 70주년 제44회 일고인 축제의 날, 제36회 일고인의 밤까지. <b id="nEv"></b>건의 기록을 모았습니다.</p>
<p class="q">기록하지 않으면, 기억되지 않는다.</p>
<button type="button" class="vbtn" id="y25b">2025 一脈 영상집 보기 (7분 35초)</button><span class="vcred">제작 17회 고종익</span></div>
<div class="pics"><img src="img/0517a.jpg" alt="18회 졸업 50주년 기념행사" ><img src="img/0125.jpg" alt="2025 신년하례회 단체사진"><img src="img/1203.jpg" alt="용맥회·청맥회 합동 송년모임"></div>
</div></section>

<section class="band" id="greet"><div class="wrap lead"><div>
<h2>31대 총동문회, 이렇게 일했습니다</h2>
<p>2025년 1월 25일 강지윤(26) 회장이 취임하며 31대 총동문회가 문을 열었습니다. 회장단회의는 모두 여덟 차례, 각 부 임원 모임과 역대 총동문회장과의 모임으로 한 해 살림을 꾸렸습니다.</p>
<p>5월 18일 개교 70주년을 맞아 「70년 일맥의 기상, 제일로 빛나라」를 내걸고 제44회 일고인 축제의 날을 열었고, 장학기금 기탁과 기수별 졸업기념 행사, 12월 용맥회·청맥회 합동 송년모임과 제36회 일고인의 밤으로 한 해를 마무리했습니다.</p>
<p class="sign">출처 · 「제45회 일고인 축제의 날」 책자 26~29쪽 「2025년 31대 총동문회 소사」</p>
</div>
<div class="nums" aria-label="숫자로 보는 2025년"><div><b>25,287</b><span>동문 (명, 1~68회)</span></div><div><b>31대</b><span>총동문회장 강지윤</span></div><div><b>870</b><span>만만장학금 (명)</span></div><div><b>70주년</b><span>개교 · 제44회 축제의 날</span></div></div>
</div></section>

<section class="band cal" id="year"><div class="wrap">
<h2>2025년 한 해 달력</h2>
<p class="sub">점 하나가 소식 하나입니다. 점을 누르면 해당 소식으로 이동합니다.</p>
<div class="months" id="months"></div>
<div class="legend"><span><i class="c-org"></i>총동문회 활동</span><span><i class="c-fest"></i>축제·행사</span><span><i class="c-school"></i>모교와 함께</span><span><i class="c-give"></i>장학과 나눔</span><span><i class="c-grad"></i>졸업기념</span><span><i class="c-etc"></i>모임·기타</span><span><i class="c-people"></i>동문 동정</span></div>
</div></section>

<section class="band" id="meet"><div class="wrap">
<div class="sec-h"><h2>회장단회의</h2></div>
<p class="meetline" aria-label="2025년 회장단 회의"><b>여덟 차례</b>{meet}</p>
</div></section>

{''.join(secs)}

<footer><div class="wrap"><span>발행 제주제일고등학교 총동문회 (제31대) · 2025년 기록</span><span>출처 「제45회 일고인 축제의 날」 책자 26~29쪽 (사진도 책자에서 옮김)</span><span>일부 사진·영상: 17회 고종익 동문 유튜브</span></div></footer>

<div id="y25" hidden role="dialog" aria-modal="true" aria-label="2025 一脈 영상집"><div class="in"><div class="hd"><h3>2025 一脈 영상집 · 사진으로 돌아보는 한 해<small>2025.01 ~ 2025.12 · 7분 35초</small></h3><button type="button" class="x" id="y25x">닫기 ✕</button></div><video controls playsinline preload="none" poster="{VID}y2025.jpg"></video></div></div>
<script>(()=>{{const m=document.getElementById("y25"),v=m.querySelector("video"),c=()=>{{v.pause();m.hidden=true}};document.getElementById("y25b").addEventListener("click",()=>{{m.hidden=false;if(!v.src)v.src="{VID}y2025.mp4";v.play().catch(()=>{{}})}});document.getElementById("y25x").addEventListener("click",c);m.addEventListener("click",e=>{{if(e.target===m)c()}});document.addEventListener("keydown",e=>{{if(e.key==="Escape"&&!m.hidden)c()}})}})();</script>

<script>
{{
const E=window.__E={js_data};
const esc=s=>String(s).replace(/[&<>"']/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}})[c]);
const alb=e=>e.alb&&e.alb.length>1?`<div class="alb" tabindex="0" aria-label="${{esc(e.t)}} 사진첩">${{e.alb.map((f,k)=>`<img loading="lazy" src="img/${{f}}" alt="${{esc(e.t)}} 사진 ${{k+1}}">`).join("")}}</div><div class="albn"><button type="button" data-d="-1" aria-label="앞 사진">‹</button><span><b>1</b> / ${{e.alb.length}}</span><button type="button" data-d="1" aria-label="다음 사진">›</button></div>`:"";
const card=(e,i)=>{{const cv=e.img?`img/${{e.img}}.jpg`:(e.alb?`img/${{e.alb[0]}}`:null);return `<article class="card${{e.alb&&e.alb.length>1?" has-alb":""}}" id="e${{i}}">${{alb(e)}}${{cv?`<div class="ph"><img loading="lazy" src="${{cv}}" alt="${{esc(e.t)}}">${{e.alb&&e.alb.length>1?`<span class="cnt">사진 ${{e.alb.length}}장</span>`:""}}</div>`:`<div class="noph" aria-hidden="true">一脈</div>`}}<div class="bd"><span class="date">${{esc(e.d)}}</span><h3>${{esc(e.t)}}</h3>${{e.p?`<p>${{esc(e.p)}}</p>`:""}}${{e.vc?`<p class="vcr">사진 일부: 17회 고종익</p>`:""}}${{(e.v||[]).map(v=>`<a class="vl" href="${{esc(v[0])}}" target="_blank" rel="noopener">▶ ${{esc(v[1])}}${{v[2]?`<small>제작 ${{esc(v[2])}}</small>`:""}}</a>`).join("")}}</div></article>`}};
for(const g of document.querySelectorAll(".grid[data-c]")){{const ks=g.dataset.c.split(",");g.innerHTML=E.map((e,i)=>ks.includes(e.s)&&!e.main?card(e,i):"").join("")}}
document.addEventListener("click",ev=>{{if(ev.target.closest(".vl")){{ev.stopPropagation();return}}const b=ev.target.closest(".albn button");if(!b)return;ev.stopPropagation();const a=b.closest(".card").querySelector(".alb");a.scrollBy({{left:(b.dataset.d==="1"?1:-1)*a.clientWidth,behavior:"smooth"}})}},true);
document.addEventListener("scroll",ev=>{{const a=ev.target;if(!a.classList||!a.classList.contains("alb"))return;const n=Math.round(a.scrollLeft/a.clientWidth)+1;a.parentNode.querySelector(".albn b").textContent=n}},true);
const mo=document.getElementById("months");let h="";
for(let m=1;m<=12;m++){{const L=E.map((e,i)=>({{...e,i}})).filter(x=>x.m===m&&x.s!=="dept");h+=`<div class="mo${{L.length>=6?" hot":""}}"><h4>${{m}}월</h4><div class="dots">${{L.map(x=>`<button class="dot c-${{x.s}}" title="${{esc(x.t)}}" aria-label="${{m}}월 ${{esc(x.t)}}" data-i="${{x.i}}"></button>`).join("")}}</div><small>${{L.length}}건</small></div>`}}
mo.innerHTML=h;
mo.addEventListener("click",ev=>{{const b=ev.target.closest(".dot");if(!b)return;const el=document.getElementById("e"+b.dataset.i);el.scrollIntoView({{behavior:"smooth",block:"start"}});el.classList.remove("flash");void el.offsetWidth;el.classList.add("flash")}});
document.getElementById("nEv").textContent=E.filter(e=>e.s!=="dept").length;
}}
</script>
{pop_html}
{pop_js}
</body></html>
"""

head = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>2025 一脈 소식지</title>
<meta name="description" content="제주제일고등학교 총동문회 제31대, 2025년 한 해의 기록">
<meta property="og:type" content="website"><meta property="og:title" content="2025 一脈 소식지"><meta property="og:description" content="제주제일고등학교 총동문회 제31대, 2025년 한 해의 기록">
<meta property="og:image" content="https://chongha5-lgtm.github.io/ilmack/{'2025' if HONPAN else 'beta/2025'}/img/g/1205/1.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nanum+Myeongjo:wght@700;800&family=Noto+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
{css}
{EXTRA_CSS}
{(R / "tools/modal-fit.css").read_text(encoding="utf-8")}
</head>
"""

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "img").mkdir(exist_ok=True)
if OUT.resolve() != SRC_IMG.parent.resolve():
    for f in SRC_IMG.glob("*.jpg"):
        (OUT / "img" / f.name).write_bytes(f.read_bytes())
(OUT / "index.html").write_text(head + body, encoding="utf-8")
if not HONPAN:
    subprocess.run([sys.executable, "-I", str(R / "tools/beta-mark.py"), "add", str(OUT / "index.html")], check=True)
print("만듦:", OUT / "index.html", len(ev), "건")
