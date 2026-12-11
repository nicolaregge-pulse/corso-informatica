"use strict";
/* Motore comune dei 3 percorsi 1INF (italiano, arabo, cinese). Nessuna libreria esterna. */
(function(){
var K=window.K={};
var ALF="ABCDEFGHIJKLMNOPQRSTUVWXYZ";
K.ALF=ALF;
K.T=function(it,ar,zh){return {it:it,ar:ar,zh:zh}};
var T=K.T;
K.tri=function(t){return '<span class="tri"><span class="it" lang="it">'+t.it+'</span><span class="ar" lang="ar" dir="rtl">'+t.ar+'</span><span class="zh" lang="zh-Hans">'+t.zh+'</span></span>'};
K.x=function(s){return '<bdi dir="ltr">'+s+'</bdi>'};
K.el=function(h){var d=document.createElement("div");d.innerHTML=h;return d.firstChild};
K.mischia=function(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t}return a};
K.esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})};
K.cesare=function(t,k){return t.toUpperCase().replace(/[A-Z]/g,function(c){return ALF[(ALF.indexOf(c)+k+260)%26]})};

/* ---------- MD5 in JavaScript puro ---------- */
K.md5=function(str){
  var bytes=new TextEncoder().encode(str);
  function rol(x,n){return (x<<n)|(x>>>(32-n))}
  var Kk=[],S=[7,12,17,22,7,12,17,22,7,12,17,22,7,12,17,22,5,9,14,20,5,9,14,20,5,9,14,20,5,9,14,20,4,11,16,23,4,11,16,23,4,11,16,23,4,11,16,23,6,10,15,21,6,10,15,21,6,10,15,21,6,10,15,21];
  for(var i=0;i<64;i++)Kk[i]=Math.floor(Math.abs(Math.sin(i+1))*4294967296)>>>0;
  var len=bytes.length,total=((len+8)>>6)+1<<6;
  var buf=new Uint8Array(total);buf.set(bytes);buf[len]=0x80;
  var dv=new DataView(buf.buffer);
  dv.setUint32(total-8,(len*8)>>>0,true);dv.setUint32(total-4,Math.floor(len*8/4294967296),true);
  var a0=0x67452301,b0=0xefcdab89,c0=0x98badcfe,d0=0x10325476;
  for(var off=0;off<total;off+=64){
    var M=[];for(var j=0;j<16;j++)M[j]=dv.getUint32(off+j*4,true);
    var A=a0,B=b0,C=c0,D=d0;
    for(var i2=0;i2<64;i2++){
      var F,g;
      if(i2<16){F=(B&C)|(~B&D);g=i2}
      else if(i2<32){F=(D&B)|(~D&C);g=(5*i2+1)%16}
      else if(i2<48){F=B^C^D;g=(3*i2+5)%16}
      else{F=C^(B|~D);g=(7*i2)%16}
      F=(F+A+Kk[i2]+M[g])|0;A=D;D=C;C=B;B=(B+rol(F,S[i2]))|0;
    }
    a0=(a0+A)|0;b0=(b0+B)|0;c0=(c0+C)|0;d0=(d0+D)|0;
  }
  var out="";[a0,b0,c0,d0].forEach(function(v){for(var k=0;k<4;k++){out+=("0"+((v>>>(k*8))&255).toString(16)).slice(-2)}});
  return out;
};
K.diff=function(h,ref){if(!ref)return h;var o="";for(var i=0;i<h.length;i++)o+=h[i]!==ref[i]?"<b>"+h[i]+"</b>":h[i];return o};

/* ---------- testi comuni ---------- */
K.S={
 avanti:T("Avanti ▶","التالي ◀","下一步 ▶"),
 giusto:T("Giusto!","صحيح!","对了！"),
 riprova:T("Non è questa. Riprova.","ليست هذه. حاول مرة أخرى.","不对，再试一次。"),
 controlla:T("Controlla","تحقق","检查"),
 chiave:T("Chiave","المفتاح","密钥"),
 ricomincia:T("Ricomincia","ابدأ من جديد","重新开始"),
 tag:{TEORIA:T("Teoria","النظرية","知识"),PROVA:T("Prova","جرّب","练习"),GIOCA:T("Gioca","العب","游戏")},
 punti:T("Punti","النقاط","分数"),
 home:T("Percorsi","المسارات","路线"),
 bravo:T("Bravo! Hai finito il percorso.","أحسنت! أنهيت المسار.","太棒了！你完成了这条路线。")
};
K.mkmsg=function(box){var m=K.el("<div class='msg'></div>");box.appendChild(m);return function(t,ok){m.innerHTML=K.tri(t);m.className="msg "+(ok?"ok":"no")}};
K.P=function(box,t){box.appendChild(K.el("<div class='teo'>"+K.tri(t)+"</div>"))};
K.passo=function(box,t){box.appendChild(K.el("<div class='passo'>"+K.tri(t)+"</div>"))};
K.sch=function(box,h){box.appendChild(K.el("<div class='schema'>"+h+"</div>"))};
/* ---------- invio avanzamento e risposte al prof (best effort, mai bloccante) ----------
   Stesso meccanismo delle altre pagine 1INF: POST no-cors "d=JSON" verso l'indirizzo "invio" di ../verifica/config.json,
   modo "avanzamento" (segnale leggero: va solo nel foglio di riserva dello script). Codice allievo = COGNOME (02bis.2). */
K.txt=function(t){var o=(t&&t.it!==undefined)?t.it:t;return String(o==null?"":o).replace(/<[^>]*>/g,"").replace(/&nbsp;/g," ").replace(/\s+/g," ").trim().slice(0,160)};
K.net={url:"",codice:"",kit:"",passo:0,totale:0,titolo:"",punti:0,sess:Math.random().toString(36).slice(2,8),vivo:false};
K.codiceOk=function(v){v=String(v||"").trim().replace(/\s+/g," ").toUpperCase();return /^[A-ZÀ-ÖØ-Þ][A-ZÀ-ÖØ-Þ' -]{1,23}$/.test(v)?v:""};
K.manda=function(extra){
  try{var n=K.net;if(!n.url||!n.codice)return;
    var d={id:"1inf-"+n.kit,modo:"avanzamento",classe:"1INF",nome:"codice "+n.codice,codice:n.codice,kit:n.kit,
      passo:Math.min(n.passo+1,n.totale),fatti:n.passo,totale:n.totale,titolo_passo:n.titolo,punti:n.punti,sess:n.sess,
      quando:new Date().toISOString(),ora:new Date().toLocaleTimeString("it-IT")};
    for(var k in extra)d[k]=extra[k];
    fetch(n.url,{method:"POST",mode:"no-cors",keepalive:true,headers:{"Content-Type":"application/x-www-form-urlencoded"},body:"d="+encodeURIComponent(JSON.stringify(d))}).catch(function(){});
  }catch(e){}
};
/* una risposta data: domanda, risposta, esito ("giusta"/"sbagliata"), ora */
K.ris=function(dom,ris,ok){try{K.manda({tipo:"risposta",domanda:K.txt(dom),risposta:K.txt(ris),esito:ok?"giusta":"sbagliata",ora_risposta:new Date().toLocaleTimeString("it-IT")})}catch(e){}};
K.chiediCodice=function(){
  var salvato="";try{salvato=localStorage.getItem("c1inf-codice")||""}catch(e){}
  salvato=K.codiceOk(salvato);
  if(salvato){K.net.codice=salvato;return}
  try{
    var b=document.createElement("div");b.id="codice-box";
    b.style.cssText="position:fixed;inset:0;background:rgba(0,0,0,.65);display:flex;align-items:center;justify-content:center;z-index:99999;font:20px system-ui";
    b.innerHTML="<div id='codice-f' style='background:#fff;color:#111;padding:20px;border-radius:14px;max-width:340px;margin:12px'><p><b>Scrivi il tuo COGNOME</b><br>اكتب اسم العائلة · 写下你的姓</p><input id='codice-in' autocomplete='off' autocapitalize='characters' maxlength='24' style='width:100%;font:inherit;padding:8px;box-sizing:border-box'><p id='codice-er' style='color:#b42318;margin:6px 0'></p><button id='codice-ok' style='font:inherit;padding:8px 16px'>Vai ▶</button> <button id='codice-no' style='font:inherit;padding:8px 12px'>Salta</button></div>";
    document.body.appendChild(b);
    function vai(){var c=K.codiceOk(b.querySelector("#codice-in").value);
      if(!c){b.querySelector("#codice-er").textContent="Solo lettere, per esempio ROSSI.";return}
      K.net.codice=c;try{localStorage.setItem("c1inf-codice",c)}catch(e){}b.remove();K.manda({tipo:"inizio"})}
    b.querySelector("#codice-ok").onclick=vai;
    b.querySelector("#codice-in").onkeydown=function(e){if(e.key==="Enter")vai()};
    b.querySelector("#codice-no").onclick=function(){b.remove()};
    setTimeout(function(){try{b.querySelector("#codice-in").focus()}catch(e){}},50);
  }catch(e){}
};
K.avviaInvio=function(kit,N){
  K.net.kit=kit;K.net.totale=N;
  try{fetch("../verifica/config.json?t="+Date.now(),{cache:"no-store"}).then(function(r){return r.json()}).then(function(c){if(c&&typeof c.invio==="string"&&/^https:\/\//.test(c.invio)){K.net.url=c.invio;K.manda({tipo:"inizio"})}}).catch(function(){})}catch(e){}
  K.chiediCodice();
  if(!K.net.vivo){K.net.vivo=true;try{setInterval(function(){if(document.visibilityState==="visible")K.manda({tipo:"battito"})},120000)}catch(e){}}
};
K.btn=function(cl,t,fn){var b=K.el("<button class='btn "+cl+"'>"+K.tri(t)+"</button>");b.onclick=fn;return b};

/* ---------- ruote del cifrario ---------- */
K.ruote=function(box,o){
  o=o||{};var key=o.k||0,ang=key*360/26,step=360/26,rad=Math.PI/180;
  var svg='<svg class="ruote" viewBox="-165 -165 330 330" role="img" aria-label="ruote">'
   +'<circle r="150" fill="#dfe8ff" stroke="#2b6fff" stroke-width="3"/><circle r="112" fill="#fff0d9" stroke="#ff9500" stroke-width="3"/><circle r="80" fill="#fff" stroke="#999" stroke-width="2"/>';
  var i,a,x,y;
  for(i=0;i<26;i++){a=i*step;x=(131*Math.sin(a*rad)).toFixed(1);y=(-131*Math.cos(a*rad)).toFixed(1);
    svg+='<text x="'+x+'" y="'+y+'" dy=".35em" fill="#2b6fff" transform="rotate('+a.toFixed(2)+' '+x+' '+y+')">'+ALF[i]+'</text>'}
  svg+='<g class="gi" id="gi'+Math.random().toString(36).slice(2,7)+'" style="transform:rotate('+(-ang)+'deg)">';
  var gid=svg.match(/id="(gi[a-z0-9]+)"/)[1];
  for(i=0;i<26;i++){a=i*step;x=(96*Math.sin(a*rad)).toFixed(1);y=(-96*Math.cos(a*rad)).toFixed(1);
    svg+='<text x="'+x+'" y="'+y+'" dy=".35em" fill="#c46f00" transform="rotate('+a.toFixed(2)+' '+x+' '+y+')">'+ALF[i]+'</text>'}
  svg+='</g><polygon points="0,-148 -9,-164 9,-164" fill="#ff3b5c"/></svg>';
  var w=K.el("<div></div>");box.appendChild(w);
  w.innerHTML=svg;
  var g=w.querySelector(".gi");
  var kv=K.el("<span class='chiave'></span>");
  var strip=K.el("<div class='strip'></div>");
  var menos=K.el("<button class='btn aran' aria-label='-'>◀ −</button>"),piu=K.el("<button class='btn' aria-label='+'>+ ▶</button>");menos.onclick=function(){mv(-1)};piu.onclick=function(){mv(1)};
  var riga=K.el("<div class='riga'></div>");
  riga.appendChild(menos);
  riga.appendChild(K.el("<span>"+K.tri(K.S.chiave)+"</span>"));riga.appendChild(kv);riga.appendChild(piu);
  w.appendChild(riga);w.appendChild(strip);
  function agg(){kv.textContent=key;g.style.transform="rotate("+(-ang)+"deg)";
    var h="";for(var j=0;j<26;j++)h+="<div><span class='a'>"+ALF[j]+"</span><span class='b'>"+ALF[(j+key)%26]+"</span></div>";strip.innerHTML=h}
  function mv(d){key=(key+d+26)%26;ang+=d*step;agg();o.onKey&&o.onKey(key)}
  agg();
  return {get key(){return key}};
};

/* ---------- compito di cifratura (scrivi la parola) ---------- */
K.compito=function(box,api,o){
  var m=K.mkmsg(box);api.mx&&api.mx(o.pt||3);
  box.appendChild(K.el("<div class='passo'>"+K.tri(o.dom)+"</div>"));
  var inp=K.el("<input type='text' autocomplete='off' autocapitalize='characters' spellcheck='false' maxlength='40'>");
  var fatto=false,err=0;
  var b=K.btn("vio",K.S.controlla,ctrl);
  var riga=K.el("<div class='riga'></div>");riga.appendChild(inp);riga.appendChild(b);box.appendChild(riga);
  inp.onkeydown=function(e){if(e.key==="Enter")ctrl()};
  function ctrl(){if(fatto)return;var v=o.num?inp.value.replace(/\D/g,""):inp.value.toUpperCase().replace(/[^A-Z]/g,"");
    if(v===(o.num?o.atteso:o.atteso.replace(/[^A-Z]/g,""))){fatto=true;api.pt(err?1:(o.pt||3));K.ris(o.dom,inp.value,true);m(K.S.giusto,true);inp.disabled=true;b.classList.add("off");o.ok&&o.ok()}
    else{err++;K.ris(o.dom,inp.value,false);m(K.S.riprova,false)}}
};

/* ---------- serie di compiti generati (gen(r) -> {dom, atteso, num?}) ---------- */
K.serie=function(box,api,o){
  var r=0,area=K.el("<div></div>");
  var inner={pt:function(n){api.pt(n)},mx:function(n){api.mx&&api.mx(n)},done:function(){}};
  if(o.ruote)K.ruote(box,{k:0});
  box.appendChild(area);
  function giro(){var g=o.gen(r);area.innerHTML="";var sub=K.el("<div></div>");area.appendChild(sub);
    sub.appendChild(K.el("<b>"+(r+1)+" / "+o.n+"</b>"));
    K.compito(sub,inner,{dom:g.dom,atteso:g.atteso,num:g.num,pt:o.pt||3,ok:function(){r++;setTimeout(function(){if(r<o.n)giro();else api.done()},1100)}})}
  giro();
};
K.S.vero=K.T("Vero","صحيح","对");K.S.falso=K.T("Falso","خطأ","错");
/* vero/falso: items {q:T, v:true|false, sp:T opz} */
K.vf=function(box,api,items,cfg){
  K.quiz(box,api,items.map(function(i){return {q:i.q,o:[K.S.vero,K.S.falso],ok:i.v?0:1,sp:i.sp,html:i.html}}),{shuffle:false,pt:(cfg&&cfg.pt)||2});
};
/* ---------- minatore di impronte: trova N con MD5(base+N) che inizia per pre ---------- */
K.miner=function(box,api,o){
  var n=0,m=K.mkmsg(box),out=K.el("<div class='md5'>—</div>"),fatto=false;api.mx&&api.mx(o.pt||3);
  var lab=K.el("<div class='passo' style='direction:ltr;text-align:left;font-family:ui-monospace,monospace'></div>");
  box.appendChild(lab);box.appendChild(out);
  function prova(){n++;var h=K.md5(o.base+n);lab.textContent="MD5(\""+o.base+n+"\")";out.textContent=h;return h.indexOf(o.pre)===0}
  function ok(){if(fatto)return;fatto=true;out.innerHTML="<b>"+out.textContent.slice(0,o.pre.length)+"</b>"+out.textContent.slice(o.pre.length);api.pt(o.pt||3);K.ris(T("Minatore: "+o.base+"N con MD5 che inizia per "+o.pre),"N="+n,true);m(T("Trovato! Tentativi: "+n,"وجدتها! عدد المحاولات: "+n,"找到了！尝试次数："+n),true);api.done()}
  var b1=K.btn("vio",T("Prova il numero dopo","جرّب الرقم التالي","试下一个数字"),function(){if(fatto)return;if(prova())ok()});
  box.appendChild(b1);
  if(o.auto){box.appendChild(K.btn("aran",T("Prova da solo, molto veloce","جرّب تلقائيًا بسرعة","自动快速尝试"),function(){if(fatto)return;var h=false;while(!h&&n<2000000)h=prova();if(h)ok()}))}
};
/* ---------- forza bruta ---------- */
K.forza=function(box,api,o){
  var m=K.mkmsg(box),g=K.el("<div class='forza'></div>"),err=0,fatto=false;api.mx&&api.mx(3);
  for(var k=1;k<=25;k++)(function(k){
    var t=K.cesare(o.cifrato,-k);
    var b=K.el("<button class='btn tea'>"+k+": "+t+"</button>");
    b.onclick=function(){if(fatto)return;
      if(k===o.chiave){fatto=true;b.className="btn ver";api.pt(err?1:3);K.ris("Forza bruta: chiave di "+o.cifrato,"chiave "+k,true);m(K.S.giusto,true);api.done()}
      else{err++;K.ris("Forza bruta: chiave di "+o.cifrato,"chiave "+k,false);b.classList.add("off");m(K.S.riprova,false)}};
    g.appendChild(b)})(k);
  box.appendChild(g);
};

/* ---------- ordina i passi ---------- */
K.ordina=function(box,api,items){
  api.mx&&api.mx(4);var m=K.mkmsg(box),n=0,err=0,w=K.el("<div class='opts' style='grid-template-columns:1fr'></div>");
  K.mischia(items.map(function(t,i){return {t:t,i:i}})).forEach(function(c){
    var b=K.el("<button class='btn carta' style='color:var(--ink)'>"+K.tri(c.t)+"</button>");
    b.onclick=function(){
      K.ris("Ordina i passi (posto "+(n+1)+")",c.t,c.i===n);
      if(c.i===n){n++;b.classList.add("fatta");b.insertBefore(K.el("<span class='num'>"+n+"</span>"),b.firstChild);
        if(n===items.length){api.pt(Math.max(1,4-err));m(K.S.giusto,true);api.done()}else m(K.S.giusto,true)}
      else{err++;m(K.S.riprova,false)}};
    w.appendChild(b)});
  box.appendChild(w);
};

/* ---------- quiz a scelta ---------- */
/* items: {q:T, o:[T...], ok:indice, sp:T opz., html:'...' opz.}  cfg:{shuffle:false, pt:2} */
K.quiz=function(box,api,items,cfg){
  cfg=cfg||{};var i=0,prima=true,area=K.el("<div></div>");box.appendChild(area);api.mx&&api.mx((cfg.pt||2)*items.length);
  var cl=["","aran","vio","tea"];
  function dom(){var it=items[i];prima=true;
    area.innerHTML="<b>"+(i+1)+" / "+items.length+"</b>"+(it.html||"")+"<div class='passo' style='font-size:21px'>"+K.tri(it.q)+"</div>";
    var m=K.mkmsg(area),w=K.el("<div class='opts'></div>");area.appendChild(w);
    var os=it.o.map(function(t,k){return {t:t,c:k===it.ok}});
    if(cfg.shuffle!==false)os=K.mischia(os);
    os.forEach(function(o,k){var b=K.el("<button class='btn "+cl[k%4]+"'>"+K.tri(o.t)+"</button>");
      b.onclick=function(){
        K.ris(it.q,o.t,o.c);
        if(o.c){if(prima)api.pt(cfg.pt||2);m(K.S.giusto,true);
          Array.prototype.forEach.call(w.children,function(x){x.classList.add("off")});
          if(it.sp)area.appendChild(K.el("<div class='teo'>"+K.tri(it.sp)+"</div>"));
          i++;setTimeout(function(){if(i<items.length)dom();else{area.innerHTML="";api.done()}},it.sp?2600:1100)}
        else{prima=false;b.classList.add("off");m(K.S.riprova,false)}};
      w.appendChild(b)})}
  dom();
};

/* ---------- finta finestra del browser ---------- */
K.mock=function(m){
  var l={ok:["ok","🔒"],no:["no","🔓"],rosso:["rosso","⛔"]}[m.lock];
  return "<div class='bro'><div class='ind'><span class='lk "+l[0]+"'>"+l[1]+"</span> "+m.url+"</div><div class='pag'>"
   +(m.lab?"<div class='lk "+l[0]+"'>"+K.tri(m.lab)+"</div>":"")
   +(m.cert?"<div class='cert'>"+K.tri(m.cert)+"</div>":"")
   +"<div>"+K.tri(m.pag)+"</div></div></div>";
};

/* ---------- motore del percorso ---------- */
K.avvia=function(cfg){
  var key="c1inf-"+cfg.id,steps=cfg.steps,N=steps.length;
  var st={i:0,p:0,m:0};
  try{var s=JSON.parse(localStorage.getItem(key));if(s&&typeof s.i==="number"&&typeof s.p==="number")st=s}catch(e){}
  if(cfg.invio===true)K.avviaInvio(cfg.id,N);   /* solo i kit che lo chiedono (kit2, kit3); kit1 resta invariato */
    var base=st.p,cur=0,doneNow=false,baseM=st.m||0,curM=0;
  var cima=document.getElementById("cima"),perc=document.getElementById("percorso");
  cima.innerHTML="<div id='barra'><div></div></div><div id='info'><a class='btn pic aran' href='index.html' id='hm'>"+K.tri(K.S.home)+"</a><span id='passo'></span><span id='punti'></span><button class='btn ros pic' id='rt'>"+K.tri(K.S.ricomincia)+"</button></div>";
  var barra=cima.querySelector("#barra div"),pas=cima.querySelector("#passo"),pun=cima.querySelector("#punti");
  function save(){try{localStorage.setItem(key,JSON.stringify(st))}catch(e){}}
  function info(){
    var k=Math.min(st.i+1,N);K.net.passo=st.i;K.net.punti=base+cur;K.net.titolo=(steps[Math.min(st.i,N-1)]||{h:{}}).h.it||"";
    pas.innerHTML=K.tri(T("Passo "+k+" di "+N,"الخطوة "+k+" من "+N,"第 "+k+" 步，共 "+N+" 步"));
    pun.innerHTML=K.tri(T(K.S.punti.it+": "+(base+cur),K.S.punti.ar+": "+(base+cur),K.S.punti.zh+"："+(base+cur)));
    barra.style.width=Math.round(100*st.i/N)+"%"}
  function chiuso(j){var s=steps[j];return K.el("<div class='step chiuso "+s.t+"'>✔ "+K.S.tag[s.t].it+" · "+s.h.it+"</div>")}
  function apri(j){
    var s=steps[j],box=K.el("<div class='step "+s.t+"' id='s"+j+"'><span class='tag'>"+K.S.tag[s.t].it+" · "+K.S.tag[s.t].ar+" · "+K.S.tag[s.t].zh+"</span><h2>"+K.tri(s.h)+"</h2></div>");
    perc.appendChild(box);doneNow=false;cur=0;curM=0;info();K.manda({tipo:"passo"});
    var api={mx:function(n){curM+=n},pt:function(n){cur+=n;info()},done:function(){
      if(doneNow)return;doneNow=true;
      var a=K.el("<div class='avanti'></div>");
      a.appendChild(K.btn("ver",K.S.avanti,function(){
        a.classList.add("off");base+=cur;cur=0;baseM+=curM;curM=0;box.parentNode.replaceChild(chiuso(j),box);
        st.i=j+1;st.p=base;st.m=baseM;save();info();K.manda({tipo:"passo_fatto"});
        if(j+1<N)apri(j+1);else fine();
        try{window.scrollTo({top:document.body.scrollHeight,behavior:"smooth"})}catch(e){}}));
      box.appendChild(a);
      try{a.scrollIntoView({block:"nearest",behavior:"smooth"})}catch(e){}}};
    s.b(box,api);
  }
  function fine(){
    info();
    var pc=baseM?Math.round(100*base/baseM):100,lv=pc>=85?0:(pc>=65?1:2);
    var LV=[T("🥇 Livello ORO","🥇 المستوى الذهبي","🥇 金牌"),T("🥈 Livello ARGENTO","🥈 المستوى الفضي","🥈 银牌"),T("🥉 Livello BRONZO","🥉 المستوى البرونزي","🥉 铜牌")][lv];
    var att=K.el("<div class='attestato' id='attestato'><div style='font-size:48px'>🏅</div><div class='ti'>"+K.tri(T("ATTESTATO","شهادة تقدير","证书"))+"</div>"
      +K.tri(T("Hai completato il percorso","أكملت المسار","你完成了这条路线"))+"<div class='nm'>"+K.tri(cfg.titolo)+"</div><div class='lv'>"+K.tri(LV)+"</div>"
      +K.tri(T("Punti: "+base+" su "+baseM+" ("+pc+"%)","النقاط: "+base+" من "+baseM+" ("+pc+"%)","分数："+base+" / "+baseM+"（"+pc+"%）"))+"</div>");
    perc.appendChild(att);
    var f=K.el("<div class='fin' id='fine'>"+K.tri(K.S.bravo)+"<div style='font-size:34px;color:var(--ros)'>"+K.tri(T(K.S.punti.it+": "+base,K.S.punti.ar+": "+base,K.S.punti.zh+"："+base))+"</div></div>");
    var r=K.el("<div class='riga'></div>");
    var h=K.el("<a class='btn' href='index.html'>"+K.tri(K.S.home)+"</a>");
    r.appendChild(h);r.appendChild(K.btn("ros",K.S.ricomincia,reset));f.appendChild(r);perc.appendChild(f);
    st.fin=true;save();K.net.passo=N;K.manda({tipo:"finito",finito:true});
  }
  function avvio(){
    perc.innerHTML="";
    for(var j=0;j<Math.min(st.i,N);j++)perc.appendChild(chiuso(j));
    if(st.i<N)apri(st.i);else{base=st.p;fine()}
    info();
  }
  function reset(){try{localStorage.removeItem(key)}catch(e){}st={i:0,p:0,m:0};base=0;cur=0;baseM=0;curM=0;avvio();try{window.scrollTo(0,0)}catch(e){}}
  cima.querySelector("#rt").onclick=reset;
  avvio();
};
})();
