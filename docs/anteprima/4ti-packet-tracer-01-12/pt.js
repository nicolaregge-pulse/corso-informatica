/* 4TI, 1/12/2026: percorso Packet Tracer e dispositivi reali. Un solo file per le tre ore.
   Cosa fa: nome dell'allievo, passi «Ho fatto!», barra di avanzamento, consegne con UN bottone (ora 3, 4, 5).
   Legge config.json (invio, attivo, indirizzi di esempio). Nessuna password, nessun comando del router o dello switch. */
(function () {
  var NODE = typeof module !== 'undefined' && module.exports;
  function ipok(s) {
    var m = /^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$/.exec(String(s == null ? '' : s).trim());
    if (!m) return null;
    var n = 0, i, b;
    for (i = 1; i <= 4; i++) { b = +m[i]; if (b > 255) return null; n = n * 256 + b; }
    return n;
  }
  function maskok(s) {
    var n = ipok(s); if (n === null) return null;
    var b = n.toString(2); while (b.length < 32) b = '0' + b;
    if (!/^1+0{2,}$/.test(b)) return null;   // uni seguiti da almeno due zeri (da /1 a /30)
    return n;
  }
  function rete(ip, m) { return ((ip & m) >>> 0); }
  function stessaRete(a, b, m) { return rete(a, m) === rete(b, m); }
  function parole(t) { return String(t || '').trim().split(/\s+/).filter(Boolean).length; }
  function numero(s) { var t = String(s == null ? '' : s).trim(); return /^\d{1,3}$/.test(t) ? +t : null; }
  // ping: sent = received + lost e l'esito scelto deve essere coerente con i numeri
  function pingErrori(esito, sent, rec, lost) {
    var S = numero(sent), R = numero(rec), L = numero(lost), e = [];
    if (!esito) e.push('Scegli che cosa hai letto nel ping.');
    if (S === null || R === null || L === null) { e.push('Scrivi i tre numeri Sent, Received e Lost.'); return e; }
    if (S < 1) e.push('Sent deve essere almeno 1.');
    if (R + L !== S) e.push('I numeri non tornano: Received + Lost deve fare Sent.');
    if (esito === 'reply' && L !== 0) e.push('Hai scelto «tutte le risposte» ma Lost non è 0.');
    if ((esito === 'timeout' || esito === 'unreachable') && R !== 0) e.push('Hai scelto un errore ma Received non è 0.');
    if (esito === 'parziale' && !(R > 0 && L > 0)) e.push('Hai scelto «alcune risposte»: Received e Lost devono essere tutti e due più di 0.');
    return e;
  }
  function coppiaErrori(ip1, ip2, mask) {
    var a = ipok(ip1), b = ipok(ip2), m = maskok(mask), e = [];
    if (a === null) e.push('Il primo indirizzo non è scritto bene (quattro numeri con i punti).');
    if (b === null) e.push('Il secondo indirizzo non è scritto bene (quattro numeri con i punti).');
    if (m === null) e.push('La maschera non è scritta bene (per esempio 255.255.255.0).');
    if (e.length) return e;
    if (a === b) e.push('I due PC hanno lo stesso indirizzo: devono essere diversi.');
    if (!stessaRete(a, b, m)) e.push('I due PC non sono nella stessa rete con questa maschera.');
    return e;
  }
  if (NODE) { module.exports = { ipok: ipok, maskok: maskok, stessaRete: stessaRete, pingErrori: pingErrori, coppiaErrori: coppiaErrori, parole: parole, numero: numero }; return; }

  var ID = '4ti-pt-0112', CONF = {}, PAG = '', PASSI = [], K_NOME = 'pt1201-nome', K_PASSI = 'pt1201-passi', ST = {};
  function $(i) { return document.getElementById(i); }
  function prendi(k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (x) { return d; } }
  function metti(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (x) {} }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function nome() { return String(($('nome') && $('nome').value) || prendi(K_NOME, '') || '').trim().replace(/\s+/g, ' '); }
  function pronto(f) { if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', f); else f(); }
  function pausa(ms) { return new Promise(function (ok) { setTimeout(ok, ms); }); }
  function posta(d) { return fetch(CONF.invio, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: 'd=' + encodeURIComponent(JSON.stringify(d)) }); }
  function postaForm(d) {
    var f = document.createElement('form'); f.method = 'POST'; f.action = CONF.invio; f.target = '_blank'; f.acceptCharset = 'UTF-8';
    var i = document.createElement('input'); i.type = 'hidden'; i.name = 'd'; i.value = JSON.stringify(d); f.appendChild(i);
    document.body.appendChild(f); f.submit(); f.remove();
  }
  function msg(id, ok, testo) { var m = $(id); if (!m) return; m.className = 'msg ' + (ok ? 'ok' : 'ko'); m.textContent = testo; }
  function errori(id, lista) { var m = $(id); if (!m) return; m.innerHTML = lista.length ? lista.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') : ''; }

  // ---- passi
  function disegnaPassi() {
    var els = document.querySelectorAll('.passo[data-p]'), fatti = 0, primo = true;
    for (var i = 0; i < els.length; i++) {
      var id = els[i].getAttribute('data-p'), ok = !!ST[id], b = els[i].querySelector('button.fai');
      els[i].classList.toggle('ok', ok); els[i].classList.toggle('adesso', !ok && primo);
      if (ok) fatti++; else primo = false;
      if (b && !b.hasAttribute('data-auto')) { if (!b.getAttribute('data-l')) b.setAttribute('data-l', b.textContent); b.textContent = ok ? '✔ Fatto' : b.getAttribute('data-l'); b.disabled = ok; }
      var tag = els[i].querySelector('.tag'); if (tag) tag.textContent = ok ? 'FATTO' : (els[i].classList.contains('adesso') ? 'ADESSO' : 'da fare');
    }
    if ($('cont')) $('cont').textContent = 'Passi fatti: ' + fatti + ' su ' + els.length;
    if ($('barra')) $('barra').style.width = (els.length ? Math.round(100 * fatti / els.length) : 0) + '%';
    return { fatti: fatti, tot: els.length };
  }
  function segnala(id) {
    var n = nome(); if (!CONF.attivo || !CONF.invio || n.length < 1) return;
    var r = disegnaPassi();
    posta({ id: ID, modo: 'avanzamento', classe: '4TI', nome: n, pagina: PAG, passo: id, fatti: r.fatti, totale: r.tot, quando: new Date().toISOString() }).catch(function () {});
  }
  function segna(id) { if (ST[id]) return; ST[id] = new Date().toISOString(); metti(K_PASSI, ST); disegnaPassi(); segnala(id); }
  function avviaPassi() {
    ST = prendi(K_PASSI, {}) || {};
    var els = document.querySelectorAll('.passo[data-p]');
    for (var i = 0; i < els.length; i++) (function (el) { var b = el.querySelector('button.fai'); if (b && !b.hasAttribute('data-auto')) b.onclick = function () { segna(el.getAttribute('data-p')); }; })(els[i]);
    disegnaPassi();
  }

  // ---- file (screenshot e .pkt) in pezzi
  var PEZZO = 200000;
  function leggiFile(inp, tipo, cb) {
    var f = inp.files && inp.files[0]; if (!f) return cb(null);
    var r = new FileReader();
    r.onload = function () {
      var url = String(r.result);
      if (tipo !== 'img') return cb({ nome: f.name, tipo: f.type || 'application/octet-stream', b64: url.split(',')[1] || '', originale: f.name, grande: f.size > 1200000 });
      var im = new Image();
      im.onload = function () {
        try {
          var w = Math.min(1600, im.naturalWidth), h = Math.round(im.naturalHeight * w / im.naturalWidth), c = document.createElement('canvas');
          c.width = w; c.height = h; c.getContext('2d').drawImage(im, 0, 0, w, h);
          cb({ nome: 'screenshot.jpg', tipo: 'image/jpeg', b64: c.toDataURL('image/jpeg', 0.85).split(',')[1], originale: f.name });
        } catch (x) { cb({ nome: f.name, tipo: f.type, b64: url.split(',')[1], originale: f.name }); }
      };
      im.onerror = function () { cb({ nome: f.name, tipo: f.type, b64: url.split(',')[1], originale: f.name }); };
      im.src = url;
    };
    r.readAsDataURL(f);
  }
  function costruisciInvii(cosa, dati, file) {
    var out = [], base = { id: ID + '-' + PAG, modo: 'verifica', classe: '4TI', nome: nome(), ora: PAG, chiave: Date.now().toString(36) };
    (file || []).forEach(function (F) {
      if (!F) return;
      var parti = Math.max(1, Math.ceil(F.b64.length / PEZZO));
      for (var k = 0; k < parti; k++) out.push(Object.assign({}, base, { cosa: F.etichetta, file: F.nome, tipo: F.tipo, originale: F.originale, parte: k + 1, parti: parti, base64: F.b64.slice(k * PEZZO, (k + 1) * PEZZO), quando: new Date().toISOString() }));
    });
    out.push(Object.assign({}, base, { cosa: cosa, dati: dati, files: (file || []).filter(Boolean).map(function (F) { return F.etichetta; }), consegnata: true, quando: new Date().toISOString() }));
    return out;
  }
  async function invia(inv, idMsg, idBt, chiave) {
    if (!CONF.attivo || !CONF.invio) { msg(idMsg, false, 'ANTEPRIMA: invio spento. Sarebbero partiti ' + inv.length + ' invii.'); return false; }
    $(idBt).disabled = true; msg(idMsg, true, 'Sto mandando…');
    try {
      for (var i = 0; i < inv.length - 1; i++) { await posta(inv[i]); msg(idMsg, true, 'Sto mandando i file… ' + Math.round((i + 1) / (inv.length - 1) * 100) + '%'); await pausa(1300); }
      postaForm(inv[inv.length - 1]);
      msg(idMsg, true, 'Mandato! Si è aperta una scheda con scritto che la consegna è arrivata. Se non la vedi, consegna anche su Classroom.');
      metti(chiave, new Date().toISOString()); return true;
    } catch (x) { msg(idMsg, false, 'Non è partito. Premi di nuovo il bottone verde oppure consegna su Classroom.'); $(idBt).disabled = false; return false; }
  }

  // ---- ora 3: prima rete
  function ora3() {
    var C = ['n3_ip1', 'n3_ip2', 'n3_mask', 'n3_esito', 'n3_sent', 'n3_rec', 'n3_lost'], D = prendi('pt1201-o3', {});
    C.forEach(function (k) { if (D[k] != null) $(k).value = D[k]; $(k).addEventListener('input', ctrl); $(k).addEventListener('change', ctrl); });
    $('nome').addEventListener('input', ctrl); $('n3_img').addEventListener('change', ctrl);
    function ctrl() {
      C.forEach(function (k) { D[k] = $(k).value; }); metti('pt1201-o3', D);
      var e = coppiaErrori(D.n3_ip1, D.n3_ip2, D.n3_mask).concat(pingErrori(D.n3_esito, D.n3_sent, D.n3_rec, D.n3_lost));
      if (nome().length < 1) e.unshift('Scrivi il tuo COGNOME in alto (come sul registro); se c\'è un compagno con lo stesso cognome, scrivi anche il nome.');
      errori('n3_err', e); $('n3_manda').disabled = e.length > 0; return e.length === 0;
    }
    $('n3_manda').onclick = function () {
      if (!ctrl()) return;
      leggiFile($('n3_img'), 'img', function (img) {
        if (img) img.etichetta = 'screenshot';
        var dati = { ip1: D.n3_ip1.trim(), ip2: D.n3_ip2.trim(), maschera: D.n3_mask.trim(), esito: D.n3_esito, sent: +D.n3_sent, ricevuti: +D.n3_rec, persi: +D.n3_lost };
        invia(costruisciInvii('pt_ora3', dati, [img]), 'n3_msg', 'n3_manda', 'pt1201-consegnato-o3').then(function (ok) { if (ok) segna('o3-12'); });
      });
    };
    ctrl();
  }

  // ---- ora 4: schede dei dispositivi reali e collegamenti
  var DEV = [['fw', 'Firewall', 'o4-fw'], ['sw1', 'Switch 1', 'o4-sw'], ['sw2', 'Switch 2', 'o4-sw'], ['sw3', 'Switch 3', 'o4-sw'], ['ap1', 'Access point 1', 'o4-ap'], ['ap2', 'Access point 2', 'o4-ap']];
  var LED = ['verde fisso', 'verde lampeggiante', 'arancione', 'rosso', 'blu', 'tutti spenti'];
  function schedaErrori(d) {
    var e = [];
    if (parole(d.modello) < 1) e.push('Scrivi il modello come sta scritto sull\'etichetta (se non si legge scrivi «non si legge»).');
    if (parole(d.dove) < 1) e.push('Scrivi dove si trova il dispositivo.');
    var P = numero(d.porte), U = numero(d.usate);
    if (P === null) e.push('Scrivi quante porte vedi (un numero).');
    if (U === null) e.push('Scrivi quante porte hanno un cavo (un numero, anche 0).');
    if (P !== null && U !== null && U > P) e.push('Le porte con il cavo non possono essere più delle porte.');
    if (!d.led || !d.led.length) e.push('Scegli almeno un colore di LED che vedi.');
    return e;
  }
  function ora4() {
    var D = prendi('pt1201-o4', { schede: {}, link: [] }), box = $('schede');
    DEV.forEach(function (v) {
      var id = v[0], s = D.schede[id] = D.schede[id] || { modello: '', dove: '', porte: '', usate: '', led: [] }, el = document.querySelector('.passo[data-p="o4-' + id + '"] .campi');
      if (!el) return;
      el.innerHTML = '<label>Modello (come sta scritto sull\'etichetta)</label><input type="text" data-c="modello" autocomplete="off">' +
        '<label>Dove si trova</label><input type="text" data-c="dove" autocomplete="off">' +
        '<label>Quante porte vedi</label><input type="text" inputmode="numeric" maxlength="3" data-c="porte">' +
        '<label>Quante porte hanno un cavo</label><input type="text" inputmode="numeric" maxlength="3" data-c="usate">' +
        '<label>Colori dei LED che vedi</label><div class="ind">' + LED.map(function (l) { return '<label><input type="checkbox" data-led="' + esc(l) + '"> ' + esc(l) + '</label>'; }).join('') + '</div>' +
        '<ul class="err" data-e="1"></ul>';
      var inp = el.querySelectorAll('input[data-c]'), cks = el.querySelectorAll('input[data-led]');
      Array.prototype.forEach.call(inp, function (i) { i.value = s[i.getAttribute('data-c')] || ''; i.addEventListener('input', agg); });
      Array.prototype.forEach.call(cks, function (c) { c.checked = (s.led || []).indexOf(c.getAttribute('data-led')) >= 0; c.addEventListener('change', agg); });
      var bt = document.querySelector('.passo[data-p="o4-' + id + '"] button.fai'); bt.setAttribute('data-auto', '1');
      bt.onclick = function () { if (!schedaErrori(s).length) { segna('o4-' + id); bt.textContent = '✔ Fatto'; bt.disabled = true; } };
      function agg() {
        Array.prototype.forEach.call(inp, function (i) { s[i.getAttribute('data-c')] = i.value.trim(); });
        s.led = Array.prototype.filter.call(cks, function (c) { return c.checked; }).map(function (c) { return c.getAttribute('data-led'); });
        metti('pt1201-o4', D); var e = schedaErrori(s); el.querySelector('ul[data-e]').innerHTML = e.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('');
        if (!ST['o4-' + id]) bt.disabled = e.length > 0; ctrlTutto();
      }
      if (ST['o4-' + id]) { bt.textContent = '✔ Fatto'; bt.disabled = true; } else bt.disabled = schedaErrori(s).length > 0;
    });
    // collegamenti
    var tab = $('righe'); if (!D.link.length) for (var j = 0; j < 8; j++) D.link.push({ da: '', a: '' });
    function righe() {
      tab.innerHTML = D.link.map(function (r, i) { return '<tr><td><input type="text" data-r="' + i + '" data-k="da" value="' + esc(r.da) + '" placeholder="Switch 1, porta 3"></td><td><input type="text" data-r="' + i + '" data-k="a" value="' + esc(r.a) + '" placeholder="Access point 1"></td></tr>'; }).join('');
      Array.prototype.forEach.call(tab.querySelectorAll('input'), function (i) { i.addEventListener('input', function () { D.link[+i.getAttribute('data-r')][i.getAttribute('data-k')] = i.value.trim(); metti('pt1201-o4', D); ctrlTutto(); }); });
    }
    righe();
    $('piu').onclick = function () { if (D.link.length < 16) { D.link.push({ da: '', a: '' }); righe(); } };
    function piene() { return D.link.filter(function (r) { return parole(r.da) && parole(r.a); }); }
    function ctrlTutto() {
      var p = piene(), pass = !!document.querySelector('.passo[data-p="o4-map"] button.fai');
      $('conta_link').textContent = 'Collegamenti scritti: ' + p.length;
      var bm = document.querySelector('.passo[data-p="o4-map"] button.fai'); bm.setAttribute('data-auto', '1');
      if (!ST['o4-map']) bm.disabled = p.length < 1;
      var mancano = DEV.filter(function (v) { return schedaErrori(D.schede[v[0]]).length; }).map(function (v) { return v[1]; }), e = [];
      if (mancano.length) e.push('Schede da finire: ' + mancano.join(', ') + '.');
      if (!p.length) e.push('Scrivi almeno un collegamento.');
      if (nome().length < 1) e.push('Scrivi il tuo COGNOME in alto (come sul registro); se c\'è un compagno con lo stesso cognome, scrivi anche il nome.');
      errori('n4_err', e); $('n4_manda').disabled = e.length > 0; return e.length === 0;
    }
    var bm = document.querySelector('.passo[data-p="o4-map"] button.fai'); bm.setAttribute('data-auto', '1');
    bm.onclick = function () { if (piene().length) { segna('o4-map'); bm.textContent = '✔ Fatto'; bm.disabled = true; } };
    if (ST['o4-map']) { bm.textContent = '✔ Fatto'; bm.disabled = true; }
    $('nome').addEventListener('input', ctrlTutto);
    $('n4_manda').onclick = function () {
      if (!ctrlTutto()) return;
      invia(costruisciInvii('pt_dispositivi', { schede: D.schede, collegamenti: piene() }, []), 'n4_msg', 'n4_manda', 'pt1201-consegnato-o4').then(function (ok) { if (ok) segna('o4-fine'); });
    };
    ctrlTutto();
  }

  // ---- ora 5: schema in Packet Tracer, confronto, consegna
  function ora5() {
    var C = ['n5_esito', 'n5_sent', 'n5_rec', 'n5_lost', 'n5_pc', 'n5_uguale', 'n5_diverso', 'n5_manca'], D = prendi('pt1201-o5', {});
    C.forEach(function (k) { if (D[k] != null) $(k).value = D[k]; $(k).addEventListener('input', ctrl); $(k).addEventListener('change', ctrl); });
    $('nome').addEventListener('input', ctrl); $('n5_img').addEventListener('change', ctrl); $('n5_pkt').addEventListener('change', ctrl);
    // la mappa dell'ora 4, riletta dalla memoria del browser
    var M = prendi('pt1201-o4', null), el = $('mia_mappa');
    if (el) {
      var L = M && M.link ? M.link.filter(function (r) { return parole(r.da) && parole(r.a); }) : [];
      el.innerHTML = L.length ? '<ul>' + L.map(function (r) { return '<li>' + esc(r.da) + ' → ' + esc(r.a) + '</li>'; }).join('') + '</ul>' : '<p class="mu">La tua mappa dell\'ora 4 non è su questo computer: riscrivi qui sotto, nel confronto, come sono collegati i dispositivi veri.</p>';
    }
    function ctrl() {
      C.forEach(function (k) { D[k] = $(k).value; }); metti('pt1201-o5', D);
      var e = pingErrori(D.n5_esito, D.n5_sent, D.n5_rec, D.n5_lost);
      if (numero(D.n5_pc) === null || +D.n5_pc < 1) e.push('Scrivi quanti PC hai messo (un numero).');
      if (parole(D.n5_uguale) < 3) e.push('Scrivi che cosa è uguale tra schema vero e Packet Tracer (almeno tre parole).');
      if (parole(D.n5_diverso) < 3) e.push('Scrivi che cosa è diverso (almeno tre parole).');
      if (parole(D.n5_manca) < 3) e.push('Scrivi che cosa non si vede in Packet Tracer (almeno tre parole).');
      if (nome().length < 1) e.push('Scrivi il tuo COGNOME in alto (come sul registro); se c\'è un compagno con lo stesso cognome, scrivi anche il nome.');
      errori('n5_err', e); $('n5_manda').disabled = e.length > 0; return e.length === 0;
    }
    $('n5_manda').onclick = function () {
      if (!ctrl()) return;
      leggiFile($('n5_img'), 'img', function (img) {
        leggiFile($('n5_pkt'), 'pkt', function (pkt) {
          if (img) img.etichetta = 'screenshot'; if (pkt) pkt.etichetta = 'pkt';
          if ((!img || !pkt) && !confirm('Manca ' + (!img ? 'lo screenshot' : 'il file .pkt') + '. Mandi lo stesso? Poi consegna anche l\'altro su Classroom.')) return;
          if (pkt && pkt.grande && !confirm('Il file .pkt è grande e potrebbe non arrivare. Mandi lo stesso? Consegnalo anche su Classroom.')) return;
          var dati = { ping: { esito: D.n5_esito, sent: +D.n5_sent, ricevuti: +D.n5_rec, persi: +D.n5_lost }, pc: +D.n5_pc, uguale: D.n5_uguale.trim(), diverso: D.n5_diverso.trim(), manca: D.n5_manca.trim() };
          invia(costruisciInvii('pt_ora5', dati, [img, pkt]), 'n5_msg', 'n5_manda', 'pt1201-consegnato-o5').then(function (ok) { if (ok) segna('o5-fine'); });
        });
      });
    };
    ctrl();
  }


  // ---- quiz di ripasso sul sito: 4 chiuse corrette da sole, 6 aperte per il Professore; consegna col meccanismo esistente
  function quiz() {
    var K = 'pt1201-quiz', D = prendi(K, { n: 0 }), tutte = document.querySelectorAll('.dq');
    function valori() {
      var V = {};
      Array.prototype.forEach.call(tutte, function (s) {
        var q = s.getAttribute('data-q'), t = s.getAttribute('data-tipo');
        if (t === 'aperta') V[q] = s.querySelector('textarea').value.trim();
        else V[q] = Array.prototype.filter.call(s.querySelectorAll('input'), function (i) { return i.checked; }).map(function (i) { return i.value; }).sort().join(',');
      });
      return V;
    }
    $('q_manda').onclick = function () {
      var V = valori(), e = [], giuste = 0, chiuse = 0;
      if (nome().length < 1) e.push('Scrivi il tuo COGNOME in alto (come sul registro); se c\'è un compagno con lo stesso cognome, scrivi anche il nome.');
      Array.prototype.forEach.call(tutte, function (s) {
        var q = s.getAttribute('data-q'), t = s.getAttribute('data-tipo'), n = s.querySelector('h3').textContent.split('.')[0];
        if (t === 'aperta') { if (parole(V[q]) < 1) e.push('Rispondi alla domanda ' + n + '.'); return; }
        if (!V[q]) e.push('Scegli una risposta alla domanda ' + n + '.');
      });
      errori('q_err', e); if (e.length) return;
      Array.prototype.forEach.call(tutte, function (s) {
        var t = s.getAttribute('data-tipo'); if (t === 'aperta') return;
        var q = s.getAttribute('data-q'), ok = s.getAttribute('data-ok').split(',').sort().join(',') === V[q], r = s.querySelector('.ris');
        chiuse++; if (ok) giuste++;
        r.hidden = false; r.className = 'ris' + (ok ? '' : ' ko'); r.textContent = (ok ? 'Giusto. ' : 'Non è questa. ') + r.getAttribute('data-sp');
      });
      D.n = (D.n || 0) + 1; metti(K, D);
      var dati = { tentativo: D.n, chiuse: { giuste: giuste, su: chiuse }, risposte: V };
      invia(costruisciInvii('pt_quiz', dati, []), 'q_msg', 'q_manda', 'pt1201-consegnato-quiz').then(function (ok) {
        $('q_manda').disabled = false; $('q_manda').textContent = 'Consegna di nuovo il quiz';
        if (ok) msg('q_msg', true, 'Mandato. Chiuse giuste: ' + giuste + ' su ' + chiuse + '. Le risposte scritte le corregge il Professore. Puoi rifare il quiz.');
      });
    };
  }

  pronto(function () {
    PAG = document.body.getAttribute('data-pagina') || '';
    fetch('config.json?t=' + Date.now(), { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (c) { CONF = c || {}; riempi(); }).catch(function () { CONF = {}; });
    if ($('nome')) { $('nome').value = prendi(K_NOME, '') || ''; $('nome').addEventListener('input', function () { metti(K_NOME, $('nome').value.trim()); }); }
    avviaPassi();
    if (PAG === 'o3') ora3(); else if (PAG === 'o4') ora4(); else if (PAG === 'o5') ora5(); else if (PAG === 'quiz') quiz();
    if (PAG === 'index') { var S = ST, n = Object.keys(S).length; if ($('tot')) $('tot').textContent = n ? ('Passi fatti finora, in tutte le ore: ' + n) : 'Non hai ancora fatto nessun passo.'; }
  });
  function riempi() {   // indirizzi di esempio e posto dei dispositivi: li può cambiare il Professore in config.json
    var A = CONF.indirizzi || null, el;
    if (A) ['rete', 'maschera', 'gw', 'pc1', 'pc2'].forEach(function (k) { var els = document.querySelectorAll('[data-ind="' + k + '"]'); Array.prototype.forEach.call(els, function (e) { if (A[k]) e.textContent = A[k]; }); });
    var tag = CONF.indirizzi_tipo || 'esempio'; Array.prototype.forEach.call(document.querySelectorAll('[data-ind-tipo]'), function (e) { e.textContent = tag === 'esempio' ? 'esempio' : 'dati dal Professore'; });
    el = $('dove'); if (el && CONF.dove_dispositivi) el.textContent = CONF.dove_dispositivi;
    el = $('quiz_pt'); if (el && CONF.quiz_pt) { el.href = CONF.quiz_pt; el.style.display = 'block'; }
  }
})();
