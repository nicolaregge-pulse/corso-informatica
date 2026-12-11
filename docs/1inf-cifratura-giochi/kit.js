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
  var m=K.mkmsg(box);
  box.appendChild(K.el("<div class='passo'>"+K.tri(o.dom)+"</div>"));
  var inp=K.el("<input type='text' autocomplete='off' autocapitalize='characters' spellcheck='false' maxlength='20'>");
  var fatto=false,err=0;
  var b=K.btn("vio",K.S.controlla,ctrl);
  var riga=K.el("<div class='riga'></div>");riga.appendChild(inp);riga.appendChild(b);box.appendChild(riga);
  inp.onkeydown=function(e){if(e.key==="Enter")ctrl()};
  function ctrl(){if(fatto)return;var v=inp.value.toUpperCase().replace(/[^A-Z]/g,"");
    if(v===o.atteso){fatto=true;api.pt(err?1:(o.pt||3));m(K.S.giusto,true);inp.disabled=true;b.classList.add("off");o.ok&&o.ok()}
    else{err++;m(K.S.riprova,false)}}
};

/* ---------- forza bruta ---------- */
K.forza=function(box,api,o){
  var m=K.mkmsg(box),g=K.el("<div class='forza'></div>"),err=0,fatto=false;
  for(var k=1;k<=25;k++)(function(k){
    var t=K.cesare(o.cifrato,-k);
    var b=K.el("<button class='btn tea'>"+k+": "+t+"</button>");
    b.onclick=function(){if(fatto)return;
      if(k===o.chiave){fatto=true;b.className="btn ver";api.pt(err?1:3);m(K.S.giusto,true);api.done()}
      else{err++;b.classList.add("off");m(K.S.riprova,false)}};
    g.appendChild(b)})(k);
  box.appendChild(g);
};

/* ---------- ordina i passi ---------- */
K.ordina=function(box,api,items){
  var m=K.mkmsg(box),n=0,err=0,w=K.el("<div class='opts' style='grid-template-columns:1fr'></div>");
  K.mischia(items.map(function(t,i){return {t:t,i:i}})).forEach(function(c){
    var b=K.el("<button class='btn carta' style='color:var(--ink)'>"+K.tri(c.t)+"</button>");
    b.onclick=function(){
      if(c.i===n){n++;b.classList.add("fatta");b.insertBefore(K.el("<span class='num'>"+n+"</span>"),b.firstChild);
        if(n===items.length){api.pt(Math.max(1,4-err));m(K.S.giusto,true);api.done()}else m(K.S.giusto,true)}
      else{err++;m(K.S.riprova,false)}};
    w.appendChild(b)});
  box.appendChild(w);
};

/* ---------- quiz a scelta ---------- */
/* items: {q:T, o:[T...], ok:indice, sp:T opz., html:'...' opz.}  cfg:{shuffle:false, pt:2} */
K.quiz=function(box,api,items,cfg){
  cfg=cfg||{};var i=0,prima=true,area=K.el("<div></div>");box.appendChild(area);
  var cl=["","aran","vio","tea"];
  function dom(){var it=items[i];prima=true;
    area.innerHTML="<b>"+(i+1)+" / "+items.length+"</b>"+(it.html||"")+"<div class='passo' style='font-size:21px'>"+K.tri(it.q)+"</div>";
    var m=K.mkmsg(area),w=K.el("<div class='opts'></div>");area.appendChild(w);
    var os=it.o.map(function(t,k){return {t:t,c:k===it.ok}});
    if(cfg.shuffle!==false)os=K.mischia(os);
    os.forEach(function(o,k){var b=K.el("<button class='btn "+cl[k%4]+"'>"+K.tri(o.t)+"</button>");
      b.onclick=function(){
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
  var st={i:0,p:0};
  try{var s=JSON.parse(localStorage.getItem(key));if(s&&typeof s.i==="number"&&typeof s.p==="number")st=s}catch(e){}
  var base=st.p,cur=0,doneNow=false;
  var cima=document.getElementById("cima"),perc=document.getElementById("percorso");
  cima.innerHTML="<div id='barra'><div></div></div><div id='info'><a class='btn pic aran' href='index.html' id='hm'>"+K.tri(K.S.home)+"</a><span id='passo'></span><span id='punti'></span><button class='btn ros pic' id='rt'>"+K.tri(K.S.ricomincia)+"</button></div>";
  var barra=cima.querySelector("#barra div"),pas=cima.querySelector("#passo"),pun=cima.querySelector("#punti");
  function save(){try{localStorage.setItem(key,JSON.stringify(st))}catch(e){}}
  function info(){
    var k=Math.min(st.i+1,N);
    pas.innerHTML=K.tri(T("Passo "+k+" di "+N,"الخطوة "+k+" من "+N,"第 "+k+" 步，共 "+N+" 步"));
    pun.innerHTML=K.tri(T(K.S.punti.it+": "+(base+cur),K.S.punti.ar+": "+(base+cur),K.S.punti.zh+"："+(base+cur)));
    barra.style.width=Math.round(100*st.i/N)+"%"}
  function chiuso(j){var s=steps[j];return K.el("<div class='step chiuso "+s.t+"'>✔ "+K.S.tag[s.t].it+" · "+s.h.it+"</div>")}
  function apri(j){
    var s=steps[j],box=K.el("<div class='step "+s.t+"' id='s"+j+"'><span class='tag'>"+K.S.tag[s.t].it+" · "+K.S.tag[s.t].ar+" · "+K.S.tag[s.t].zh+"</span><h2>"+K.tri(s.h)+"</h2></div>");
    perc.appendChild(box);doneNow=false;cur=0;info();
    var api={pt:function(n){cur+=n;info()},done:function(){
      if(doneNow)return;doneNow=true;
      var a=K.el("<div class='avanti'></div>");
      a.appendChild(K.btn("ver",K.S.avanti,function(){
        a.classList.add("off");base+=cur;cur=0;box.parentNode.replaceChild(chiuso(j),box);
        st.i=j+1;st.p=base;save();info();
        if(j+1<N)apri(j+1);else fine();
        try{window.scrollTo({top:document.body.scrollHeight,behavior:"smooth"})}catch(e){}}));
      box.appendChild(a);
      try{a.scrollIntoView({block:"nearest",behavior:"smooth"})}catch(e){}}};
    s.b(box,api);
  }
  function fine(){
    info();
    var f=K.el("<div class='fin' id='fine'>"+K.tri(K.S.bravo)+"<div style='font-size:34px;color:var(--ros)'>"+K.tri(T(K.S.punti.it+": "+base,K.S.punti.ar+": "+base,K.S.punti.zh+"："+base))+"</div></div>");
    var r=K.el("<div class='riga'></div>");
    var h=K.el("<a class='btn' href='index.html'>"+K.tri(K.S.home)+"</a>");
    r.appendChild(h);r.appendChild(K.btn("ros",K.S.ricomincia,reset));f.appendChild(r);perc.appendChild(f);
    st.fin=true;save();
  }
  function avvio(){
    perc.innerHTML="";
    for(var j=0;j<Math.min(st.i,N);j++)perc.appendChild(chiuso(j));
    if(st.i<N)apri(st.i);else{base=st.p;fine()}
    info();
  }
  function reset(){try{localStorage.removeItem(key)}catch(e){}st={i:0,p:0};base=0;cur=0;avvio();try{window.scrollTo(0,0)}catch(e){}}
  cima.querySelector("#rt").onclick=reset;
  avvio();
};
})();
