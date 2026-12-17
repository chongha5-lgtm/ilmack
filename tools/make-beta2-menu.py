#!/usr/bin/env python3
"""연습판2(beta2/): 연습판(beta/)을 5개 메뉴로 묶어 비교용으로 만든다.
beta/index.html 은 건드리지 않는다. 연습판이 바뀌면 이 스크립트를 다시 돌리면 된다.
사용: python3 tools/make-beta2-menu.py
"""
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
s = (root/'beta/index.html').read_text(encoding='utf-8')

# 1) 구역 잘라 내기
pat = re.compile(r'<section class="band[^"]*" id="(\w+)".*?</section>', re.S)
secs = {m.group(1): m.group(0) for m in pat.finditer(s)}
first, last = s.index(secs['greet']), s.index(secs['end'])
head, tail = s[:first], s[last:]

# 2) 5개 묶음 순서
order = ['greet','year','org','dept','festival','school','grad',      # 1 올해 소식
         'ourstory','rep','hist',                                      # 2 영상·사진첩
         'pride',                                                      # 3 자랑스러운 일고인
         'class','people',                                             # 4 기수·동문 소식
         'give','heart']                                               # 5 총동문회 안내
assert set(order) | {'end'} == set(secs), set(secs) ^ (set(order) | {'end'})
body = ''.join(secs[k] + '\n\n' for k in order)

# 3) 영상·사진첩 첫 칸 제목, 총동문회 안내에 자료실 링크
body = body.replace('<h2>우리들의 一脈</h2><p>그때의 우리, 오늘의 우리.',
                    '<h2>一脈의 사람들</h2><p>그때의 우리, 오늘의 우리.', 1)
body = body.replace('<h2>장학과 나눔</h2>', '<h2>총동문회 안내 · 장학과 나눔</h2>', 1)
body = body.replace('만만장학금 현황 자세히 보기 ›</a></p>',
    '만만장학금 현황 자세히 보기 ›</a> <a class="vbtn ghost-link" href="archive/" style="margin-left:8px">총동문회 자료실 (회비·졸업생 수·역대 회장) ›</a></p>', 1)

# 4) 위쪽 메뉴 5개
nav = ('<nav id="menu" aria-label="장 바로가기"><div class="wrap">'
       '<a href="#greet">올해 소식</a><a href="#ourstory">영상·사진첩</a><a href="#pride">자랑스러운 일고인</a>'
       '<a href="#class">기수·동문 소식</a><a href="#give">총동문회 안내</a></div></nav>')
head = re.sub(r'<nav id="menu".*?</nav>', nav, head, count=1, flags=re.S)

# 5) beta2/ 에서도 beta/ 의 그림·링크가 열리게 base 지정 + #링크는 직접 이동
head = head.replace('<head>', '<head>\n<base href="/ilmack/beta/">\n<meta name="robots" content="noindex,nofollow">', 1)
fix = ('<script>document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest(\'a[href^="#"]\');'
       'if(!a)return;var t=document.getElementById(a.getAttribute("href").slice(1));if(t){e.preventDefault();t.scrollIntoView({behavior:"smooth"})}});</script>')
notice = '<div style="background:#fff3cd;color:#5c4400;text-align:center;padding:8px 12px;font-size:16px;font-weight:700">연습판2 · 메뉴 5개 시안입니다 (비교용)</div>'
head = re.sub(r'(<body[^>]*>)', r'\1' + notice, head, count=1)
tail = tail.replace('</body>', fix + '</body>', 1)

(root/'beta2/index.html').write_text(head + body + tail, encoding='utf-8')
print('beta2/index.html 만듦', len(head+body+tail))
