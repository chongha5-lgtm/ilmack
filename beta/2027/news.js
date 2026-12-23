// 2027 소식 자료. 소식이 생기면 이 목록에 한 줄(카드 하나)씩 추가합니다.
// kind: "notice"=앞으로 있을 일(알림소식, 날짜가 지나면 알림에서 빠짐) / "record"=끝난 일(기록)
// cat: 총동문회 | 모교 | 기수 | 기타 | 축제   sec(기록 꼭지): alumni(동문회소식) school(모교소식) etc(기타소식) festival(축제)
// img: 카드 대표 사진(가로 원본 그대로) / photos: 눌렀을 때 작은 창에 보이는 사진(최대 4장) / cn: 알림소식 카드뉴스 이미지 파일(새 창 맨 위에 보임)
// apply: "신청·문의" 버튼이 필요한 공지에만 주소를 적습니다(예: apply:"https://..."). 없으면 버튼이 보이지 않습니다. applyLabel로 글자도 바꿀 수 있습니다.
// gisu: 기수 공지는 숫자만 적으면(예: gisu:38) 카톡 복사 문구 제목 앞에 [38회]가 붙습니다.
// link: 카톡 복사 글에 넣을 주소(없으면 소식지 첫 화면). linkFrom~linkTo(한국시간)가 있으면 그 시간에만 이 주소가 쓰이고, 지나면 저절로 기본 주소로 돌아갑니다. 시연용으로 정기총회에만 연습판 공지 주소를 넣어 둠 → 화요일에 되돌리기.
// of: 이 기록이 어떤 공지의 후기인지(공지 제목). 후기가 올라오면 지난 공지 옆에 "후기 있음"이 보입니다.
// cns: 공지 카드뉴스·포스터 여러 장(최대 4장). 새 창에서 옆으로 넘겨 봅니다.
// id: 공지마다 바뀌지 않는 이름(영문·숫자). 공지 주소가 ?id=이름 이 되어 소식이 늘어도 주소가 안 바뀝니다. 새 공지는 꼭 id를 적고, 순서는 건드리지 말고 아래쪽 예시 앞에 추가하세요.
// addr: 지도 검색에 쓸 주소(없으면 장소 이름으로 찾음). agenda: 안건 한 줄. doc: 공문 사진 경로(예: "2027/img/doc_xxx.jpg"). 민감한 공지(건물 매입 등)는 agenda·doc을 넣지 않습니다.
// noopen:true: 목록에는 날짜·시간·장소만 보이고 눌러도 열리지 않음(상세 주소·카톡 공유 페이지도 없음). 다시 열려면 이 줄만 지우면 됩니다.
// ex:true 는 "예시" 표시(모양 확인용). 진짜 소식에서는 지웁니다.
window.NEWS=[
{id:"general",kind:"notice",cat:"총동문회",date:"2027-01-23",cn:"2027/img/cn_27_general.jpg?v=2",sn:"정기총회",t:"2027 정기총회 및 신년하례회",place:"메종글래드 호텔",time:"오후 6시",link:"https://chongha5-lgtm.github.io/ilmack/beta/2027/notice/view/?id=0",linkFrom:"2026-12-21T13:00:00+09:00",linkTo:"2026-12-21T15:00:00+09:00",sum:"2027년 1월 23일(토) 오후 6시, 메종글래드 호텔에서 열립니다.",body:"정기총회와 신년하례회 안내입니다."},
{id:"graduation",kind:"notice",cat:"모교",date:"2027-01-05",cn:"2027/img/cn_27_graduation.jpg?v=3",cns:["2027/img/cn_27_graduation.jpg?v=3","2027/img/inv_70_graduation.jpg"],time:"오전 10시",sn:"졸업식",t:"제70회 졸업식 참석 안내",place:"제주제일고 청룡관(체육관)",sum:"제주제일고 제70회 졸업식이 2027년 1월 5일(화) 오전 10시에 열립니다.",body:"70기 졸업생 392명의 새 출발을 함께 축하해 주세요. 학교 초청장은 위 카드 옆 장으로 넘겨 보세요."},
{id:"festival",kind:"notice",cat:"축제",date:"2027-05-16",cn:"2027/img/cn_27_festival.jpg?v=2",sn:"축제",t:"제46회 일고인 축제의 날",place:"제주제일고 운동장",sum:"2027년 5월 16일(일). 3월 말부터 준비 소식이 올라옵니다.",body:"축제 일정, 기수별 천막, 경품, 봉사 안내가 이곳에 올라옵니다."},
{id:"board-1229",noopen:true,kind:"notice",cat:"총동문회",date:"2026-12-29",cn:"2027/img/cn_26_board.jpg?v=2",sn:"임시총회",t:"임시 이사회 총회 개최공고",place:"제주이어도지역자활센터 2층",addr:"제주 제주시 도남로7길 40",time:"오후 6시 30분",sum:"2026년 12월 29일(화) 오후 6시 30분, 제주이어도지역자활센터 2층에서 임시 이사회·총회가 열립니다.",body:"안건은 회원 단톡방 공고문을 참고해 주세요."},
{id:"class34-0110",kind:"notice",cat:"기수",gisu:34,date:"2027-01-10",cn:"2027/img/cn_27_class34.jpg?v=1",cns:["2027/img/cn_27_class34.jpg?v=1","2027/img/poster_34_general.jpg?v=2"],sn:"34회 총회",t:"정기총회 및 회장 이·취임식",place:"오페라인제주 스튜디오",addr:"제주시 애월읍 무수천길 5-5",time:"오후 6시 30분",sum:"제주제일고 34회 동창회 정기총회 및 회장 이·취임식이 2027년 1월 10일(일) 오후 6시 30분에 열립니다. (체육대회 주관기수)",body:"이임 부진택 회장, 취임 강용덕 회장. 카드를 옆으로 밀면 포스터가 나와요.",agenda:"1부 정기총회 · 2부 회장 이·취임식 · 3부 만찬"},
{ex:1,kind:"record",sec:"alumni",cat:"총동문회",date:"2027-01-08",img:"img/fest1.jpg",photos:["img/fest1.jpg","img/fest4.jpg","img/fest5.jpg","img/fest6.jpg"],t:"신년 첫 회장단 회의 (기록 예시)",place:"총동문회 사무국",sum:"끝난 행사는 사진과 후기로 기록합니다.",body:"행사 뒤 사진과 후기가 들어갑니다."},
{ex:1,kind:"record",sec:"school",cat:"모교",date:"2027-03-02",img:"img/jan4p.jpg",photos:["img/jan4p.jpg","img/jan24.jpg"],t:"입학식 축하 현수막 (기록 예시)",place:"모교",sum:"모교 소식은 행사 뒤 기록으로 올립니다.",body:"사진과 후기가 들어갑니다."},
{ex:1,kind:"record",sec:"etc",cat:"기타",date:"2027-04-10",img:"img/apr9.jpg",photos:["img/apr9.jpg"],t:"장학기금 기탁 (기록 예시)",place:"총동문회 사무국",sum:"장학과 나눔, 동문 동정, 동호회 모임 소식입니다.",body:"사진과 후기가 들어갑니다."},
{ex:1,kind:"record",sec:"festival",cat:"축제",date:"2027-03-25",img:"img/fest5.jpg",photos:["img/fest5.jpg","img/fest6.jpg","img/fest4.jpg"],t:"축제 준비 1차 점검 (기록 예시)",place:"총동문회 사무국",sum:"축제 관련 소식(준비·당일·후기)을 한곳에 모읍니다.",body:"축제 준비 과정이 들어갑니다."},
{ex:1,kind:"record",sec:"alumni",cat:"기수",of:"26회 동기회 신년 하례 및 정기 모임",date:"2027-01-16",img:"img/fest4.jpg",photos:["img/fest4.jpg","img/fest5.jpg","img/fest6.jpg","img/fest1.jpg"],t:"26회 동기회 신년 하례 및 정기 모임 (후기)",place:"제주시 (예시)",sum:"26회 동문들의 새해 첫 만남, 현장 사진입니다.",body:"행사가 끝나면 같은 행사가 기록 카드로 이어집니다. 사진 최대 4장과 짧은 후기가 들어갑니다."}
];
