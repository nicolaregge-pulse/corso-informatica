/* motore.js v1.0 (30/11/2026) - 1INF, lezione del 1/12/2026: dal binario al download.
   Esercizi personalizzati da un codice (per esempio il COGNOME dell'allievo), controllo GIUSTO/SBAGLIATO
   con suggerimenti sugli errori tipici. Non mostra mai la soluzione.
   CONVENZIONE (decisione del docente, 30/11/2026): standard SI, 1 KB = 1000 byte, 1 MB = 1000 KB, 1 GB = 1000 MB.
   TOLLERANZA: i risultati interi si accettano solo esatti; gli altri entro lo 0,5% o entro l'arrotondamento scritto
   (al massimo 5%). Funziona nel browser e in Node. */
(function (root) {
  'use strict';
  var M = { versione: '1.0', BASE: 1000 };
  function T(it, ar, zh) { return { it: it, ar: ar, zh: zh }; }
  M.T = T;

  /* ---------- messaggi (italiano, arabo, cinese) ---------- */
  M.MSG = {
    ok: T('GIUSTO', 'صحيح', '正确'),
    ko: T('SBAGLIATO', 'خطأ', '错误'),
    nan: T('Scrivi un numero.', 'اكتب رقمًا.', '请写一个数字。'),
    siNo: T('Rispondi SI oppure NO.', 'أجب بـ SI أو NO (نعم أو لا).', '请回答 SI(是)或 NO(否)。'),
    virgola: T('Per i decimali usa la virgola (per esempio 2,5). Il punto separa le migliaia.', 'للكسور العشرية استخدم الفاصلة (مثلًا 2,5). النقطة تفصل الآلاف.', '小数用逗号(例如 2,5)。点号用来分隔千位。'),
    arrot: T('Ci sei vicino: controlla gli arrotondamenti (scrivi almeno 2 decimali).', 'أنت قريب: راجع التقريب (اكتب رقمين عشريين على الأقل).', '很接近了:检查四舍五入(至少写两位小数)。'),
    schema_px: T('Il disegno è solo uno schema: usa il numero della tua risoluzione, che trovi in «I tuoi dati».', 'الرسم مجرد مخطط: استخدم رقم الدقة الخاصة بك، وستجده في «بياناتك».', '图只是示意图:请用你自己的分辨率数字,你可以在「你的数据」里找到。'),
    generico_w: T('Non ci siamo. Guarda il primo numero della risoluzione in «I tuoi dati»: è la larghezza.', 'هذه ليست الإجابة الصحيحة. انظر إلى الرقم الأول من الدقة في «بياناتك»: إنه العرض.', '不对。看「你的数据」里分辨率的第一个数:它是宽度。'),
    generico_h: T('Non ci siamo. Guarda il secondo numero della risoluzione in «I tuoi dati»: è l\'altezza.', 'هذه ليست الإجابة الصحيحة. انظر إلى الرقم الثاني من الدقة في «بياناتك»: إنه الارتفاع.', '不对。看「你的数据」里分辨率的第二个数:它是高度。'),
    generico: T('Non ci siamo. Rifai il conto un passo per volta.', 'هذه ليست الإجابة الصحيحة. أعد الحساب خطوة بخطوة.', '不对。一步一步重新算。'),
    unita: T('Controlla le unità: tra byte, KB, MB e GB si moltiplica o si divide per 1000.', 'راجع الوحدات: بين البايت وKB وMB وGB نضرب أو نقسم على 1000.', '检查单位:字节、KB、MB、GB 之间要乘或除以 1000。'),
    div8: T('Hai dimenticato di dividere per 8: 1 byte = 8 bit.', 'نسيت القسمة على 8: 1 بايت = 8 بت.', '你忘了除以 8:1 字节 = 8 位。'),
    molt8: T('Qui non si divide per 8: si moltiplica per 8 (1 byte = 8 bit).', 'هنا لا نقسم على 8 بل نضرب في 8 (1 بايت = 8 بت).', '这里不是除以 8,而是乘以 8(1 字节 = 8 位)。'),
    mb_mbps: T('Hai confuso MB (byte) e Mbps (bit): prima porta il file in megabit (×8).', 'خلطت بين MB (بايت) وMbps (بت): حوّل الملف أولًا إلى ميغابت (×8).', '你把 MB(字节)和 Mbps(位)弄混了:先把文件换成兆位(×8)。'),
    gia8: T('Hai già diviso per 8: qui chiedo i bit, il ÷8 viene dopo.', 'قسمت على 8 بالفعل: هنا أسأل عن البتات، والقسمة على 8 تأتي بعد.', '你已经除以 8 了:这里问的是位,÷8 在后面。'),
    kb_da_byte: T('Questi sono byte: per passare ai KB si divide per 1000.', 'هذه بايتات: للانتقال إلى KB نقسم على 1000.', '这是字节:换成 KB 要除以 1000。'),
    mb_da_kb: T('Questi sono KB: per passare ai MB si divide ancora per 1000.', 'هذه KB: للانتقال إلى MB نقسم على 1000 مرة أخرى.', '这是 KB:换成 MB 还要再除以 1000。'),
    sono_mb: T('Questo numero è in MB, non in KB.', 'هذا الرقم بـ MB وليس بـ KB.', '这个数字是 MB,不是 KB。'),
    sono_gb: T('Questo numero è in GB, non in MB.', 'هذا الرقم بـ GB وليس بـ MB.', '这个数字是 GB,不是 MB。'),
    gb_da_mb: T('Questi sono MB: per i GB dividi per 1000.', 'هذه MB: للحصول على GB اقسم على 1000.', '这是 MB:换成 GB 要除以 1000。'),
    parti_bit: T('Sei partito dai bit: prima passa ai byte (÷8).', 'بدأت من البتات: حوّل أولًا إلى بايتات (÷8).', '你是从位开始算的:先换成字节(÷8)。'),
    mille: T('Qui si conta 1000 (1 KB = 1000 byte), non 1024.', 'هنا نعدّ بـ 1000 (1 KB = 1000 بايت) وليس 1024.', '这里按 1000 计算(1 KB = 1000 字节),不是 1024。'),
    somma_px: T('Hai sommato: i pixel si trovano moltiplicando larghezza × altezza.', 'جمعت: نجد البكسلات بضرب العرض × الارتفاع.', '你做了加法:像素总数要用宽度 × 高度相乘。'),
    due_volte: T('Hai usato due volte la stessa misura: servono larghezza E altezza.', 'استخدمت القياس نفسه مرتين: نحتاج العرض والارتفاع معًا.', '你把同一个数用了两次:需要宽度和高度。'),
    no_bitpx: T('Hai dimenticato i bit di ogni pixel: moltiplica per la profondità del colore.', 'نسيت بتات كل بكسل: اضرب في عمق اللون.', '你忘了每个像素的位数:要乘以颜色深度。'),
    no_fps: T('Hai dimenticato i fotogrammi al secondo (fps).', 'نسيت الإطارات في الثانية (fps).', '你忘了每秒帧数(fps)。'),
    un_secondo: T('Questo vale per 1 secondo: un minuto ha 60 secondi.', 'هذا لثانية واحدة: الدقيقة 60 ثانية.', '这是 1 秒的量:1 分钟有 60 秒。'),
    scambio_wh: T("Hai scritto l'altezza: la larghezza è il primo numero della risoluzione.", 'كتبت الارتفاع: العرض هو الرقم الأول في الدقة.', '你写的是高度:宽度是分辨率里的第一个数。'),
    n_colori: T('Questo è il numero di bit, non di colori: i colori sono 2 per se stesso tante volte quanti sono i bit.', 'هذا عدد البتات وليس عدد الألوان: الألوان = 2 مضروبة في نفسها بعدد البتات.', '这是位数,不是颜色数:颜色数 = 2 连乘「位数」次。'),
    molt_colori: T('Non si moltiplica per i bit: i colori sono 2 × 2 × 2 … (tante volte quanti sono i bit).', 'لا نضرب في عدد البتات: الألوان 2 × 2 × 2 … (بعدد البتات).', '不是乘以位数:颜色数是 2 × 2 × 2 …(乘「位数」次)。'),
    capovolto: T('Hai capovolto la divisione: tempo = quantità ÷ velocità.', 'قلبت القسمة: الزمن = الكمية ÷ السرعة.', '除法颠倒了:时间 = 数量 ÷ 速度。'),
    minuti: T('Questo sembra in minuti: ti chiedo i secondi.', 'يبدو هذا بالدقائق: أطلب الثواني.', '这看起来是分钟:我要的是秒。'),
    un_minuto: T("Hai contato un minuto, non un'ora.", 'حسبت دقيقة وليس ساعة.', '你算的是 1 分钟,不是 1 小时。'),
    confronto: T('Confronta i Mbps della linea con i Mbps del video: stessa unità, e la linea deve essere almeno uguale.', 'قارن Mbps الخط مع Mbps الفيديو: الوحدة نفسها، ويجب أن يكون الخط مساويًا على الأقل.', '比较线路的 Mbps 和视频的 Mbps:单位要一样,线路至少要不小于视频。'),
    bit_non_byte: T('Qui i dati si contano in bit al secondo: non dividere per 8.', 'هنا نعدّ البيانات بالبت في الثانية: لا تقسم على 8.', '这里数据按每秒位数计算:不要除以 8。'),
    mega: T('Hai scritto bit al secondo: dividi per 1.000.000 per avere i Mbps.', 'كتبت بت في الثانية: اقسم على 1.000.000 للحصول على Mbps.', '你写的是每秒位数:除以 1.000.000 才是 Mbps。'),
    gbps: T('Questo è in Gbps: ti chiedo i Mbps.', 'هذا بـ Gbps: أطلب Mbps.', '这是 Gbps:我要的是 Mbps。'),
    mille_mbps: T('Qui si conta 1000: 1 Mbps = 1.000.000 bit al secondo.', 'هنا نعدّ بـ 1000: 1 Mbps = 1.000.000 بت في الثانية.', '这里按 1000 计算:1 Mbps = 1.000.000 位/秒。'),
    no_24: T('Hai dimenticato i 24 bit di ogni pixel.', 'نسيت 24 بت لكل بكسل.', '你忘了每个像素的 24 位。'),
    inverso: T('Hai letto le caselle al contrario: la prima a sinistra vale 128.', 'قرأت الخانات بالعكس: الخانة الأولى من اليسار قيمتها 128.', '你把格子读反了:最左边的格子是 128。'),
    conta1: T('Hai contato gli 1: devi sommare i valori delle caselle accese.', 'عددت الواحدات: يجب أن تجمع قيم الخانات المضاءة.', '你数了 1 的个数:应该把亮着的格子的数值加起来。'),
    come_dec: T('Hai letto il numero binario come se fosse decimale.', 'قرأت الرقم الثنائي كأنه عشري.', '你把二进制数当成十进制数读了。'),
    troppo_grande: T('La somma delle caselle accese è più grande del numero.', 'مجموع الخانات المضاءة أكبر من الرقم.', '亮着的格子之和比这个数大。'),
    troppo_piccola: T('La somma delle caselle accese è più piccola del numero.', 'مجموع الخانات المضاءة أصغر من الرقم.', '亮着的格子之和比这个数小。'),
    otto_cifre: T('Il byte ha 8 cifre: metti gli zeri davanti.', 'البايت له 8 أرقام: ضع الأصفار في البداية.', '一个字节有 8 位:前面要补 0。'),
    solo01: T('Nel binario ci sono solo 0 e 1.', 'في النظام الثنائي توجد فقط 0 و1.', '二进制里只有 0 和 1。'),
    fuori: T('Scegli un numero da 1 a 255.', 'اختر رقمًا من 1 إلى 255.', '请选一个 1 到 255 的数。'),
    scelta: T('Scegli uno dei tuoi giochi.', 'اختر إحدى ألعابك.', '请选择你的一个游戏。'),
    scelta_ko: T('Confronta i Mbps che hai calcolato per i tuoi giochi: qual è il più grande?', 'قارن قيم Mbps التي حسبتها لألعابك: أيها الأكبر؟', '比较你为各个游戏算出的 Mbps:哪个最大?')
  };

  /* ---------- dati di ESEMPIO (non sono dati reali) ---------- */
  M.RES = [[640, 480], [1024, 768], [1280, 720], [1600, 900], [1920, 1080]];
  M.RESG = [[1280, 720], [1920, 1080], [2560, 1440], [3840, 2160]];
  M.BIT = [8, 16, 24];
  M.FPS = [24, 25, 30, 60];
  M.FPSG = [30, 60, 120, 144];
  M.FILE = [250, 400, 600, 800, 1200, 2500];
  M.BITRATE = [3, 5, 8, 15, 25];
  M.LINEE = [
    [T('Telefono con 4G', 'الهاتف مع 4G', '手机用 4G'), 40],
    [T('Computer con ADSL di casa', 'كمبيوتر مع ADSL في البيت', '家里 ADSL 的电脑'), 8],
    [T('Computer con Wi-Fi della scuola', 'كمبيوتر مع Wi-Fi المدرسة', '用学校 Wi-Fi 的电脑'), 100],
    [T('Console con fibra di casa', 'جهاز ألعاب مع الألياف الضوئية في البيت', '家里光纤的游戏机'), 300],
    [T('Smart TV con fibra veloce', 'تلفزيون ذكي مع ألياف ضوئية سريعة', '光纤很快的智能电视'), 1000]
  ];
  /* giochi del corso, giocabili nel browser, nessuna installazione (file in docs/) */
  M.GIOCHI = [
    ['Torre di Hanoi', '../1inf-giochi/hanoi.html'],
    ['Labirinto', '../1inf-giochi/labirinto.html'],
    ['Memory', '../1inf-giochi/memory.html'],
    ['Tris', '../1inf-giochi/tris.html'],
    ['Giochi dei byte', '../1inf-byte-giochi/']
  ];

  /* ---------- codice, seme, generatore ---------- */
  M.norm = function (c) {
    var s = String(c == null ? '' : c).toLowerCase();
    try { s = s.normalize('NFD').replace(/[̀-ͯ]/g, ''); } catch (e) { }
    return s.replace(/[^a-z0-9]+/g, '');
  };
  M.seme = function (s) { var h = 2166136261; for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; } return h; };
  M.rng = function (a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };

  function isPow2(n) { return n > 0 && (n & (n - 1)) === 0; }

  /* cfg (dal pannello del docente): {res:[[w,h]..], bit:[..], fps:[..]}; fps [0] = senza video */
  M.genera = function (codice, cfg) {
    cfg = cfg || {};
    var n = M.norm(codice), r = M.rng(M.seme('1inf-calcoli-2026-12-01|' + n));
    function pick(a) { return a[Math.floor(r() * a.length)]; }
    function lst(x, d) { return x && x.length ? x : d; }
    var res = pick(lst(cfg.res, M.RES)), B = pick(lst(cfg.bit, M.BIT)), F = pick(lst(cfg.fps, M.FPS));
    var i1 = Math.floor(r() * M.LINEE.length), i2 = (i1 + 1 + Math.floor(r() * (M.LINEE.length - 1))) % M.LINEE.length;
    var S = pick(M.FILE), R = pick(M.BITRATE);
    var idx = [0, 1, 2, 3, 4];
    for (var i = idx.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = idx[i]; idx[i] = idx[j]; idx[j] = t; }
    var giochi = idx.slice(0, 3).map(function (k) {
      var rg = pick(M.RESG);
      return { nome: M.GIOCHI[k][0], url: M.GIOCHI[k][1], W: rg[0], H: rg[1], F: pick(M.FPSG), attivo: true };
    });
    var t1 = 1 + Math.floor(r() * 15), t2 = 16 + Math.floor(r() * 84), t3 = 100 + Math.floor(r() * 156);
    var ranges = [[5, 63], [5, 63], [64, 127], [64, 127], [128, 254], [128, 254]], letti = [];
    ranges.forEach(function (rg) {
      var v, g = 0;
      do { v = rg[0] + Math.floor(r() * (rg[1] - rg[0] + 1)); g++; } while ((isPow2(v) || letti.indexOf(v) >= 0 || [t1, t2, t3].indexOf(v) >= 0) && g < 200);
      letti.push(v);
    });
    return {
      codice: String(codice == null ? '' : codice).trim(), norm: n,
      W: res[0], H: res[1], B: B, F: F,
      l1: { n: M.LINEE[i1][0], v: M.LINEE[i1][1] }, l2: { n: M.LINEE[i2][0], v: M.LINEE[i2][1] },
      S: S, R: R, giochi: giochi,
      bin: { targets: [t1, t2, t3], letti: letti }
    };
  };

  /* ---------- i conti veri ---------- */
  M.calc = function (P, base) {
    var px = P.W * P.H, bt = px * P.B, by = bt / 8, kb = by / base, mb = kb / base, mbs = mb * P.F, gbm = mbs * 60 / base;
    var mbit = P.S * 8;
    return {
      colori: Math.pow(2, P.B), px: px, bt: bt, by: by, kb: kb, mb: mb, mbs: mbs, gbm: gbm,
      mbit: mbit, t1: mbit / P.l1.v, t2: mbit / P.l2.v, r1: P.l1.v >= P.R, r2: P.l2.v >= P.R,
      gbh: P.R * 3600 / 8 / base
    };
  };
  M.flusso = function (g) { return g.W * g.H * 24 * g.F / 1e6; };   /* Mbps, senza compressione, 24 bit per pixel */

  function bin8(n) { return ('00000000' + n.toString(2)).slice(-8); }
  M.bin8 = bin8;
  function rev(s) { return s.split('').reverse().join(''); }

  /* parametri del pannello del docente nell'indirizzo: ?res=640x480,1280x720&bit=8,24&fps=24,30 (fps=0: senza video) */
  M.cfgDaUrl = function (qs) {
    var o = {}, q = String(qs || '').replace(/^\?/, '').split('&');
    q.forEach(function (kv) {
      var p = kv.split('='), k = p[0], v = decodeURIComponent(p[1] || '');
      if (!v) return;
      if (k === 'res') o.res = v.split(',').map(function (x) { var a = x.split('x'); return [parseInt(a[0], 10), parseInt(a[1], 10)]; }).filter(function (a) { return a[0] > 0 && a[1] > 0; });
      if (k === 'bit') o.bit = v.split(',').map(function (x) { return parseInt(x, 10); }).filter(function (a) { return a > 0 && a <= 32; });
      if (k === 'fps') o.fps = v.split(',').map(function (x) { return parseInt(x, 10); }).filter(function (a) { return a >= 0 && a <= 240; });
    });
    return o;
  };

  /* ---------- le domande (Parte 1, 2, 3) ---------- */
  M.domande = function (P) {
    var c = M.calc(P, 1000), a = M.calc(P, 1024), D = [];
    function q(id, gr, img, unita, tipo, E, esatto, hints, text) { D.push({ id: id, gr: gr, img: img, unita: unita, tipo: tipo, E: E, esatto: !!esatto, hints: hints || [], q: text }); }
    function alt(k, hs) { if (Math.abs(a[k] - c[k]) > 1e-9 * Math.abs(c[k])) hs.push([a[k], 'mille']); return hs; }
    var W = P.W, H = P.H, B = P.B, F = P.F;
    /* Parte 1: immagine */
    q('A0', 'A', 'colori', '', 'num', c.colori, true, [[B, 'n_colori'], [2 * B, 'molt_colori'], [B * B, 'molt_colori']],
      M.TL(function (l) { return { it: 'Con ' + B + ' bit per pixel, quanti colori diversi si possono fare?', ar: 'مع ' + B + ' بت لكل بكسل، كم لونًا مختلفًا يمكن الحصول عليه؟', zh: '每个像素 ' + B + ' 位,一共能表示多少种不同的颜色?' }[l]; }));
    q('A1w', 'A', 'pixel', 'pixel', 'num', W, true, [[H, 'scambio_wh']],
      T('Quanti pixel ci sono in orizzontale (la larghezza)?', 'كم بكسل في الاتجاه الأفقي (العرض)؟', '水平方向有多少像素(宽度)?'));
    q('A1', 'A', 'pixel', 'pixel', 'num', c.px, true, [[W + H, 'somma_px'], [2 * (W + H), 'somma_px'], [W * W, 'due_volte'], [H * H, 'due_volte']],
      T("Quanti pixel ha tutta l'immagine?", 'كم بكسل في الصورة كلها؟', '整张图片一共有多少像素?'));
    q('A2', 'A', 'bit', 'bit', 'num', c.bt, true, [[c.px, 'no_bitpx'], [c.by, 'gia8'], [c.px * 8, 'no_bitpx']],
      T("Quanti bit servono per tutta l'immagine?", 'كم بتًا نحتاج للصورة كلها؟', '整张图片一共需要多少位?'));
    q('A3', 'A', 'byte', 'byte', 'num', c.by, true, [[c.bt, 'div8'], [c.px / 8, 'no_bitpx'], [c.bt * 8, 'div8']],
      T('Quanti byte sono?', 'كم بايتًا هذا؟', '这是多少字节?'));
    q('A4', 'A', 'scala', 'KB', 'num', c.kb, false, alt('kb', [[c.by, 'kb_da_byte'], [c.by / 1e6, 'sono_mb'], [c.bt / 1000, 'parti_bit']]),
      T('Quanti KB sono?', 'كم KB هذا؟', '这是多少 KB?'));
    q('A5', 'A', 'scala', 'MB', 'num', c.mb, false, alt('mb', [[c.kb, 'mb_da_kb'], [c.by / 1e9, 'sono_gb'], [c.bt / 1e6, 'parti_bit']]),
      T('Quanti MB sono?', 'كم MB هذا؟', '这是多少 MB?'));
    if (F > 0) {
      q('A6', 'A', 'video', 'MB', 'num', c.mbs, false, alt('mbs', [[c.mb, 'no_fps'], [c.mb * F * 8, 'molt8'], [c.kb * F, 'unita']]),
        M.TL(function (l) { return { it: 'Il video ha ' + F + ' immagini al secondo (fps). Quanti MB passano in 1 secondo?', ar: 'الفيديو فيه ' + F + ' صورة في الثانية (fps). كم MB تمر في ثانية واحدة؟', zh: '视频每秒 ' + F + ' 张图片(fps)。1 秒有多少 MB?' }[l]; }));
      q('A7', 'A', 'video', 'GB', 'num', c.gbm, false, alt('gbm', [[c.mbs * 60, 'gb_da_mb'], [c.mbs / 1000, 'un_secondo'], [c.mb * 60 / 1000, 'no_fps']]),
        T('Quanti GB pesa 1 minuto di video?', 'كم GB يزن دقيقة واحدة من الفيديو؟', '1 分钟视频有多少 GB?'));
    }
    /* Parte 2: download e streaming */
    var S = P.S, R = P.R, L1 = P.l1.v, L2 = P.l2.v;
    q('B1', 'B', 'download', 'Mb', 'num', c.mbit, true, [[S, 'molt8'], [S / 8, 'molt8']],
      M.TL(function (l) { return { it: 'Il file pesa ' + S + ' MB. Quanti megabit (Mb) sono?', ar: 'يزن الملف ' + S + ' MB. كم ميغابت (Mb) هذا؟', zh: '文件大小 ' + S + ' MB。等于多少兆位(Mb)?' }[l]; }));
    function tq(id, key, L, nome) {
      q(id, 'B', 'download', 's', 'num', c[key], false, [[S / L, 'mb_mbps'], [S / 8 / L, 'mb_mbps'], [L / c.mbit, 'capovolto'], [c[key] / 60, 'minuti'], [S * 8 * L, 'capovolto']],
        M.TL(function (l) { return { it: 'Quanti secondi ci vogliono a scaricarlo con: ' + nome.it + ' (' + L + ' Mbps)?', ar: 'كم ثانية يستغرق تحميله مع: ' + nome.ar + ' (' + L + ' Mbps)؟', zh: '用「' + nome.zh + '」(' + L + ' Mbps)下载需要多少秒?' }[l]; }));
    }
    tq('B2', 't1', L1, P.l1.n); tq('B3', 't2', L2, P.l2.n);
    function sq(id, ok, L, nome) {
      q(id, 'B', 'streaming', '', 'sino', ok, false, [],
        M.TL(function (l) { return { it: 'Un video in streaming usa ' + R + ' Mbps. «' + nome.it + '» (' + L + ' Mbps) lo regge? SI o NO', ar: 'فيديو بث يستخدم ' + R + ' Mbps. هل يتحمله «' + nome.ar + '» (' + L + ' Mbps)؟ SI أو NO', zh: '一个流媒体视频用 ' + R + ' Mbps。「' + nome.zh + '」(' + L + ' Mbps)撑得住吗?SI(是)或 NO(否)' }[l]; }));
    }
    sq('B4', c.r1, L1, P.l1.n); sq('B5', c.r2, L2, P.l2.n);
    q('B6', 'B', 'download', 'GB', 'num', c.gbh, false, alt('gbh', [[R * 3600 / 8, 'gb_da_mb'], [R * 3600 / 1000, 'div8'], [R * 60 / 8 / 1000, 'un_minuto']]),
      M.TL(function (l) { return { it: 'Quanti GB scarica 1 ora di quel video (' + R + ' Mbps)?', ar: 'كم GB تحمّل ساعة واحدة من ذلك الفيديو (' + R + ' Mbps)؟', zh: '那个视频(' + R + ' Mbps)看 1 小时要下载多少 GB?' }[l]; }));
    /* Parte 3: giochi (scelti dall'allievo) */
    var att = P.giochi.filter(function (g) { return g.attivo; }), best = 0;
    att.forEach(function (g) { best = Math.max(best, M.flusso(g)); });
    P.giochi.forEach(function (g, k) {
      if (!g.attivo) return;
      var fl = M.flusso(g), px = g.W * g.H;
      q('C' + k + 'a', 'C', 'cavo', 'Mbps', 'num', fl, false, [[fl / 8, 'bit_non_byte'], [px * 24 / 1e6, 'no_fps'], [px * g.F / 1e6, 'no_24'], [fl * 1e6, 'mega'], [fl / 1000, 'gbps'], [fl * 1e6 / 1048576, 'mille_mbps']],
        M.TL(function (l) { return { it: g.nome + ': ' + g.W + '×' + g.H + ' a ' + g.F + ' fps, colore a 24 bit. Quanti Mbps passano verso il monitor (senza compressione)?', ar: g.nome + ': ' + g.W + '×' + g.H + ' عند ' + g.F + ' fps، لون 24 بت. كم Mbps تمر إلى الشاشة (بدون ضغط)؟', zh: g.nome + ':' + g.W + '×' + g.H + ',' + g.F + ' fps,24 位色。无压缩时每秒有多少 Mbps 传到显示器?' }[l]; }));
      q('C' + k + 'b', 'C', 'cavo', '', 'sino', L1 >= fl, false, [],
        M.TL(function (l) { return { it: 'Il flusso di «' + g.nome + '» entra nella tua linea («' + P.l1.n.it + '», ' + L1 + ' Mbps)? SI o NO', ar: 'هل يتسع تدفق «' + g.nome + '» في خطك («' + P.l1.n.ar + '»، ' + L1 + ' Mbps)؟ SI أو NO', zh: '「' + g.nome + '」的数据流能放进你的线路(「' + P.l1.n.zh + '」,' + L1 + ' Mbps)吗?SI(是)或 NO(否)' }[l]; }));
    });
    if (att.length >= 1) {
      var win = att.filter(function (g) { return Math.abs(M.flusso(g) - best) < 1e-9; }).map(function (g) { return g.nome; });
      q('Cmax', 'C', 'cavo', '', 'scelta', win, false, [], T('Quale dei tuoi giochi passa più dati?', 'أي من ألعابك تمرّ منه بيانات أكثر؟', '你的哪个游戏传输的数据最多?'));
    }
    return D;
  };

  M.TL = function (f) { return { it: f('it'), ar: f('ar'), zh: f('zh') }; };

  /* ---------- parte 0: binario (ora 1) ---------- */
  M.domandeBin = function (P) {
    var D = [];
    P.bin.targets.forEach(function (t, i) {
      D.push({ id: 'T' + (i + 1), gr: '0', tipo: 'caselle', E: t });
    });
    P.bin.letti.forEach(function (v, i) {
      var s = bin8(v), cnt = s.split('1').length - 1;
      D.push({ id: 'L' + (i + 1), gr: '0', tipo: 'num', esatto: true, E: v, bin: s, unita: '',
        hints: [[parseInt(rev(s), 2), 'inverso'], [cnt, 'conta1'], [Number(s), 'come_dec']] });
    });
    D.push({ id: 'F', gr: '0', tipo: 'fallo' });
    return D;
  };

  /* ---------- lettura e controllo ---------- */
  M.leggi = function (s) {
    s = String(s == null ? '' : s).trim();
    var m = s.match(/^([0-9][0-9.,\s]*)/);
    if (!m) return { n: NaN, dec: 0, mig: false };
    var t = m[1].replace(/\s+/g, '').replace(/[.,]+$/, ''), dec = 0, mig = false, n;
    if (t.indexOf(',') >= 0) {
      var p = t.split(',');
      if (p.length > 2) return { n: NaN, dec: 0, mig: false };
      n = parseFloat(p[0].replace(/\./g, '') + '.' + p[1]); dec = p[1].length;
    } else if (t.indexOf('.') >= 0) {
      if (/^[0-9]{1,3}(\.[0-9]{3})+$/.test(t)) { n = parseFloat(t.replace(/\./g, '')); mig = true; }
      else { var q = t.split('.'); if (q.length > 2) return { n: NaN, dec: 0, mig: false }; n = parseFloat(t); dec = q[1].length; }
    } else n = parseFloat(t);
    return { n: n, dec: dec, mig: mig };
  };
  function tolleranza(E, dec, esatto) {
    if (esatto) return 0;
    return Math.max(0.005 * Math.abs(E), Math.min(0.5 * Math.pow(10, -dec), 0.05 * Math.abs(E)));
  }
  M.tolleranza = tolleranza;

  /* ritorna {s:'ok'|'ko'|'vuoto', k:[chiavi dei messaggi]} - mai la soluzione */
  M.giudica = function (d, testo) {
    testo = String(testo == null ? '' : testo).trim();
    if (!testo) return { s: 'vuoto', k: [] };
    if (d.tipo === 'sino') {
      var t = testo.toLowerCase().replace(/[^a-zì]/g, '');
      if (t !== 'si' && t !== 'sì' && t !== 'no') return { s: 'ko', k: ['siNo'] };
      return ((t !== 'no') === d.E) ? { s: 'ok', k: [] } : { s: 'ko', k: ['confronto'] };
    }
    if (d.tipo === 'scelta') {
      var nn = M.norm(testo);
      if (!nn) return { s: 'ko', k: ['scelta'] };
      var okk = d.E.some(function (x) { return M.norm(x) === nn; });
      return okk ? { s: 'ok', k: [] } : { s: 'ko', k: ['scelta_ko'] };
    }
    var p = M.leggi(testo);
    if (isNaN(p.n)) return { s: 'ko', k: ['nan'] };
    var E = d.E, tol = tolleranza(E, p.dec, d.esatto);
    if (Math.abs(p.n - E) <= tol + 1e-9) return { s: 'ok', k: [] };
    if (d.tipo === 'num' && d.bin && p.n > 255) return { s: 'ko', k: ['come_dec'] };
    if ((d.id === 'A1w' || d.id === 'A1h') && p.n <= 30) return { s: 'ko', k: ['schema_px'] };
    var hs = d.hints || [];
    for (var i = 0; i < hs.length; i++) {
      var v = hs[i][0], tv = tolleranza(v, p.dec, Number.isInteger(v) && d.esatto);
      if (isFinite(v) && Math.abs(p.n - v) <= tv + 1e-9 && Math.abs(v - E) > 1e-9) return { s: 'ko', k: [hs[i][1]] };
    }
    if (p.mig && Math.abs(p.n / 1000 - E) <= tolleranza(E, 3, false)) return { s: 'ko', k: ['virgola'] };
    if (!d.esatto && E !== 0 && Math.abs(p.n / E - 1) < 0.2) return { s: 'ko', k: ['arrot'] };
    var r = p.n / E;
    if (Math.abs(r / 1000 - 1) < 0.02 || Math.abs(r * 1000 - 1) < 0.02 || Math.abs(r / 1e6 - 1) < 0.02 || Math.abs(r * 1e6 - 1) < 0.02) return { s: 'ko', k: ['unita'] };
    if (d.id === 'A1w') return { s: 'ko', k: ['generico_w'] };
    if (d.id === 'A1h') return { s: 'ko', k: ['generico_h'] };
    return { s: 'ko', k: ['generico'] };
  };

  /* caselle: bits e' una stringa di 8 cifre */
  M.giudicaCaselle = function (E, bits) {
    if (!/^[01]{8}$/.test(bits)) return { s: 'vuoto', k: [] };
    var v = parseInt(bits, 2);
    if (v === E) return { s: 'ok', k: [] };
    if (parseInt(rev(bits), 2) === E) return { s: 'ko', k: ['inverso'] };
    return { s: 'ko', k: [v > E ? 'troppo_grande' : 'troppo_piccola'] };
  };
  /* fallo tuo: n = numero scelto, testo = binario scritto */
  M.giudicaFallo = function (n, testo) {
    n = parseInt(n, 10); testo = String(testo == null ? '' : testo).trim();
    if (!(n >= 1 && n <= 255)) return { s: 'ko', k: ['fuori'] };
    if (!testo) return { s: 'vuoto', k: [] };
    if (/[^01]/.test(testo)) return { s: 'ko', k: ['solo01'] };
    var E = bin8(n);
    if (testo === E) return { s: 'ok', k: [] };
    if (rev(testo) === E || rev('00000000'.slice(testo.length) + testo) === E) return { s: 'ko', k: ['inverso'] };
    if (testo.length < 8 && ('00000000' + testo).slice(-8) === E) return { s: 'ko', k: ['otto_cifre'] };
    return { s: 'ko', k: ['generico'] };
  };

  /* risultati attesi (per il docente e per il pacchetto): mai mostrati all'allievo */
  M.attesi = function (P) {
    var o = {};
    M.domande(P).forEach(function (d) { o[d.id] = (d.tipo === 'sino') ? (d.E ? 'SI' : 'NO') : (d.tipo === 'scelta' ? d.E.join(' / ') : d.E); });
    M.domandeBin(P).forEach(function (d) { if (d.tipo !== 'fallo') o[d.id] = d.tipo === 'caselle' ? bin8(d.E) : d.E; });
    return o;
  };

  /* voto proposto 40-80 sulle domande di una lista (proposta, la decide il docente) */
  M.voto = function (doms, ris) {
    var tot = doms.length, ok = 0;
    doms.forEach(function (d) { if (ris[d.id] && ris[d.id].s === 'ok') ok++; });
    return { giuste: ok, totale: tot, voto: tot ? Math.round(40 + 40 * ok / tot) : 40 };
  };

  if (typeof module !== 'undefined' && module.exports) module.exports = M;
  root.M1 = M;
})(typeof window !== 'undefined' ? window : globalThis);
