/* ui.js v1.0 (30/11/2026) - pagina dei ragazzi 1INF, lezione del 1/12/2026 (italiano, arabo, cinese).
   Usa motore.js (M1). Opzioni: parte 'ora1' | 'ora2' | 'tutto'; consegna true = piano A (consegna con bottone),
   false = piano B (file autonomo: il riepilogo si scarica e si carica a mano su Classroom). */
(function () {
  'use strict';
  var M = window.M1, O = {}, S = { P: null, ris: {}, conc: '', codice: '' }, CONF = {}, $ = function (i) { return document.getElementById(i); };
  var LAB = {};

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function t3(o) { return '<div class="it">' + esc(o.it) + '</div><div class="ar" lang="ar" dir="rtl">' + esc(o.ar) + '</div><div class="zh" lang="zh">' + esc(o.zh) + '</div>'; }
  function tl(it, ar, zh) { return t3({ it: it, ar: ar, zh: zh }); }
  function ls(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function lw(k, v) { try { localStorage.setItem(k, v); } catch (e) { } }

  var CSS = ':root{--blu:#1f6fa5;--verde:#1a7f37;--rosso:#c0392b;--gi:#ffcf4a;--fg:#1b2430;--mu:#5c6672;--bg:#f4f7fb}' +
    '*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font-family:"Segoe UI",system-ui,Arial,sans-serif;line-height:1.45}' +
    '.w{max-width:820px;margin:0 auto;padding:16px}h1{margin:6px 0;font-size:26px;color:#12467a}h2{margin:0 0 8px;font-size:21px;color:#12467a}' +
    '.card{background:#fff;border-radius:14px;padding:14px 16px;margin:14px 0;box-shadow:0 1px 4px rgba(0,0,0,.1)}' +
    '.ar{direction:rtl;text-align:right;font-family:"Amiri","Traditional Arabic",serif;font-size:1.06em;color:#3d4753}.zh{font-family:"WenQuanYi Zen Hei","Noto Sans CJK SC","Microsoft YaHei",sans-serif;color:#3d4753}' +
    '.mu{color:var(--mu);font-size:.92em}.f5{background:#fff4c2;border:2px solid var(--gi)}.giallo{background:#fff4c2;border:2px solid var(--gi)}' +
    '.conv{background:#eafaf0;border:2px solid var(--verde)}.ko{color:var(--rosso)}.okk{color:var(--verde)}' +
    '.prog{position:sticky;top:0;z-index:5;background:#12467a;color:#fff;border-radius:0 0 12px 12px;padding:8px 14px}.prog .b{height:10px;background:#5b83ab;border-radius:6px;margin:6px 0}.prog .b i{display:block;height:10px;background:#7be08f;border-radius:6px}' +
    '.prog button{background:#fff;color:#12467a;padding:6px 12px;font-size:15px}' +
    'input,select,textarea{font-size:18px;padding:8px 10px;border-radius:9px;border:2px solid #9cc0e4;font-family:inherit;max-width:100%}input{width:200px}textarea{width:100%;min-height:110px}' +
    'button{font-size:17px;font-weight:700;padding:10px 16px;border-radius:10px;border:0;background:var(--blu);color:#fff;cursor:pointer}button.v{background:var(--verde)}button.r{background:var(--rosso)}button:disabled{background:#aab4bf;cursor:not-allowed}' +
    '.dom{border-top:1px solid #e3e9f0;padding:10px 0}.riga{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:8px 0}.un{font-weight:700;color:#12467a}' +
    '.fb{margin-top:4px;font-size:.95em}.fb .m{margin:4px 0;padding:6px 8px;background:#fdecea;border-radius:8px}.fb .m .ar,.fb .m .zh{font-size:.95em}' +
    '.dom.ok input{border-color:var(--verde);background:#eafaf0}.dom.ko input{border-color:var(--rosso);background:#fdecea}' +
    'table.dati{border-collapse:collapse;width:100%}table.dati td,table.dati th{border-bottom:1px solid #e3e9f0;padding:6px 8px;text-align:left;vertical-align:top}' +
    '.cas{display:flex;gap:4px;margin:6px 0}.cas div,.cas button{flex:1;min-width:30px;max-width:58px;text-align:center}.cas .pe{font-size:12px;color:var(--mu);padding:0}' +
    '.cas button.bt{padding:8px 0;font-size:20px;background:#fff;color:#12467a;border:2px solid #12467a}.cas button.bt.on{background:#12467a;color:#ffcf4a}.cas .bv{border:2px solid #12467a;border-radius:8px;padding:6px 0;font-size:20px;font-weight:700;background:#fff}.cas .bv.on{background:#12467a;color:#ffcf4a}' +
    'svg{width:100%;max-width:420px;height:auto;display:block;margin:6px 0}.cap{font-size:12px;color:var(--mu)}' +
    'pre.doc{white-space:pre-wrap;background:#f6f8fa;border:1px solid #d5dbe3;border-radius:10px;padding:10px;font-size:14px;max-height:340px;overflow:auto}' +
    '.gioco{border:2px solid #d5dbe3;border-radius:12px;padding:10px;margin:8px 0}.gioco.off{opacity:.55}.gioco a{font-weight:700}' +
    '.pb{background:#fff0e0;border:2px solid #e08a1e}@media(max-width:520px){h1{font-size:22px}input{width:100%}.w{padding:12px 16px}}';

  /* ---------- schemi disegnati ---------- */
  function svg(t, P) {
    var o = '<svg viewBox="0 0 340 100" role="img" aria-label="schema"><defs><marker id="ah" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="#12467a"/></marker></defs>';
    function R(x, y, w, h, f) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="6" fill="' + (f || '#eaf3fb') + '" stroke="#1f6fa5" stroke-width="2"/>'; }
    function X(x, y, s, sz, a) { return '<text x="' + x + '" y="' + y + '" font-size="' + (sz || 13) + '" text-anchor="' + (a || 'middle') + '" fill="#12304a" font-family="Segoe UI,Arial,sans-serif">' + s + '</text>'; }
    function A(x1, y1, x2, y2) { return '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" stroke="#12467a" stroke-width="2.5" marker-end="url(#ah)"/>'; }
    var i;
    if (t === 'colori') {
      o += X(60, 14, '1 bit', 12) + R(30, 22, 60, 24); o += R(30, 22, 30, 24, '#ffcf4a'); o += X(60, 62, '2', 16);
      o += X(170, 14, '2 bit', 12); for (i = 0; i < 4; i++) o += R(140 + i * 15, 22, 15, 24, ['#ffcf4a', '#7be08f', '#f28b82', '#9cc0e4'][i]); o += X(170, 62, '2×2 = 4', 15);
      o += X(285, 14, '3 bit', 12); for (i = 0; i < 8; i++) o += R(225 + i * 7.5, 22, 7.5, 24, ['#ffcf4a', '#7be08f', '#f28b82', '#9cc0e4', '#c9a0dc', '#f6b26b', '#76a5af', '#ddd'][i]); o += X(285, 62, '2×2×2 = 8', 15);
      o += X(170, 90, 'bit = 2 × 2 × … × 2', 13);
    } else if (t === 'pixel') {
      o += R(95, 14, 150, 72, '#fff');
      for (i = 1; i < 8; i++) o += '<line x1="' + (95 + i * 18.75) + '" y1="14" x2="' + (95 + i * 18.75) + '" y2="86" stroke="#9cc0e4"/>';
      for (i = 1; i < 4; i++) o += '<line x1="95" y1="' + (14 + i * 18) + '" x2="245" y2="' + (14 + i * 18) + '" stroke="#9cc0e4"/>';
      o += A(160, 8, 245, 8).replace('marker-end="url(#ah)"', '') + X(170, 10, '', 1) + X(170, 99, '← larghezza · العرض · 宽 →', 11);
      o += X(48, 54, 'altezza', 11) + X(48, 68, 'ارتفاع · 高', 11) + A(78, 20, 78, 84);
      o += X(170, 56, 'W × H', 18);
    } else if (t === 'bit') {
      o += R(10, 30, 60, 40) + X(40, 55, '1 pixel', 13) + A(76, 50, 100, 50);
      var n = Math.min(P.B, 24), w = Math.min(10, 220 / n);
      for (i = 0; i < n; i++) o += R(106 + i * w, 36, w - 1, 28, i % 2 ? '#ffcf4a' : '#7be08f');
      o += X(106 + n * w / 2, 84, '= ' + P.B + ' bit', 13);
    } else if (t === 'byte') {
      for (i = 0; i < 8; i++) o += R(30 + i * 22, 22, 20, 28, i % 2 ? '#ffcf4a' : '#7be08f');
      o += X(30 + 88, 70, '8 bit = 1 byte', 15) + X(170, 92, '÷ 8', 14);
    } else if (t === 'scala') {
      var nm = ['byte', 'KB', 'MB', 'GB'];
      for (i = 0; i < 4; i++) { o += R(8 + i * 86, 30, 60, 34) + X(38 + i * 86, 53, nm[i], 16); if (i < 3) o += A(70 + i * 86, 47, 92 + i * 86, 47) + X(81 + i * 86, 24, '÷1000', 11); }
      o += X(170, 90, '1 KB = 1000 byte · 1 MB = 1000 KB · 1 GB = 1000 MB', 11);
    } else if (t === 'video') {
      for (i = 2; i >= 0; i--) o += R(14 + i * 9, 18 + i * 9, 70, 44, i === 0 ? '#fff' : '#eaf3fb');
      o += X(49, 45, 'immagine', 11) + A(110, 50, 140, 50) + X(125, 40, '× fps', 12);
      o += R(146, 30, 70, 40) + X(181, 54, '1 secondo', 12) + A(222, 50, 252, 50) + X(237, 40, '× 60', 12) + R(258, 30, 74, 40) + X(295, 54, '1 minuto', 12);
    } else if (t === 'download') {
      o += R(6, 30, 58, 40) + X(35, 54, 'MB', 15) + A(66, 50, 92, 50) + X(79, 40, '× 8', 12);
      o += R(96, 30, 58, 40) + X(125, 54, 'Mb', 15) + A(156, 50, 182, 50) + X(169, 40, '÷ Mbps', 11);
      o += R(186, 30, 58, 40) + X(215, 54, 'secondi', 13) + A(246, 50, 272, 50) + X(259, 40, '÷ 60', 11) + R(276, 30, 58, 40) + X(305, 54, 'minuti', 13);
      o += X(170, 92, '1 byte = 8 bit', 13);
    } else if (t === 'streaming') {
      o += R(10, 24, 120, 46) + X(70, 44, 'video', 14) + X(70, 62, 'Mbps', 13) + X(170, 52, '≤ ?', 20) + R(210, 24, 120, 46) + X(270, 44, 'linea', 14) + X(270, 62, 'Mbps', 13);
      o += X(170, 92, 'stessa unità: Mbps con Mbps', 12);
    } else if (t === 'cavo') {
      o += R(8, 26, 76, 46) + X(46, 54, 'gioco', 14) + '<line x1="86" y1="49" x2="250" y2="49" stroke="#12467a" stroke-width="6"/>' + R(252, 22, 80, 54) + X(292, 54, 'monitor', 14);
      o += X(170, 38, 'bit al secondo →', 12) + X(170, 92, 'larghezza × altezza × 24 bit × fps', 12);
    } else if (t === 'caselle') {
      var pw = [128, 64, 32, 16, 8, 4, 2, 1];
      for (i = 0; i < 8; i++) { o += R(8 + i * 41, 34, 38, 32, i % 2 ? '#fff' : '#eaf3fb') + X(27 + i * 41, 56, pw[i], 15) + X(27 + i * 41, 28, '2^' + (7 - i), 10); }
      o += X(170, 88, '1 = acceso: conta · 0 = spento: non conta', 12);
    }
    return o + '</svg><div class="cap">Schema disegnato (non è uno screenshot) · رسم تخطيطي (ليس لقطة شاشة) · 示意图(不是截图)</div>';
  }

  /* ---------- testi fissi ---------- */
  var TXT = {
    ora1: { it: 'Ora 1: dal binario al decimale, passo per passo', ar: 'الحصة 1: من الثنائي إلى العشري خطوة بخطوة', zh: '第 1 节:从二进制到十进制,一步一步来' },
    ora2: { it: 'Ora 2: quanto pesa e quanto ci mette? MB e Mbps', ar: 'الحصة 2: كم يزن وكم يستغرق؟ MB وMbps', zh: '第 2 节:有多大?要多久?MB 和 Mbps' },
    tutto: { it: 'Piano B: dal binario al download (funziona senza internet)', ar: 'الخطة ب: من الثنائي إلى التحميل (تعمل بدون إنترنت)', zh: '方案 B:从二进制到下载(不用网络也能用)' }
  };
  var CONV = {
    it: 'In questo corso contiamo come lo standard internazionale: 1 KB = 1000 byte, 1 MB = 1000 KB, 1 GB = 1000 MB. Esistono anche KiB, MiB e GiB: lì si conta 1024. Alcuni programmi li usano, e Windows spesso mostra valori in 1024 ma scrive «KB». Qui contiamo SEMPRE 1000.',
    ar: 'في هذه الدورة نعدّ حسب المعيار الدولي: 1 KB = 1000 بايت، 1 MB = 1000 KB، 1 GB = 1000 MB. توجد أيضًا KiB وMiB وGiB: هناك العدّ بـ 1024. بعض البرامج تستخدمها، وويندوز يعرض غالبًا قيمًا بـ 1024 لكنه يكتب «KB». هنا نعدّ دائمًا بـ 1000.',
    zh: '本课按国际标准计算:1 KB = 1000 字节,1 MB = 1000 KB,1 GB = 1000 MB。另外还有 KiB、MiB 和 GiB,它们按 1024 计算。有些程序会用它们,Windows 常常按 1024 显示数值却写成“KB”。在这里我们永远按 1000 计算。'
  };

  /* ---------- stato ---------- */
  function chiave() { return 'c1inf-v1-' + M.norm(S.codice); }
  function salva() {
    lw(chiave(), JSON.stringify({ ris: S.ris, conc: S.conc, g: S.P.giochi.map(function (g) { return [g.attivo, g.W, g.H, g.F]; }) }));
  }
  function carica() {
    var s = ls(chiave()); if (!s) return;
    try {
      var d = JSON.parse(s); S.ris = d.ris || {}; S.conc = d.conc || '';
      (d.g || []).forEach(function (x, i) { if (S.P.giochi[i]) { var g = S.P.giochi[i]; g.attivo = !!x[0]; g.W = x[1]; g.H = x[2]; g.F = x[3]; } });
    } catch (e) { }
  }

  function doms() {
    var D = [];
    if (O.parte !== 'ora2') D = D.concat(M.domandeBin(S.P));
    if (O.parte !== 'ora1') D = D.concat(M.domande(S.P));
    return D;
  }
  function trova(id) { return doms().filter(function (d) { return d.id === id; })[0]; }
  function richieste() { return doms().filter(function (d) { return d.tipo !== 'fallo' || true; }); }

  /* ---------- etichette per il documento ---------- */
  function etichette() {
    var P = S.P, n1 = P.l1.n.it, n2 = P.l2.n.it;
    LAB = { A0: 'Colori possibili', A1w: 'Larghezza (pixel)', A1: 'Pixel totali', A2: 'Bit totali', A3: 'Byte', A4: 'KB', A5: 'MB', A6: 'MB al secondo', A7: 'GB in 1 minuto',
      B1: 'File in megabit (Mb)', B2: 'Secondi con ' + n1, B3: 'Secondi con ' + n2, B4: 'Lo streaming regge con ' + n1 + '? (SI/NO)', B5: 'Lo streaming regge con ' + n2 + '? (SI/NO)', B6: 'GB in 1 ora di video', Cmax: 'Il gioco che passa più dati' };
    P.giochi.forEach(function (g, k) { LAB['C' + k + 'a'] = 'Mbps verso il monitor: ' + g.nome; LAB['C' + k + 'b'] = 'Entra nella mia linea? ' + g.nome + ' (SI/NO)'; });
  }
  function valoreDi(id) { var r = S.ris[id]; return r && r.v ? r.v : ''; }

  function documento() {
    var P = S.P, L = [], D = doms();
    L.push('RELAZIONE 1INF · 1/12/2026 · cognome: ' + S.codice);
    if (O.parte !== 'ora2') {
      L.push(''); L.push('PARTE 0 - BINARIO E DECIMALE');
      P.bin.targets.forEach(function (t, i) { L.push('Caselle accese per fare ' + t + ': ' + (valoreDi('T' + (i + 1)) || '________') + ' (' + stato('T' + (i + 1)) + ')'); });
      P.bin.letti.forEach(function (v, i) { L.push('Il binario ' + M.bin8(v) + ' in decimale = ' + (valoreDi('L' + (i + 1)) || '________') + ' (' + stato('L' + (i + 1)) + ')'); });
      var f = (valoreDi('F') || '|').split('|');
      L.push('Il mio numero: ' + (f[0] || '____') + ' in binario = ' + (f[1] || '________') + ' (' + stato('F') + ')');
    }
    if (O.parte !== 'ora1') {
      L.push(''); L.push('I MIEI DATI (esempi, non dati reali)');
      L.push('Risoluzione: ' + P.W + ' × ' + P.H + ' pixel · colore: ' + P.B + ' bit' + (P.F > 0 ? ' · ' + P.F + ' fps' : ''));
      L.push('File: ' + P.S + ' MB · video in streaming: ' + P.R + ' Mbps');
      L.push('Linea 1: ' + P.l1.n.it + ' (' + P.l1.v + ' Mbps) · Linea 2: ' + P.l2.n.it + ' (' + P.l2.v + ' Mbps)');
      L.push('Convenzione: 1 KB = 1000 byte, 1 MB = 1000 KB, 1 GB = 1000 MB');
      L.push(''); L.push('I MIEI CALCOLI');
      D.forEach(function (d) {
        if (d.gr === '0') return;
        if (d.gr === 'C' && d.id === 'Cmax') L.push('');
        L.push('[' + d.id + '] ' + LAB[d.id] + ' = ' + (valoreDi(d.id) ? valoreDi(d.id) + (d.unita ? ' ' + d.unita : '') : '________') + ' (' + stato(d.id) + ')');
      });
      L.push(''); L.push('I MIEI GIOCHI (scelti da me; risoluzioni e fps sono esempi)');
      P.giochi.forEach(function (g) { L.push((g.attivo ? '- ' : '- (non scelto) ') + g.nome + ': ' + g.W + '×' + g.H + ' a ' + g.F + ' fps'); });
      L.push(''); L.push('LA MIA CONCLUSIONE');
      L.push(S.conc.trim() || '________________________________');
    }
    return L.join('\n');
  }
  function stato(id) { var r = S.ris[id]; return !r || !r.s || r.s === 'vuoto' ? 'da fare' : (r.s === 'ok' ? 'giusto' : 'da rivedere'); }

  /* ---------- disegno ---------- */
  function msgBlock(k) { var m = M.MSG[k]; return m ? '<div class="m">' + t3(m) + '</div>' : ''; }
  function fbHtml(id) {
    var r = S.ris[id]; if (!r || !r.s || r.s === 'vuoto') return '';
    if (r.s === 'ok') return '<div class="okk"><b>✔ ' + esc(M.MSG.ok.it) + ' · ' + esc(M.MSG.ok.ar) + ' · ' + esc(M.MSG.ok.zh) + '</b></div>';
    return '<div class="ko"><b>✘ ' + esc(M.MSG.ko.it) + ' · ' + esc(M.MSG.ko.ar) + ' · ' + esc(M.MSG.ko.zh) + '</b></div>' + (r.k || []).map(msgBlock).join('');
  }
  function btnC() { return 'Controlla · تحقّق · 检查'; }
  function rigaDom(d) {
    var r = S.ris[d.id] || {}, cl = r.s === 'ok' ? 'ok' : (r.s === 'ko' ? 'ko' : ''), h = '<div class="dom ' + cl + '" id="d-' + d.id + '">' + t3(d.q) + '<div class="riga">';
    if (d.tipo === 'sino') h += '<button class="v" data-act="sn" data-id="' + d.id + '" data-v="SI">SI · نعم · 是</button><button class="r" data-act="sn" data-id="' + d.id + '" data-v="NO">NO · لا · 否</button>' + (r.v ? '<span class="un">' + esc(r.v) + '</span>' : '');
    else if (d.tipo === 'scelta') {
      h += '<select id="i-' + d.id + '"><option value="">?</option>' + S.P.giochi.filter(function (g) { return g.attivo; }).map(function (g) { return '<option' + (r.v === g.nome ? ' selected' : '') + '>' + esc(g.nome) + '</option>'; }).join('') + '</select><button data-act="chk" data-id="' + d.id + '">' + btnC() + '</button>';
    } else h += '<input id="i-' + d.id + '" inputmode="decimal" autocomplete="off" value="' + esc(r.v || '') + '"> <span class="un">' + esc(d.unita || '') + '</span><button data-act="chk" data-id="' + d.id + '">' + btnC() + '</button>';
    return h + '</div><div class="fb" id="f-' + d.id + '">' + fbHtml(d.id) + '</div></div>';
  }
  function sezioni() {
    var h = '', D = M.domande(S.P), ult = '', gr = '';
    var tit = {
      A: tl('Parte 1 · Quanto pesa un\'immagine (e un video)?', 'الجزء 1 · كم تزن الصورة (والفيديو)؟', '第 1 部分 · 一张图片(和一段视频)有多大?'),
      B: tl('Parte 2 · Quanto ci mette a scaricare? Lo streaming regge?', 'الجزء 2 · كم يستغرق التحميل؟ هل يتحمل البث؟', '第 2 部分 · 下载要多久?流媒体撑得住吗?'),
      C: tl('Parte 3 (Fallo tuo) · I giochi e i dati verso il monitor', 'الجزء 3 (اصنعها بنفسك) · الألعاب والبيانات نحو الشاشة', '第 3 部分(自己来) · 游戏和传到显示器的数据')
    };
    D.forEach(function (d) {
      if (d.gr !== gr) { if (gr) h += '</div>'; gr = d.gr; ult = ''; h += '<div class="card" id="sez-' + gr + '"><h2>' + t3(tit[gr]).replace(/<div class="(it|ar|zh)"/g, '<span class="$1" style="display:block"').replace(/<\/div>/g, '</span>') + '</h2>'; if (gr === 'C') h += giochiHtml(); }
      if (d.img !== ult) { ult = d.img; h += svg(d.img, S.P); }
      h += rigaDom(d);
    });
    return h + (gr ? '</div>' : '');
  }
  function giochiHtml() {
    var h = tl('Scegli almeno 2 giochi (si aprono in una scheda nuova: poi torni qui). Le risoluzioni e i fps sono esempi: scegli tu. Il gioco non cambia il numero: contano risoluzione e fps.', 'اختر لعبتين على الأقل (تفتح في تبويب جديد ثم تعود إلى هنا). الدقة والإطارات أمثلة: أنت تختار. اللعبة لا تغيّر الرقم: المهم الدقة وfps.', '至少选 2 个游戏(会在新标签页打开,然后回到这里)。分辨率和 fps 只是例子,由你选择。游戏本身不改变数字:只看分辨率和 fps。');
    h += '<div class="riga"><button data-act="schermo">Leggi il mio schermo · اقرأ شاشتي · 读取我的屏幕</button><span id="mioschermo" class="mu"></span></div>';
    S.P.giochi.forEach(function (g, k) {
      var res = M.RESG.slice(); if (S.mio) res.push(S.mio);
      var cur = g.W + 'x' + g.H;
      if (!res.some(function (r) { return r[0] + 'x' + r[1] === cur; })) res.push([g.W, g.H]);
      h += '<div class="gioco ' + (g.attivo ? '' : 'off') + '"><label><input type="checkbox" style="width:auto" data-act="gat" data-k="' + k + '"' + (g.attivo ? ' checked' : '') + '> <b>' + esc(g.nome) + '</b></label> · <a href="' + esc(g.url) + '" target="_blank" rel="noopener">Apri · افتح · 打开</a>' +
        '<div class="riga"><select data-act="gres" data-k="' + k + '">' + res.map(function (r) { return '<option value="' + r[0] + 'x' + r[1] + '"' + (r[0] + 'x' + r[1] === cur ? ' selected' : '') + '>' + r[0] + '×' + r[1] + '</option>'; }).join('') + '</select>' +
        '<select data-act="gfps" data-k="' + k + '">' + M.FPSG.map(function (f) { return '<option' + (f === g.F ? ' selected' : '') + '>' + f + '</option>'; }).join('') + '</select> fps</div></div>';
    });
    return h + '<div class="cap">Si apre una scheda nuova: quando hai finito, chiudila e torni qui. · تُفتح في تبويب جديد: عند الانتهاء أغلقه وعد إلى هنا. · 会在新标签页打开:看完后关闭它,回到这里。</div>';
  }
  function binHtml() {
    var h = '<div class="card" id="sez-0"><h2>' + tl('Parte 0 · Il binario con la tabella a caselle', 'الجزء 0 · النظام الثنائي بجدول الخانات', '第 0 部分 · 用格子表读二进制').replace(/<div/g, '<span style="display:block"').replace(/<\/div>/g, '</span>') + '</h2>' + svg('caselle', S.P);
    h += '<div class="giallo card">' + tl('Ogni casella ha un valore: 128, 64, 32, 16, 8, 4, 2, 1. Casella accesa (1) = il valore si somma. Casella spenta (0) = non si somma. Il byte ha 8 caselle.', 'لكل خانة قيمة: 128 و64 و32 و16 و8 و4 و2 و1. الخانة المضاءة (1) تُجمع قيمتها. الخانة المطفأة (0) لا تُجمع. البايت له 8 خانات.', '每个格子有一个数值:128、64、32、16、8、4、2、1。亮着的格子(1)要加上它的数值,灭着的格子(0)不加。一个字节有 8 个格子。') + '</div>';
    h += '<h2>' + tl('Passo 1 · Vinci subito: accendi le caselle', 'الخطوة 1 · اربح فورًا: أضئ الخانات', '第 1 步 · 先赢一局:点亮格子').replace(/<div/g, '<span style="display:block"').replace(/<\/div>/g, '</span>') + '</h2>';
    S.P.bin.targets.forEach(function (t, i) {
      var id = 'T' + (i + 1), r = S.ris[id] || {}, bits = r.v || '00000000', cl = r.s === 'ok' ? 'ok' : (r.s === 'ko' ? 'ko' : '');
      h += '<div class="dom ' + cl + '" id="d-' + id + '"><div class="it"><b>' + (i + 1) + '. Fai il numero ' + t + '</b></div><div class="ar" lang="ar" dir="rtl">كوّن الرقم ' + t + '</div><div class="zh" lang="zh">做出数字 ' + t + '</div>';
      h += '<div class="cas">' + [128, 64, 32, 16, 8, 4, 2, 1].map(function (p) { return '<div class="pe">' + p + '</div>'; }).join('') + '</div><div class="cas">' + bits.split('').map(function (b, j) { return '<button class="bt ' + (b === '1' ? 'on' : '') + '" data-act="tog" data-id="' + id + '" data-j="' + j + '">' + b + '</button>'; }).join('') + '</div>';
      h += '<div class="riga"><button data-act="chkc" data-id="' + id + '">' + btnC() + '</button></div><div class="fb" id="f-' + id + '">' + fbHtml(id) + '</div></div>';
    });
    h += '<h2>' + tl('Passo 2 · Leggi le caselle e scrivi il numero', 'الخطوة 2 · اقرأ الخانات واكتب الرقم', '第 2 步 · 读格子,写出数字').replace(/<div/g, '<span style="display:block"').replace(/<\/div>/g, '</span>') + '</h2>';
    S.P.bin.letti.forEach(function (v, i) {
      var id = 'L' + (i + 1), d = trova(id), r = S.ris[id] || {}, cl = r.s === 'ok' ? 'ok' : (r.s === 'ko' ? 'ko' : '');
      h += '<div class="dom ' + cl + '" id="d-' + id + '"><div class="it"><b>' + (i + 1) + '. Quale numero è?</b></div><div class="ar" lang="ar" dir="rtl">ما هو هذا الرقم؟</div><div class="zh" lang="zh">这是哪个数?</div>';
      h += '<div class="cas">' + [128, 64, 32, 16, 8, 4, 2, 1].map(function (p) { return '<div class="pe">' + p + '</div>'; }).join('') + '</div><div class="cas">' + d.bin.split('').map(function (b) { return '<div class="bv ' + (b === '1' ? 'on' : '') + '">' + b + '</div>'; }).join('') + '</div>';
      h += '<div class="riga"><input id="i-' + id + '" inputmode="numeric" autocomplete="off" value="' + esc(r.v || '') + '"><button data-act="chk" data-id="' + id + '">' + btnC() + '</button></div><div class="fb" id="f-' + id + '">' + fbHtml(id) + '</div></div>';
    });
    var fr = S.ris.F || {}, fv = (fr.v || '|').split('|'), clf = fr.s === 'ok' ? 'ok' : (fr.s === 'ko' ? 'ko' : '');
    h += '<h2>' + tl('Passo 3 · Fallo tuo: il tuo numero', 'الخطوة 3 · اصنعها بنفسك: رقمك', '第 3 步 · 自己来:你的数字').replace(/<div/g, '<span style="display:block"').replace(/<\/div>/g, '</span>') + '</h2>';
    h += '<div class="dom ' + clf + '" id="d-F">' + tl('Scegli un numero da 1 a 255 (per esempio il giorno del tuo compleanno) e scrivilo in binario con 8 cifre.', 'اختر رقمًا من 1 إلى 255 (مثلًا يوم ميلادك) واكتبه بالثنائي بـ 8 أرقام.', '选一个 1 到 255 的数(比如你的生日日期),把它写成 8 位二进制。') +
      '<div class="riga"><input id="iFn" inputmode="numeric" placeholder="1-255" style="width:110px" value="' + esc(fv[0] || '') + '"> = <input id="iFb" inputmode="numeric" placeholder="00000000" maxlength="8" style="width:170px;letter-spacing:3px" value="' + esc(fv[1] || '') + '"><button data-act="chkf">' + btnC() + '</button></div><div class="fb" id="f-F">' + fbHtml('F') + '</div></div></div>';
    return h;
  }

  function progresso() {
    var D = doms(), ok = D.filter(function (d) { return S.ris[d.id] && S.ris[d.id].s === 'ok'; }).length, tot = D.length, next = D.filter(function (d) { return !(S.ris[d.id] && S.ris[d.id].s === 'ok'); })[0];
    var per = { '0': 0, A: 0, B: 0, C: 0 }, pt = { '0': 0, A: 0, B: 0, C: 0 };
    D.forEach(function (d) { var g = d.gr || '0'; pt[g]++; if (S.ris[d.id] && S.ris[d.id].s === 'ok') per[g]++; });
    var parti = ['0', 'A', 'B', 'C'].filter(function (g) { return pt[g]; }).map(function (g) { return (g === '0' ? 'Parte 0' : 'Parte ' + ({ A: 1, B: 2, C: 3 }[g])) + ': ' + per[g] + '/' + pt[g]; }).join(' · ');
    var h = '<div><b>Fatto: ' + ok + ' su ' + tot + '</b> · ' + parti + '</div><div class="b"><i style="width:' + (tot ? Math.round(100 * ok / tot) : 0) + '%"></i></div>';
    h += next ? '<div>Adesso · الآن · 现在: <button data-act="vai" data-id="' + next.id + '">' + (next.gr === '0' ? 'Parte 0' : 'Parte ' + ({ A: 1, B: 2, C: 3 }[next.gr])) + ' → ' + next.id + '</button></div>' : '<div>✔ Tutto fatto: ora scrivi la conclusione e consegna. · أكملت كل شيء · 全部完成</div>';
    return h;
  }
  function aggiorna() {
    var p = $('prog'); if (p) p.innerHTML = progresso();
    var d = $('doc'); if (d) d.textContent = documento();
    var m = $('manca'); if (m) { var D = doms(), n = D.filter(function (x) { return !(S.ris[x.id] && S.ris[x.id].s === 'ok'); }).length; m.textContent = n ? 'Mancano ancora ' + n + ' risposte giuste. Puoi consegnare lo stesso: il prof vede a che punto sei.' : 'Tutte le risposte sono giuste.'; }
  }

  /* ---------- consegna (piano A) e riepilogo (piano B) ---------- */
  function completo() { var D = doms(); return D.every(function (d) { return S.ris[d.id] && S.ris[d.id].s === 'ok'; }) && (O.parte === 'ora1' || S.conc.trim().length >= 20); }
  function payload(modo) {
    var P = S.P, D = doms(), att = M.attesi(P), v = M.voto(D, S.ris), comp = completo();
    return {
      id: O.id, modo: modo || 'verifica', classe: '1INF', nome: 'codice ' + S.codice, codice: S.codice, quando: new Date().toISOString(),
      ora: new Date().toLocaleString('it-IT'), consegnata: comp, parziale: !comp, parte: O.parte, versione_pagina: M.versione, convenzione: '1 KB = 1000 byte (SI)',
      parametri: { W: P.W, H: P.H, B: P.B, F: P.F, linea1: P.l1.n.it + ' ' + P.l1.v + ' Mbps', linea2: P.l2.n.it + ' ' + P.l2.v + ' Mbps', file_MB: P.S, streaming_Mbps: P.R,
        giochi: P.giochi.map(function (g) { return { nome: g.nome, W: g.W, H: g.H, fps: g.F, scelto: g.attivo }; }), binario: P.bin },
      risposte: D.map(function (d) { var r = S.ris[d.id] || {}; return { id: d.id, scritto: r.v || '', stato: r.s || '', tentativi: r.t || 0, atteso: att[d.id] }; }),
      documento: documento(), voto_pagina: v.voto, voto_conto: '40 + 40 × ' + v.giuste + '/' + v.totale + ' (proposta, la decide il docente)'
    };
  }
  function manda(d) {
    if (!CONF.invio) return Promise.reject(new Error('manca invio'));
    return fetch(CONF.invio, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: 'd=' + encodeURIComponent(JSON.stringify(d)) });
  }
  function segnale(id) {
    if (!O.consegna || !CONF.invio) return;
    var r = S.ris[id] || {}, D = doms(), ok = D.filter(function (d) { return S.ris[d.id] && S.ris[d.id].s === 'ok'; }).length;
    try { manda({ id: O.id, modo: 'avanzamento', classe: '1INF', nome: 'codice ' + S.codice, scheda: id, stato: r.s, fatti: ok, totale: D.length, quando: new Date().toISOString() }).catch(function () { }); } catch (e) { }
  }
  function consegna() {
    var st = $('esito'); st.className = 'mu'; st.textContent = '…';
    manda(payload()).then(function () {
      var t = new Date().toLocaleTimeString('it-IT'); st.className = 'okk'; st.innerHTML = '<b>✔ Consegna partita alle ' + t + '.</b> Non chiudere la pagina. (La pagina non può leggere la risposta del server: il prof controlla che sia arrivata.) · انطلق التسليم · 已提交';
    }).catch(function () {
      st.className = 'ko'; st.innerHTML = '<b>✘ Non è partita.</b> Premi ancora «Consegna». Se non va, apri il piano B (bottone arancione). · لم يُرسل · 没有发出去';
    });
  }
  function scarica() {
    var P = payload('riepilogo'), txt = documento() + '\n\n--- DATI PER IL PROF (non modificare) ---\n' + JSON.stringify({ codice: P.codice, parte: P.parte, voto_pagina: P.voto_pagina, voto_conto: P.voto_conto, risposte: P.risposte, parametri: P.parametri }) + '\n';
    var b = new Blob([txt], { type: 'text/plain;charset=utf-8' }), a = document.createElement('a'), nome = 'riepilogo-1inf-' + (M.norm(S.codice) || 'codice') + '.txt';
    a.href = URL.createObjectURL(b); a.download = nome; document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
    $('esito').className = 'okk'; $('esito').innerHTML = '<b>✔ File «' + esc(nome) + '» scaricato nella cartella Download.</b> Adesso caricalo su Classroom (passi qui sotto). · تم التنزيل · 已下载';
  }
  function consegnaHtml() {
    var h = '<div class="card" id="cons"><h2>' + (O.parte === 'ora1' ? tl('Mostralo · Consegna', 'اعرضه · التسليم', '展示 · 提交') : tl('Il mio documento · Consegna', 'وثيقتي · التسليم', '我的文档 · 提交')).replace(/<div/g, '<span style="display:block"').replace(/<\/div>/g, '</span>') + '</h2>';
    if (O.parte !== 'ora1') h += tl('Scrivi la tua conclusione (almeno 2 frasi). Per esempio: il mio gioco che passa più dati manda ... Mbps verso il monitor: ci sta nella mia linea? Perché?', 'اكتب خلاصتك (جملتان على الأقل). مثلًا: لعبتي التي تمرّر أكبر قدر من البيانات ترسل ... Mbps إلى الشاشة: هل تتسع في خطي؟ لماذا؟', '写下你的结论(至少 2 句话)。例如:我的数据最多的游戏向显示器传 ... Mbps:我的线路放得下吗?为什么?') + '<textarea id="conc" placeholder="…">' + esc(S.conc) + '</textarea>';
    h += '<div class="mu" style="margin-top:8px">Il tuo documento (si riempie da solo con i tuoi dati e le tue risposte) · وثيقتك · 你的文档:</div><pre class="doc" id="doc"></pre><div id="manca" class="mu"></div>';
    if (O.consegna) {
      h += '<div class="riga"><button class="v" data-act="cons" id="bcons" style="width:100%;font-size:20px">Consegna il documento · سلّم الوثيقة · 提交文档</button></div><div id="esito" class="mu" aria-live="polite"></div>';
      h += '<div class="card pb"><b>Se il bottone non funziona · إذا لم يعمل الزر · 如果按钮不能用:</b> <a href="' + esc(O.piano) + '">Piano B</a> (bottone arancione). </div>';
    } else {
      h += '<div class="riga"><button class="v" data-act="scarica" style="width:100%;font-size:20px">1. Scarica il mio riepilogo · نزّل ملخصي · 下载我的总结</button></div><div id="esito" class="mu" aria-live="polite"></div>';
      h += '<div class="card pb"><b>2. Come lo carichi su Classroom (non provato in aula):</b><ol><li>Apri Classroom nel browser e clicca il riquadro del compito di oggi (1/12).</li><li>Clicca il bottone «Aggiungi o crea» nel riquadro «Il tuo lavoro».</li><li>Clicca «File», poi «Scegli i file dal dispositivo» e scegli il file che finisce con .txt nella cartella Download.</li><li>Clicca il bottone blu «Carica», poi il bottone blu «Consegna».</li></ol>' +
        '<div class="ar" lang="ar" dir="rtl">افتح Classroom ← الواجب ← «إضافة أو إنشاء» ← «ملف» ← اختر الملف .txt من مجلد التنزيلات ← «تحميل» ← «تسليم».</div><div class="zh" lang="zh">打开 Classroom → 今天的作业 →「添加或创建」→「文件」→ 在“下载”文件夹里选 .txt 文件 →「上传」→「提交」。</div></div>';
    }
    return h + '</div>';
  }

  /* ---------- pagina ---------- */
  function intestazione() {
    var h = '<h1>' + esc(TXT[O.parte].it) + '</h1><div class="ar" lang="ar" dir="rtl">' + esc(TXT[O.parte].ar) + '</div><div class="zh" lang="zh">' + esc(TXT[O.parte].zh) + '</div>';
    h += '<div class="card f5">' + tl('La pagina viene aggiornata spesso durante la lezione: premi F5 per vedere la versione nuova. I tuoi dati restano salvati su questo computer.', 'يتم تحديث الصفحة كثيرًا أثناء الدرس: اضغط F5 لرؤية النسخة الجديدة. بياناتك تبقى محفوظة على هذا الكمبيوتر.', '课上页面会经常更新:按 F5 查看新版本。你的数据保存在这台电脑上。') + '</div>';
    return h;
  }
  function schedaDati() {
    var P = S.P, h = '<div class="card"><h2>' + tl('I tuoi dati (esempi, non dati reali)', 'بياناتك (أمثلة وليست بيانات حقيقية)', '你的数据(例子,不是真实数据)').replace(/<div/g, '<span style="display:block"').replace(/<\/div>/g, '</span>') + '</h2><table class="dati">';
    h += '<tr><td>Risoluzione · الدقة · 分辨率</td><td><b>' + P.W + ' × ' + P.H + '</b> pixel</td></tr><tr><td>Colore · اللون · 颜色</td><td><b>' + P.B + '</b> bit per pixel</td></tr>';
    if (P.F > 0) h += '<tr><td>Fotogrammi · الإطارات · 帧率</td><td><b>' + P.F + '</b> fps</td></tr>';
    h += '<tr><td>File · الملف · 文件</td><td><b>' + P.S + '</b> MB</td></tr><tr><td>Video in streaming · بث الفيديو · 流媒体视频</td><td><b>' + P.R + '</b> Mbps</td></tr>';
    h += '<tr><td>Linea 1 · الخط 1 · 线路 1</td><td><b>' + esc(P.l1.n.it) + '</b> · ' + esc(P.l1.n.ar) + ' · ' + esc(P.l1.n.zh) + ': <b>' + P.l1.v + '</b> Mbps</td></tr><tr><td>Linea 2 · الخط 2 · 线路 2</td><td><b>' + esc(P.l2.n.it) + '</b> · ' + esc(P.l2.n.ar) + ' · ' + esc(P.l2.n.zh) + ': <b>' + P.l2.v + '</b> Mbps</td></tr></table>';
    return h + '<div class="cap">' + tl('Velocità di ESEMPIO: non sono i dati reali di nessun operatore. I calcoli li fai tu, con la tua calcolatrice.', 'سرعات كأمثلة فقط: ليست بيانات حقيقية لأي مشغّل. الحسابات تقوم بها أنت بآلتك الحاسبة.', '速度只是例子:不是任何运营商的真实数据。计算由你自己用计算器完成。') + '</div></div>';
  }
  function pagina() {
    etichette();
    var h = intestazione();
    h += '<div class="prog" id="prog"></div>';
    h += '<div class="card"><b>Cognome · اللقب · 姓:</b> ' + esc(S.codice) + ' <button data-act="cambia" class="r" style="padding:4px 10px;font-size:14px">Cambia · تغيير · 更换</button></div>';
    if (O.parte !== 'ora1') {
      h += '<div class="card conv"><h2>1 KB = 1000 byte</h2>' + t3(CONV) + '</div>' + schedaDati();
    }
    if (O.parte !== 'ora2') h += binHtml();
    if (O.parte !== 'ora1') h += sezioni();
    if (O.parte !== 'ora1' && O.quiz) h += '<div class="card"><h2>Quiz</h2><div class="riga"><button class="v" id="bquiz" disabled>Quiz (si apre in una scheda nuova) · الاختبار · 测验</button></div><div class="mu" id="quizmsg">Il quiz si apre quando il prof lo attiva: premi F5. · الاختبار يُفتح عندما يفعّله الأستاذ: اضغط F5. · 老师开启测验后会打开:请按 F5。</div></div>';
    h += consegnaHtml();
    h += '<div class="f5 card">' + tl('La pagina viene aggiornata spesso durante la lezione: premi F5.', 'يتم تحديث الصفحة كثيرًا: اضغط F5.', '页面会经常更新:按 F5。') + '</div>';
    $('app').innerHTML = h; aggiorna();
    var cc = $('conc'); if (cc) cc.addEventListener('input', function () { S.conc = cc.value; salva(); aggiorna(); });
    if (O.quiz && CONF.quiz_1inf_0112) { var b = $('bquiz'); b.disabled = false; b.onclick = function () { window.open(CONF.quiz_1inf_0112, '_blank', 'noopener'); }; $('quizmsg').textContent = 'Quando hai finito il quiz, chiudi la scheda e torna qui. · عند الانتهاء أغلق التبويب وعد إلى هنا. · 完成测验后关闭标签页回到这里。'; }
  }
  function inizio() {
    var cod = ls('c1inf-codice') || '';
    $('app').innerHTML = intestazione() + '<div class="card"><h2>' + tl('1. Scrivi il tuo COGNOME', '1. اكتب لقبك', '1. 写下你的姓').replace(/<div/g, '<span style="display:block"').replace(/<\/div>/g, '</span>') + '</h2>' +
      tl('Scrivi il tuo COGNOME, come sul registro (per esempio «Rossi»). Se in classe c\'è un compagno con lo stesso cognome, scrivi anche il nome: «Cognome Nome» (per esempio «Rossi Anna»). Con lo stesso cognome trovi sempre gli stessi esercizi.', 'اكتب لقبك (اسم العائلة) كما هو في السجل (مثلًا «Rossi»). إذا كان في الصف زميل له اللقب نفسه، اكتب الاسم أيضًا: «اللقب الاسم» (مثلًا «Rossi Anna»). مع اللقب نفسه تجد التمارين نفسها دائمًا.', '写下你的姓,和点名册上的一样(例如「Rossi」)。如果班里有同姓的同学,也要写名字:「姓 名」(例如「Rossi Anna」)。同一个姓总是得到同样的练习。') +
      '<div class="riga"><input id="cod" autocomplete="off" maxlength="40" value="' + esc(cod) + '" placeholder="Rossi"><button data-act="parti" class="v">Comincia · ابدأ · 开始</button></div><div id="cerr" class="ko"></div></div>';
  }

  function controlla(id, valore) {
    var d = trova(id), prev = S.ris[id] || {}, g = M.giudica(d, valore);
    S.ris[id] = { v: valore, s: g.s, k: g.k, t: (prev.t || 0) + (g.s === 'vuoto' ? 0 : 1) };
    salva(); ridisegna(id); segnale(id);
  }
  function ridisegna(id) {
    var el = $('d-' + id); if (!el) return;
    var r = S.ris[id] || {}; el.className = 'dom ' + (r.s === 'ok' ? 'ok' : (r.s === 'ko' ? 'ko' : ''));
    var f = $('f-' + id); if (f) f.innerHTML = fbHtml(id);
    aggiorna();
  }
  function reset(prefisso) { Object.keys(S.ris).forEach(function (k) { if (k.indexOf(prefisso) === 0) delete S.ris[k]; }); }

  function evento(e) {
    var t = e.target, a = t.getAttribute && t.getAttribute('data-act'); if (!a) return;
    if (e.type === 'change') {
      if (a === 'gat' || a === 'gres' || a === 'gfps') {
        var k = +t.getAttribute('data-k'), g = S.P.giochi[k];
        if (a === 'gat') g.attivo = t.checked; if (a === 'gres') { var p = t.value.split('x'); g.W = +p[0]; g.H = +p[1]; } if (a === 'gfps') g.F = +t.value;
        reset('C' + k); delete S.ris.Cmax; salva();
        var y = window.scrollY; pagina(); window.scrollTo(0, y);
      }
      return;
    }
    if (e.type !== 'click') return;
    var id = t.getAttribute('data-id');
    if (a === 'parti') {
      var c = $('cod').value.trim();
      if (M.norm(c).length < 1) { $('cerr').textContent = 'Scrivi il tuo cognome. · اكتب لقبك · 请写你的姓'; return; }
      avviaCodice(c);
    } else if (a === 'cambia') { inizio(); }
    else if (a === 'chk') { var el = $('i-' + id); controlla(id, el ? el.value : ''); }
    else if (a === 'sn') controlla(id, t.getAttribute('data-v'));
    else if (a === 'tog') {
      var r = S.ris[id] || { v: '00000000' }, bits = (r.v || '00000000').split(''), j = +t.getAttribute('data-j'); bits[j] = bits[j] === '1' ? '0' : '1';
      S.ris[id] = { v: bits.join(''), s: '', k: [], t: r.t || 0 }; salva();
      var cas = t.parentNode.children; for (var q = 0; q < 8; q++) { cas[q].textContent = bits[q]; cas[q].className = 'bt ' + (bits[q] === '1' ? 'on' : ''); } ridisegna(id);
    } else if (a === 'chkc') {
      var rr = S.ris[id] || { v: '00000000' }, gg = M.giudicaCaselle(trova(id).E, rr.v || '00000000');
      S.ris[id] = { v: rr.v || '00000000', s: gg.s, k: gg.k, t: (rr.t || 0) + 1 }; salva(); ridisegna(id); segnale(id);
    } else if (a === 'chkf') {
      var n = $('iFn').value.trim(), b = $('iFb').value.trim(), g2 = M.giudicaFallo(n, b), rf = S.ris.F || {};
      S.ris.F = { v: n + '|' + b, s: g2.s, k: g2.k, t: (rf.t || 0) + (g2.s === 'vuoto' ? 0 : 1) }; salva(); ridisegna('F'); segnale('F');
    } else if (a === 'vai') { var x = $('d-' + id) || $('sez-' + id); if (x) { x.scrollIntoView({ behavior: 'smooth', block: 'center' }); var i2 = $('i-' + id); if (i2) i2.focus(); } }
    else if (a === 'schermo') {
      var dpr = window.devicePixelRatio || 1, w = Math.round(screen.width * dpr), hh = Math.round(screen.height * dpr);
      S.mio = [w, hh]; $('mioschermo').textContent = 'Il browser dice: ' + w + ' × ' + hh + ' (può essere diverso se lo schermo è ingrandito)'; var y2 = window.scrollY;
      var msg = $('mioschermo').textContent; pagina(); $('mioschermo').textContent = msg; window.scrollTo(0, y2);
    } else if (a === 'cons') consegna();
    else if (a === 'scarica') scarica();
  }
  function avviaCodice(c) {
    S.codice = c; lw('c1inf-codice', c); S.P = M.genera(c, O.cfg); S.ris = {}; S.conc = ''; S.mio = null; carica(); pagina();
    window.scrollTo(0, 0);
  }

  UI = window.UI1 = {
    avvia: function (o) {
      O = o || {}; O.parte = O.parte || 'ora2'; O.piano = O.piano || 'piano-b.html';
      if (O.cfg === 'url') O.cfg = M.cfgDaUrl(location.search);
      var st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
      var app = $('app'); app.addEventListener('click', evento); app.addEventListener('change', evento);
      app.addEventListener('keydown', function (e) { if (e.key === 'Enter' && e.target.id && e.target.id.indexOf('i-') === 0) { var b = e.target.parentNode.querySelector('button[data-act=chk]'); if (b) b.click(); } else if (e.key === 'Enter' && (e.target.id === 'iFn' || e.target.id === 'iFb')) { var b2 = document.querySelector('button[data-act=chkf]'); if (b2) b2.click(); } else if (e.key === 'Enter' && e.target.id === 'cod') document.querySelector('button[data-act=parti]').click(); });
      inizio();
      if (O.consegna || O.quiz) {
        try { fetch('../verifica/config.json?t=' + Date.now()).then(function (r) { return r.json(); }).then(function (c) { CONF = c || {}; if (O.quiz && CONF.quiz_1inf_0112 && $('bquiz')) { $('bquiz').disabled = false; $('bquiz').onclick = function () { window.open(CONF.quiz_1inf_0112, '_blank', 'noopener'); }; } }).catch(function () { }); } catch (e) { }
      }
    },
    _stato: S
  };
  var UI;
})();
