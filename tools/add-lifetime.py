#!/usr/bin/env python3
"""자료실에 '평생회비' 칸을 넣는다 (일고인 축제의 날 내지 45·46쪽, 2026.4.30. 기준).
사용: python3 -I tools/add-lifetime.py beta/archive/index.html   (이미 있으면 그대로 둔다)
tools/publish-beta.py 가 연습판 자료실을 만들 때도 add_lifetime() 을 부른다.
이름·기수는 내지 그대로 옮긴 것이다. 틀린 곳은 아래 표를 고치고 다시 실행한다."""
import json, re, sys

# (기수, [이름...]) — 단계별: 20만원(2006~2021) / 30만원(2022) / 50만원(2023~)
T20 = {
 1:"김상택",6:"김성두",7:"고영필",8:"강성진 고두승 한경훈 한근세 양중익 강대원",9:"손인석 김수영",
 10:"김영규 김광진 오승언 김영보 김동백 김광익 김우식 한영섭",11:"양치규 강치우",12:"고용승 김성문 강택상",
 13:"강경문 김광수 김경주 김홍익 홍성보",14:"김형중 김홍림 이기봉 강영철 양석훈 김태희 김병립 박영보 강성찬 김대호",
 15:"김성준 홍택용 한섭 김태요",16:"현동수 문영식 김윤 김대흥 김상혁 윤양섭",17:"양길현 김성도 장황택 양성호 김행석 양성봉",
 18:"김원하 임문범 이연봉 오경수 진홍국 정덕수 고창수",19:"강대임 고상돈 정경원 현길호 강규진",
 20:"양종수 우용구 박종길 김은형 임근형 고태신 김기호 김대식 오남순 김희철 이덕륭 강경원 양문호",
 21:"이명돈 박용석 황용철 양성윤 현동식 전익주 강경택 김윤식 한상엽 오영수 이성호 문영봉",
 22:"백명철 송재호 이기창 현병관 양창기 이규남 김종철 이용민 강경돈 고동원 김한철 김창석",
 23:"강봉균 최영현 현용주 김경천 곽경부 임철식 김영균",
 24:"변철환 양경필 한재익 허석 현경훈 오진안 김대익 한대복 고상범 변민수 오성진 오승훈 박중후 김영주 강인수 강언식 양윤구 박종국 김덕련 조승균",
 25:"윤철선 현광식 김신 김철우 강우준 임부훈 권태욱 김석훈 부용출 이차건 조명호 부군필 현권수 김창남 최창욱",
 26:"강용고 김유룡 문봉준 정종수 임성종 문정환 강용원 고수철 이창학 백상철 강경돈 김정준 고동준 홍성철 박성복 김성환",
 27:"강희석 임정홍 박영지 박원배 정우철 임병식 한유용 박성필 원용필",
 28:"김남현 문성만 오진석 김태영 양기봉 양승익 이종인 이승용 이동철",29:"김창석 양해용 박성익 현석한 임정만",
 30:"장은식 정부 장원영 한종생 김성종 김동만 이경수 고경택 고경남",
 31:"백승태 오상욱 양상우 김남형 김형근 송현우 임재현 김상림 고동완 강필규 김호영 현승훈",
 32:"김용우 백종학 신용운 이성훈 김형남 전창범 이용석 고태호",33:"박시옥 고용호 이상섭",34:"장창용 손지효",35:"한승진 송기택",
 36:"김용철 문호진 변성찬",37:"김정태 고덕훈",38:"변동진",39:"허제정 오태경 김은관 양윤철",42:"김동진 지상원",43:"서영남",48:"고동효",50:"장준호"}
T30 = {
 17:"현창희",23:"홍성모 곽경부",24:"현승철 박성준 문성환 윤권중",27:"홍경우 김수오 김종익",
 29:"주영훈 조훈 강기탁 고정용 문영찬 김재훈 손찬익 박상준",30:"송시경 김봉주 강경호 이종협 고흥범",33:"고용호",
 34:"이충식 윤보식 부진택 김인식 정성학 권순현 문유철 박시범 문지환 문재식 김신권 홍경훈",38:"진상형",42:"장규방"}
T50 = {
 14:"허기호",22:"양진호",24:"문정환 고성필 김봉철 현윤종 김태성 박승남 김동현",25:"오지만",26:"송형관",
 28:"김용범 백범진 이우석 고동현 고원국 한홍권 김영범 강상염",29:"김일범 정기훈 허성우 이영언 부경훈",
 30:"김대성 양기철 김근홍",31:"현요안 고승우",32:"허민구 송남진",34:"손찬국",37:"김태호 장만근",38:"이승훈",42:"양문혁",43:"현준영",48:"좌시훈",53:"윤종훈"}
UNKNOWN = ["김동균"]   # 내지: "? 김동균 1986년(5.7)" — 기수 확인 필요 (30만원 단계, 1~19회기 칸)
TIERS = [(T20, 236), (T30, 38), (T50, 39)]   # 30만원 단계는 기수 미확인 1명을 더해 39명

def tally():
    per = {}
    for t, _ in TIERS:
        for g, names in t.items():
            for n in names.split():
                per.setdefault(g, []).append(n)
    return per

def build():
    per = tally()
    total = sum(len(v) for v in per.values()) + len(UNKNOWN)
    assert total == 314, total
    assert sum(len(v.split()) for v in T20.values()) == 236
    assert sum(len(v.split()) for v in T30.values()) + len(UNKNOWN) == 39
    assert sum(len(v.split()) for v in T50.values()) == 39
    bands = [("1~19회", 1, 19), ("20~29회", 20, 29), ("30회 이후", 30, 99)]
    groups = []
    for label, a, b in bands:
        rows = []
        n = 0
        for g in sorted(k for k in per if a <= k <= b):
            names = sorted(per[g])
            n += len(names)
            rows.append('<div class="lf-row" data-t="%d회 %s"><b>%d회<small>(%d명)</small></b><span>%s</span></div>' % (g, " ".join(names), g, len(names), ", ".join(names)))
        groups.append('<details class="lf-g" open><summary>%s <small>%d명</small></summary>%s</details>' % (label, n, "\n".join(rows)))
    groups.append('<details class="lf-g" open><summary>기수 확인 중 <small>%d명</small></summary><div class="lf-row" data-t="기수 확인 중 %s"><b>?<small>(%d명)</small></b><span>%s</span></div></details>' % (len(UNKNOWN), " ".join(UNKNOWN), len(UNKNOWN), ", ".join(UNKNOWN)))
    dec = [("1~10회", 1, 10), ("11~20회", 11, 20), ("21~30회", 21, 30), ("31~40회", 31, 40), ("41~50회", 41, 50), ("51회 이후", 51, 99)]
    dd = [[l, sum(len(v) for k, v in per.items() if a <= k <= b)] for l, a, b in dec]
    top = sorted(((len(v), k) for k, v in per.items()), reverse=True)[:3]
    return "\n".join(groups), dd, top

CSS = """
.lf-search{display:block;width:100%;font:inherit;font-size:19px;padding:12px 16px;border:2px solid var(--blue);border-radius:12px;background:var(--bg);color:var(--ink);margin:10px 0 6px}
.lf-g{background:var(--card);border-radius:12px;padding:6px 16px;margin:10px 0}
.lf-g summary{font-size:20px;font-weight:800;padding:10px 0;cursor:pointer}.lf-g summary small{font-weight:500;color:var(--soft);font-size:16px}
.lf-row{display:flex;gap:12px;padding:8px 0;border-top:1px solid var(--line);font-size:18px;line-height:1.65}
.lf-row b{flex:none;width:78px;color:var(--blue)}.lf-row b small{display:block;font-weight:400;font-size:13px;color:var(--soft)}
.lf-row span{flex:1}.lf-row mark{background:#ffe08a;color:inherit;border-radius:3px;padding:0 2px}
.lf-row[hidden]{display:none}.lf-none{padding:12px 4px;color:var(--soft);font-size:17px}
"""

def section(groups, top):
    t1, t2, t3 = top
    return f'''<section id="life" style="padding-top:26px">
<h2 class="part">평생회비</h2>
<p class="lead">평생회비를 내 주신 동문 여러분, 고맙습니다. 일고인 축제의 날 내지 45·46쪽 자료이며 2026년 4월 30일 기준입니다.</p>
<div class="tiles">
 <div class="tile"><div class="l">평생회비 납부 동문</div><div class="v">314<small>명</small></div><div class="s">20만원 236명 · 30만원 39명 · 50만원 39명</div></div>
 <div class="tile"><div class="l">현재 잔액</div><div class="v">4,949<small>만원</small></div><div class="s">정기예금 4,499만 + 보통예금 450만</div></div>
 <div class="tile"><div class="l">회관 건립 기금</div><div class="v">1,000<small>만원</small></div><div class="s">2024년 12월 12일 전달</div></div>
 <div class="tile"><div class="l">가장 많은 기수</div><div class="v">{t1[1]}회<small></small></div><div class="s">{t1[0]}명 · 그다음 {t2[1]}회 {t2[0]}명, {t3[1]}회 {t3[0]}명</div></div>
</div>
<h2 style="margin-top:26px;font-size:21px">회비 단계별 납부 인원</h2>
<p class="lead">평생회비는 2022년 30만 원, 2023년 1월 14일 이사회부터 50만 원으로 조정되었습니다.</p>
<div class="chart big" id="lf1"></div>
<h2 style="margin-top:26px;font-size:21px">기수대별 납부 인원 <small style="font-size:15px;font-weight:400;color:var(--soft)">(기수 확인 중 1명 제외)</small></h2>
<div class="chart big" id="lf2"></div>
<h2 style="margin-top:26px;font-size:21px">평생회비 잔액 흐름</h2>
<div class="chart big" id="lf3"></div>
<p class="note">20만 원 단계 마지막 잔액 2,392만 원, 2022년 말 3,575만 원, 2026년 4월 30일 4,949만 원(회관 건립 기금 1,000만 원을 낸 뒤)입니다. 이자가 포함된 금액입니다.</p>
<h2 style="margin-top:26px;font-size:21px">납부해 주신 동문 명단</h2>
<p class="lead">기수 순서이며, 같은 기수 안에서는 가나다 순입니다. 이름이나 기수(예: 24회)를 입력하면 찾아 줍니다.</p>
<input class="lf-search" id="lfq" type="search" placeholder="이름 또는 기수로 찾기" aria-label="평생회비 납부 동문 찾기" autocomplete="off">
<div id="lfl">
{groups}
<p class="lf-none" id="lfn" hidden>찾는 분이 없습니다. 내지에 빠졌거나 이름이 다르면 총동문회 사무국으로 알려 주세요.</p>
</div>
<p class="note">1996~2005년 20만 원 납부자는 일부 빠져 있어 자료를 모으는 중입니다. 이름·기수에 잘못이 있으면 총동문회 사무국으로 알려 주세요. 내지와 같은 자료입니다.</p>
</section>

'''

SCRIPT = '''<script>
(function(){
const DEC=%s;
function d(){["lf1","lf2","lf3"].forEach(i=>{const e=document.getElementById(i);if(e)e.innerHTML=""});
 vb2("lf1",[["20만원",236,"2006~2021"],["30만원",39,"2022"],["50만원",39,"2023~",1]],"명",true);
 hb2("lf2",DEC,"명");
 vb2("lf3",[["20만원 단계",2392,"끝 무렵"],["2022년 말",3575,"30만원 단계"],["2026.4.30",4949,"지금",1]],"만",true)}
d();let w=innerWidth;addEventListener("resize",()=>{if(Math.abs(innerWidth-w)>40){w=innerWidth;d()}});
const q=document.getElementById("lfq"),rows=[].slice.call(document.querySelectorAll(".lf-row")),none=document.getElementById("lfn");
const orig=rows.map(r=>r.querySelector("span").textContent);
q.addEventListener("input",()=>{const k=q.value.trim().replace(/\\s+/g," ");let hit=0;
 rows.forEach((r,i)=>{const sp=r.querySelector("span");let ok=!k;
  if(k){const m=/^(\\d+)\\s*회?$/.exec(k);ok=m?r.dataset.t.indexOf(m[1]+"회 ")==0:r.dataset.t.indexOf(k)>=0}
  r.hidden=!ok;if(ok)hit++;
  sp.innerHTML=orig[i];if(k&&ok&&!/^\\d+\\s*회?$/.test(k)&&!/[<>&]/.test(k)){sp.innerHTML=orig[i].split(k).join("<mark>"+k+"</mark>")}});
 document.querySelectorAll(".lf-g").forEach(g=>{g.hidden=k&&!g.querySelector(".lf-row:not([hidden])");if(k)g.open=true});
 none.hidden=!k||hit>0});
})();
</script>
'''

def add_lifetime(h):
    if 'id="life"' in h:
        return h
    groups, dd, top = build()
    assert 'id="dues"' in h and '<h2 class="part" id="manman"' in h, "연회비·만만장학금 칸을 찾지 못함"
    h = h.replace('<h2 class="part" id="manman"', section(groups, top) + '<h2 class="part" id="manman"', 1)
    a = '<a href="#dues">연회비</a>'
    assert a in h
    h = h.replace(a, a + '<a href="#life">평생회비</a>', 1)
    h = h.replace("</style>\n</head>", CSS + "</style>\n</head>", 1) if "</style>\n</head>" in h else h.replace("</head>", "<style>" + CSS + "</style></head>", 1)
    i = h.rindex("</body>")
    h = h[:i] + SCRIPT % json.dumps(dd, ensure_ascii=False) + h[i:]
    h = h.replace("졸업생 수, 역대 회장, 연회비, 만만장학금까지.", "졸업생 수, 역대 회장, 연회비, 평생회비, 만만장학금까지.", 1)
    return h

if __name__ == "__main__":
    for p in sys.argv[1:]:
        s = open(p, encoding="utf-8").read()
        o = add_lifetime(s)
        open(p, "w", encoding="utf-8").write(o)
        print(p, "추가됨" if o != s else "이미 있음")
