// 연습판 시뮬레이션: 주소 끝에 ?today=2027-02-01 을 붙이면 "그날이 오늘"인 것처럼 보여줍니다.
(function(){
 var q=new URLSearchParams(location.search),t=null/* 날짜 시뮬레이션은 뺌: 항상 오늘 날짜 */,real=new Date().toISOString().slice(0,10);
try{if(localStorage.getItem("noex")==="1"){var st=document.createElement("style");st.textContent=".ex,.exn{display:none!important}.demo{display:none!important;position:fixed!important;top:0;left:0;right:0;z-index:99999;box-shadow:0 6px 20px rgba(0,0,0,.35)}.demo.open{display:block!important}#beta-badge{display:none!important}#devb{position:fixed;right:4px;top:4px;z-index:99998;width:26px;height:26px;border:0;border-radius:50%;padding:0;background:rgba(60,60,60,.45);color:#fff;font:700 13px/26px sans-serif;text-align:center;cursor:pointer}";document.head.appendChild(st)}}catch(e){}
 window.addEventListener("load",function(){try{if(localStorage.getItem("noex")!=="1")return;var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),n,L=[];while(n=w.nextNode())if(/\s*\((기록 )?예시\)/.test(n.textContent))L.push(n);L.forEach(function(x){x.textContent=x.textContent.replace(/\s*\((기록 )?예시\)/g,"")})}catch(e){}});
 window.SIM=/^\d{4}-\d{2}-\d{2}$/.test(t||"");window.TODAY=window.SIM?t:real;
 document.addEventListener("DOMContentLoaded",function(){
  var bar=document.querySelector(".demo .wrap");if(!bar)return;
  var days=[["실제 오늘",""],["1월 10일 (행사 전)","2027-01-10"],["1월 20일 (행사 후)","2027-01-20"],["3월 1일","2027-03-01"],["5월 20일 (축제 뒤)","2027-05-20"]];
  var h='<div class="simbar"><b>날짜 시뮬레이션</b> 오늘이 → ';
  days.forEach(function(d){var on=(d[1]===""&&!window.SIM)||d[1]===t;h+='<a href="'+(d[1]?'?today='+d[1]:location.pathname+(location.search.replace(/[?&]today=[^&]*/,"").replace(/^&/,"?")))+'"'+(on?' class="on"':"")+'>'+d[0]+'</a>';});
  var nx=false;try{nx=localStorage.getItem("noex")==="1"}catch(e){}
  h+='<a href="#" id="noexb"'+(nx?' class="on"':"")+'>'+(nx?"예시 표시 보기":"실제 모습 보기")+'</a>';
  h+=(window.SIM?' <span>(지금 보는 날짜: '+t+')</span>':"")+'</div>';
  bar.insertAdjacentHTML("beforeend",h);
  var nb=document.getElementById("noexb");if(nb)nb.addEventListener("click",function(e){e.preventDefault();try{localStorage.setItem("noex",nx?"0":"1")}catch(x){}location.reload()});
  if(nx){document.body.classList.add("noex");var dm=document.querySelector(".demo"),bt=document.createElement("button");bt.id="devb";bt.type="button";bt.textContent="⚙";bt.title="연습판 도구";bt.onclick=function(){var o=dm.classList.toggle("open");bt.textContent=o?"✕":"⚙"};document.body.appendChild(bt)}
 });
 window.addEventListener("load",function(){
  if(!window.SIM)return;
  document.querySelectorAll("a[href]").forEach(function(a){
   var h=a.getAttribute("href");if(!h||/^(#|http|mailto|javascript)/.test(h)||/archive/.test(h)||/today=/.test(h))return;
   if(a.closest(".simbar"))return;
   var u=new URL(h,location.href);u.searchParams.set("today",t);a.setAttribute("href",u.pathname+u.search+u.hash);
  });
 });
})();
