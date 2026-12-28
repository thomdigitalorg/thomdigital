(function(){
 var q=/[?&]ny=(\w+)/.exec(location.search),force=q&&q[1]==='1';
 var d=new Date();
 if(!force&&!(d.getFullYear()===2026&&d.getMonth()===11&&d.getDate()>=28||d.getFullYear()===2027&&d.getMonth()===0&&d.getDate()<10))return;
 try{if(!force&&localStorage.getItem('ny27'))return;}catch(e){}
 var L=(document.documentElement.lang||'en').slice(0,2);
 var TT={
  en:{h:'Happy New Year',p:'Thank you for visiting Thom Digital in 2026. Here is to a good 2027 for you and your business.',b:'Close',x:'Close message'},
  fr:{h:'Bonne année',p:'Merci de votre visite chez Thom Digital en 2026. Nous vous souhaitons une belle année 2027, à vous et à votre entreprise.',b:'Fermer',x:'Fermer le message'},
  es:{h:'Feliz año nuevo',p:'Gracias por visitar Thom Digital en 2026. Le deseamos un buen 2027 a usted y a su negocio.',b:'Cerrar',x:'Cerrar mensaje'},
  pt:{h:'Feliz ano novo',p:'Obrigado por visitar a Thom Digital em 2026. Desejamos um bom 2027 para si e para o seu negócio.',b:'Fechar',x:'Fechar mensagem'}
 };
 var T=TT[L]||TT.en;
 function decided(){try{return localStorage.getItem('tdc')!==null;}catch(e){return true;}}
 function build(){
  var css=document.createElement('link');css.rel='stylesheet';css.href='/ny.css';document.head.appendChild(css);
  var o=document.createElement('div');o.className='ny';o.setAttribute('role','dialog');o.setAttribute('aria-modal','true');o.setAttribute('aria-labelledby','ny-h');
  var dots=[[8,12,7],[84,18,5],[16,70,5],[90,62,8],[48,6,4],[93,88,4]].map(function(a){return '<i aria-hidden="true" style="left:'+a[0]+'%;top:'+a[1]+'%;width:'+a[2]+'px;height:'+a[2]+'px"></i>';}).join('');
  o.innerHTML='<div class="ny-card"><button type="button" class="ny-x" aria-label="'+T.x+'">&times;</button><div class="ny-top">'+dots+'<img src="/img/thom-digital-mark-white-transparent.png" alt="" width="588" height="384"><span class="ny-yr">2027</span><h2 id="ny-h">'+T.h+'</h2></div><div class="ny-bd"><p>'+T.p+'</p><button type="button" class="ny-btn">'+T.b+'</button></div></div>';
  document.body.appendChild(o);
  var prev=document.activeElement,btn=o.querySelector('.ny-btn');
  function close(){
   o.classList.remove('on');document.removeEventListener('keydown',key);
   try{if(!force)localStorage.setItem('ny27','1');}catch(e){}
   setTimeout(function(){if(o.parentNode)o.parentNode.removeChild(o);},300);
   try{if(prev&&prev.focus)prev.focus();}catch(e){}
  }
  function key(e){
   if(e.key==='Escape')close();
   if(e.key==='Tab'){var f=o.querySelectorAll('button,a');var a=f[0],z=f[f.length-1];
    if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus();}
    else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus();}}
  }
  o.querySelector('.ny-x').addEventListener('click',close);
  btn.addEventListener('click',close);
  o.addEventListener('click',function(e){if(e.target===o)close();});
  document.addEventListener('keydown',key);
  requestAnimationFrame(function(){o.classList.add('on');btn.focus();});
 }
 function go(){
  var n=0;
  (function wait(){
   if(decided()||force){setTimeout(build,force?300:4000);return;}
   if(++n<120)setTimeout(wait,1000);
  })();
 }
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
