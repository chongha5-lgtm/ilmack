// 2027 소식 자료. 소식이 생기면 이 목록에 한 줄(카드 하나)씩 추가합니다.
// kind: "notice"=앞으로 있을 일(알림소식, 날짜가 지나면 알림에서 빠짐) / "record"=끝난 일(기록)
// cat: 총동문회 | 모교 | 기수 | 기타 | 축제   sec(기록 꼭지): alumni(동문회소식) school(모교소식) etc(기타소식) festival(축제)
// img: 카드 대표 사진(가로 원본 그대로) / photos: 눌렀을 때 작은 창에 보이는 사진(최대 4장) / cn: 알림소식 카드뉴스 이미지 파일(새 창 맨 위에 보임)
// of: 이 기록이 어떤 공지의 후기인지(공지 제목). 후기가 올라오면 지난 공지 옆에 "후기 있음"이 보입니다.
// cns: 공지 카드뉴스·포스터 여러 장(최대 4장). 새 창에서 옆으로 넘겨 봅니다.
// ex:true 는 "예시" 표시(모양 확인용). 진짜 소식에서는 지웁니다.
window.NEWS=[
{ex:1,kind:"notice",cat:"총동문회",date:"2027-01-15",cn:"2027/img/cn_newyear_greeting.jpg",cns:["2027/img/cn_newyear_greeting.jpg","2027/img/cn_26_newyear.jpg"],t:"2027 신년인사회 및 동문 정기 모임",place:"제주시내 동문회 지정 홀 (추후 상세 공지)",sum:"2027년 1월 15일(금) 저녁 6시 30분. 전 기수 동문과 가족을 초대합니다. 신년 하례식, 2027 일맥 비전 공유, 기수별 만찬.",body:"상세 안내와 참석 신청이 이곳에 들어갑니다. (카드뉴스는 AI로 만든 예시 이미지입니다.)"},
{ex:1,kind:"notice",cat:"모교",date:"2027-02-12",t:"모교 졸업식 참석 안내",place:"모교 강당 (예시)",sum:"졸업생 축하와 후배 격려를 위해 동문 참석을 부탁드립니다.",body:"참석 방법과 시간 안내가 들어갑니다."},
{ex:1,kind:"notice",cat:"기수",date:"2027-01-15",cn:"2027/img/cn_26_newyear.jpg",t:"26회 동기회 신년 하례 및 정기 모임",place:"제주시 (예시)",sum:"26회 동문들의 새해 첫 만남입니다. 더 많은 현장 사진은 소식지에서 확인하세요.",body:"기수 행사 안내가 들어갑니다. (카드뉴스·사진은 AI로 만든 예시 이미지입니다.)"},
{ex:1,kind:"notice",cat:"축제",date:"2027-05-16",t:"제46회 일고인 축제의 날",place:"모교 운동장 (예시)",sum:"3월 말부터 준비 소식이 올라옵니다.",body:"축제 일정, 기수별 천막, 경품, 봉사 안내가 들어갑니다."},
{ex:1,kind:"record",sec:"alumni",cat:"총동문회",date:"2027-01-08",img:"img/fest1.jpg",photos:["img/fest1.jpg","img/fest4.jpg","img/fest5.jpg","img/fest6.jpg"],t:"신년 첫 회장단 회의 (기록 예시)",place:"총동문회 사무국",sum:"끝난 행사는 사진과 후기로 기록합니다.",body:"행사 뒤 사진과 후기가 들어갑니다."},
{ex:1,kind:"record",sec:"school",cat:"모교",date:"2027-03-02",img:"img/jan4p.jpg",photos:["img/jan4p.jpg","img/jan24.jpg"],t:"입학식 축하 현수막 (기록 예시)",place:"모교",sum:"모교 소식은 행사 뒤 기록으로 올립니다.",body:"사진과 후기가 들어갑니다."},
{ex:1,kind:"record",sec:"etc",cat:"기타",date:"2027-04-10",img:"img/apr9.jpg",photos:["img/apr9.jpg"],t:"장학기금 기탁 (기록 예시)",place:"총동문회 사무국",sum:"장학과 나눔, 동문 동정, 동호회 모임 소식입니다.",body:"사진과 후기가 들어갑니다."},
{ex:1,kind:"record",sec:"festival",cat:"축제",date:"2027-03-25",img:"img/fest5.jpg",photos:["img/fest5.jpg","img/fest6.jpg","img/fest4.jpg"],t:"축제 준비 1차 점검 (기록 예시)",place:"총동문회 사무국",sum:"축제 관련 소식(준비·당일·후기)을 한곳에 모읍니다.",body:"축제 준비 과정이 들어갑니다."},
{ex:1,kind:"record",sec:"alumni",cat:"기수",of:"26회 동기회 신년 하례 및 정기 모임",date:"2027-01-16",img:"img/fest4.jpg",photos:["img/fest4.jpg","img/fest5.jpg","img/fest6.jpg","img/fest1.jpg"],t:"26회 동기회 신년 하례 및 정기 모임 (후기)",place:"제주시 (예시)",sum:"26회 동문들의 새해 첫 만남, 현장 사진입니다.",body:"행사가 끝나면 같은 행사가 기록 카드로 이어집니다. 사진 최대 4장과 짧은 후기가 들어갑니다."}
];

try{if(localStorage.getItem("noex")==="1")window.NEWS=window.NEWS.filter(function(x){return !x.ex})}catch(e){}
