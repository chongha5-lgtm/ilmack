/* 2027 방문 통계 (관리자용). 동문 화면에는 아무것도 보이지 않습니다.
   동문들이 보는 주소(github.io)에서만 세고, 그 밖의 주소·내 컴퓨터에서는 세지 않습니다.
   GoatCounter(쿠키·개인정보 수집 없음). 이름·전화번호·비밀번호·글 내용은 보내지 않고, 아래 고정 이름표만 보냅니다.
   올리는 곳별 구분: 주소 끝에 ?ref=yt(유튜브) sh(쇼츠) ig(인스타) kt(단톡방) */
(function(){
  var GC="ilmack38";
  if(!/github\.io$/.test(location.hostname)||/\/beta(\/|$)/.test(location.pathname))return;
  window.goatcounter={};
  var s=document.createElement("script");s.async=true;s.src="https://gc.zgo.at/count.js";
  s.setAttribute("data-goatcounter","https://"+GC+".goatcounter.com/count");
  document.head.appendChild(s);
  var q=[];
  function ev(path,title){
    if(window.goatcounter&&window.goatcounter.count)window.goatcounter.count({path:path,title:title,event:true});
    else q.push([path,title]);
  }
  s.onload=function(){while(q.length){var x=q.shift();ev(x[0],x[1]);}};
  // 어디서 왔나: ?ref= 표시 (한 번 방문에 한 번만)
  var from={yt:"유튜브",sh:"쇼츠",ig:"인스타",kt:"단톡방"};
  try{
    var r=new URLSearchParams(location.search).get("ref");
    if(r&&from[r]){sessionStorage.setItem("gcref",r);}
    var k=sessionStorage.getItem("gcref");
    if(k&&from[k]&&!sessionStorage.getItem("gcref_sent")){sessionStorage.setItem("gcref_sent","1");ev("유입: "+from[k],"올린 곳: "+from[k]);}
  }catch(_){}
  // 단추 누른 횟수 (글자 내용은 보내지 않고 고정 이름만 보냄)
  var kinds=[
    ["text",/영상\s*보기/,"버튼: 영상 보기"],
    ["text",/기사\s*보기/,"버튼: 기사 보기"],
    ["href",/(^|\/)post\/?(\?|#|$)/,"버튼: 올리기"],
    ["href",/(^|\/)archive\/?(\?|#|$)/,"버튼: 자료실"],
    ["href",/(^|\/)video\/?(\?|#|$)/,"버튼: 영상실"],
    ["href",/(^|\/)class\/39\/?(\?|#|$)/,"버튼: 기수 소식지"],
    ["href",/(^|\/)notice\/?(\?|#|$)/,"버튼: 알림소식"]
  ];
  document.addEventListener("click",function(e){
    var el=e.target.closest&&e.target.closest("a,button");
    if(!el)return;
    var h=el.getAttribute("href")||"",t=(el.textContent||"").replace(/\s+/g," ");
    for(var i=0;i<kinds.length;i++){
      var k=kinds[i];
      if(k[1].test(k[0]==="href"?h:t)){ev(k[2],k[2]);return;}
    }
  },true);
})();
