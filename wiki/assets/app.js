/* Pet Grooming Growth Wiki - navigation, theme, search. No external requests. */
(function () {
  'use strict';
  var body = document.body, ROOT = body.getAttribute('data-root') || '', URL_ = body.getAttribute('data-url') || '';
  function $(s, el) { return (el || document).querySelector(s); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }

  /* ---------- theme ---------- */
  var themeBtn = $('#theme-btn');
  function curTheme() {
    var t = document.documentElement.getAttribute('data-theme');
    if (t) return t;
    return window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  if (themeBtn) themeBtn.addEventListener('click', function () {
    var t = curTheme() === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', t);
    try { localStorage.setItem('wiki-theme', t); } catch (e) {}
    document.dispatchEvent(new Event('wiki-theme'));
  });

  /* ---------- sidebar tree ---------- */
  var menuBtn = $('#menu-btn');
  if (menuBtn) menuBtn.addEventListener('click', function () { body.classList.toggle('nav-open'); });
  document.addEventListener('click', function (e) {
    if (body.classList.contains('nav-open') && !e.target.closest('#sidebar') && e.target !== menuBtn) body.classList.remove('nav-open');
  });
  (function navTree() {
    var nav = window.__wikiNav, host = $('#nav-tree');
    if (!nav || !host) return;
    body.classList.add('js-nav');
    var curDir = URL_.replace(/[^/]*$/, '');
    function build(nodes, depth, di) {
      var ul = el('ul', depth ? '' : 'nt');
      nodes.forEach(function (n, i) {
        var d = depth ? di : i, li = el('li'), row = el('div', 'row'), a = el('a');
        var dir = n.u.replace(/[^/]*$/, '');
        var onPath = curDir.indexOf(dir) === 0;
        a.href = ROOT + n.u;
        if (!depth) { var dot = el('span', 'dot d' + d); a.appendChild(dot); }
        a.appendChild(el('span', 't', n.t));
        a.appendChild(el('span', 'n', String(n.c)));
        a.title = n.t;
        if (onPath && (dir === curDir || (!n.ch && onPath))) a.className = 'cur';
        if (n.ch) {
          var b = el('button', '', '▾'); b.setAttribute('aria-label', 'Toggle ' + n.t);
          b.addEventListener('click', function () { li.classList.toggle('closed'); });
          row.appendChild(b);
          if (!onPath) li.classList.add('closed');
        } else if (depth) { row.style.paddingLeft = '0'; }
        row.appendChild(a); li.appendChild(row);
        if (n.ch) li.appendChild(build(n.ch, depth + 1, d));
        ul.appendChild(li);
      });
      return ul;
    }
    host.appendChild(build(nav.domains, 0, 0));
    var cur = $('.nt a.cur', host);
    if (cur && cur.scrollIntoView) { try { cur.scrollIntoView({ block: 'center' }); } catch (e) {} window.scrollTo(0, 0); }
  })();

  /* ---------- heading anchors, copy buttons, toc spy ---------- */
  Array.prototype.forEach.call(document.querySelectorAll('.prose h2[id], .prose h3[id]'), function (h) {
    var a = el('a', 'anchor', '#'); a.href = '#' + h.id; a.setAttribute('aria-label', 'Link to this section'); h.appendChild(a);
  });
  function copyText(t, done, failed) {
    function old() {
      var ta = el('textarea'), ok = false; ta.value = t; ta.style.position = 'fixed'; ta.style.top = '0'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      try { ok = document.execCommand('copy'); } catch (e) {}
      ta.remove(); (ok ? done : failed)();
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(done, old); else old();
  }
  function copyButton(get, cls, okText) {
    var b = el('button', cls, 'Copy'); b.type = 'button';
    function say(t, ms) { b.textContent = t; setTimeout(function () { b.textContent = 'Copy'; }, ms); }
    b.addEventListener('click', function () {
      copyText(get(), function () { say(okText, okText === 'Copied' ? 1200 : 3500); }, function () { say('Select the text to copy', 3500); });
    });
    return b;
  }
  Array.prototype.forEach.call(document.querySelectorAll('.prose pre'), function (pre) {
    pre.appendChild(copyButton(function () { return pre.querySelector('code').textContent; }, 'copy-btn', 'Copied'));
  });
  Array.prototype.forEach.call(document.querySelectorAll('.say'), function (d) {
    var t = d.querySelector('.say-text');
    var card = d.closest('.script-card'), todo = [];
    if (t.querySelector('.fill')) todo.push('fill in the {braces}');
    if (card && card.querySelector(':scope > p, :scope > ul, :scope > ol')) todo.push('read the notes here');
    d.appendChild(copyButton(function () { return t.textContent; }, 'say-copy', todo.length ? 'Copied. Now ' + todo.join(' and ') : 'Copied'));
  });
  (function spy() {
    var links = document.querySelectorAll('.toc a');
    if (!links.length || !('IntersectionObserver' in window)) return;
    var map = {};
    Array.prototype.forEach.call(links, function (a) { map[decodeURIComponent(a.getAttribute('href').slice(1))] = a; });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting && map[e.target.id]) {
          Array.prototype.forEach.call(links, function (a) { a.classList.remove('on'); });
          map[e.target.id].classList.add('on');
        }
      });
    }, { rootMargin: '-60px 0px -70% 0px' });
    Object.keys(map).forEach(function (id) { var h = document.getElementById(id); if (h) io.observe(h); });
  })();

  /* ---------- search ---------- */
  var STOP = {}; 'a an and are as at be by for from has have how in is it its of on or that the this to was what when where which who why will with you your not can do does if than then they their there these those we our us i my me so no yes but about into over per up out'.split(' ').forEach(function (w) { STOP[w] = 1; });
  function stem(t) {
    if (t.length > 3) {
      if (/ies$/.test(t)) return t.slice(0, -3) + 'y';
      if (/sses$/.test(t)) return t.slice(0, -2);
      if (/s$/.test(t) && !/(ss|us|is)$/.test(t)) return t.slice(0, -1);
    }
    return t;
  }
  var DB = null, dbWaiters = null, shards = {}, shardWaiters = {};
  function loadScript(src, onerr) { var s = document.createElement('script'); s.src = src; s.onerror = onerr || null; document.head.appendChild(s); }
  window.__wikiDocs = function (d) { DB = d; DB.has = {}; d.shards.forEach(function (k) { DB.has[k] = 1; }); var w = dbWaiters || []; dbWaiters = null; w.forEach(function (f) { f(); }); };
  window.__wikiShard = function (k, o) { shards[k] = o; var w = shardWaiters[k] || []; delete shardWaiters[k]; w.forEach(function (f) { f(); }); };
  function needDB(cb) {
    if (DB) return cb();
    if (dbWaiters) return dbWaiters.push(cb);
    dbWaiters = [cb]; loadScript(ROOT + 'assets/search/docs.js');
  }
  function needShard(k, cb) {
    if (shards[k] || !DB.has[k]) return cb();
    if (shardWaiters[k]) return shardWaiters[k].push(cb);
    shardWaiters[k] = [cb];
    loadScript(ROOT + 'assets/search/' + k + '.js', function () { window.__wikiShard(k, {}); });
  }
  function terms(q) {
    var raw = (q.toLowerCase().match(/[a-z0-9]+/g) || []).filter(function (t) { return t.length >= 2 && !STOP[t]; });
    return raw.map(stem);
  }
  function search(q, cb) {
    var ts = terms(q), partial = !/\s$/.test(q);
    if (!ts.length) return cb([], ts);
    needDB(function () {
      var keys = {}; ts.forEach(function (t) { keys[t.slice(0, 2)] = 1; });
      var ks = Object.keys(keys), left = ks.length;
      ks.forEach(function (k) { needShard(k, function () { if (--left === 0) run(); }); });
      function run() {
        var N = DB.docs.length, per = [];
        ts.forEach(function (t, i) {
          var sh = shards[t.slice(0, 2)] || {}, m = {}, df = 0;
          function add(arr, f) { for (var j = 0; j < arr.length; j += 2) { var id = arr[j], w = arr[j + 1] * f; if (!(id in m)) df++; if (!(m[id] >= w)) m[id] = w; } }
          if (sh[t]) add(sh[t], 1);
          if (partial && i === ts.length - 1) {
            var n = 0;
            for (var key in sh) { if (key !== t && key.length > t.length && key.lastIndexOf(t, 0) === 0) { add(sh[key], 0.6); if (++n > 60) break; } }
          }
          per.push({ m: m, idf: Math.log(1 + N / (df + 1)) });
        });
        function collect(all) {
          var sc = {};
          per.forEach(function (p) { for (var id in p.m) sc[id] = (sc[id] || 0) + p.idf * (1 + Math.log(1 + p.m[id])); });
          var out = [];
          for (var id in sc) {
            var hits = 0; per.forEach(function (p) { if (id in p.m) hits++; });
            if (all && hits < per.length) continue;
            out.push([+id, sc[id] * (hits / per.length)]);
          }
          return out;
        }
        var res = collect(true);
        if (!res.length && per.length > 1) res = collect(false);
        var ql = q.trim().toLowerCase();
        res.forEach(function (r) {
          var title = DB.docs[r[0]][0].toLowerCase();
          var tw = {}, hit = 0; (title.match(/[a-z0-9]+/g) || []).forEach(function (w) { tw[stem(w)] = 1; });
          ts.forEach(function (t) { if (tw[t]) hit++; });
          r[1] *= 1 + 1.1 * hit / ts.length;
          if (title.indexOf(ql) >= 0) r[1] *= 1.4;
          if (DB.docs[r[0]][3] === 'Knowledge type' || DB.docs[r[0]][3] === 'Guide') r[1] *= 1.15;
        });
        res.sort(function (a, b) { return b[1] - a[1]; });
        cb(res, ts);
      }
    });
  }
  function hl(text, ts) {
    var frag = document.createDocumentFragment();
    if (!ts.length) { frag.appendChild(document.createTextNode(text)); return frag; }
    var re = new RegExp('\\b(' + ts.map(function (t) { return t.replace(/[^a-z0-9]/g, ''); }).filter(Boolean).join('|') + ')[a-z0-9]*', 'gi');
    var last = 0, m;
    while ((m = re.exec(text))) {
      if (m.index > last) frag.appendChild(document.createTextNode(text.slice(last, m.index)));
      frag.appendChild(el('mark', '', m[0])); last = m.index + m[0].length;
      if (m[0].length === 0) re.lastIndex++;
    }
    if (last < text.length) frag.appendChild(document.createTextNode(text.slice(last)));
    return frag;
  }
  function resultNode(r, ts, big) {
    var d = DB.docs[r[0]], a = el('a', big ? 't' : 'q-item');
    a.href = ROOT + d[1];
    var meta = [(DB.anecdote || []).indexOf(d[2]) >= 0 ? 'First-hand anecdote' : '', DB.domains[d[2]], d[3]].filter(Boolean).join(' · ');
    if (big) {
      var li = el('li'); a.appendChild(el('span', 'dot d' + d[2])); var ht = el('span'); ht.appendChild(hl(d[0], ts)); a.appendChild(ht); li.appendChild(a);
      li.appendChild(el('div', 'm', meta)); var s = el('div', 's'); s.appendChild(hl(d[4], ts)); li.appendChild(s); return li;
    }
    var t = el('span', 'q-t'); t.appendChild(el('span', 'dot d' + d[2])); var tt = el('span'); tt.appendChild(hl(d[0], ts)); t.appendChild(tt);
    a.appendChild(t); a.appendChild(el('span', 'q-m', meta)); a.appendChild(el('span', 'q-s', d[4]));
    return a;
  }
  var q = $('#q'), box = $('#q-results'), sel = -1, timer = null, seq = 0;
  function closeBox() { if (box) { box.hidden = true; sel = -1; } }
  function runBox() {
    var v = q.value, my = ++seq;
    if (v.trim().length < 2) return closeBox();
    search(v, function (res, ts) {
      if (my !== seq) return;
      box.textContent = '';
      if (!res.length) box.appendChild(el('div', 'q-empty', 'No entries match “' + v.trim() + '”.'));
      res.slice(0, 8).forEach(function (r) { box.appendChild(resultNode(r, ts, false)); });
      if (res.length > 8) { var all = el('a', 'q-all', 'See all ' + res.length + ' results →'); all.href = ROOT + 'search.html?q=' + encodeURIComponent(v.trim()); box.appendChild(all); }
      box.hidden = false; sel = -1;
    });
  }
  if (q && box) {
    q.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(runBox, 90); });
    q.addEventListener('focus', function () { needDB(function () {}); if (q.value.trim().length >= 2) runBox(); });
    q.addEventListener('keydown', function (e) {
      var items = box.querySelectorAll('a');
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        if (!items.length) return; e.preventDefault();
        sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length;
        Array.prototype.forEach.call(items, function (a, i) { a.classList.toggle('sel', i === sel); });
        items[sel].scrollIntoView({ block: 'nearest' });
      } else if (e.key === 'Enter') {
        if (sel >= 0 && items[sel]) location.href = items[sel].href;
        else if (q.value.trim()) location.href = ROOT + 'search.html?q=' + encodeURIComponent(q.value.trim());
      } else if (e.key === 'Escape') { closeBox(); q.blur(); }
    });
    document.addEventListener('click', function (e) { if (!e.target.closest('.search')) closeBox(); });
    document.addEventListener('keydown', function (e) {
      if (e.key === '/' && !/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName)) { e.preventDefault(); q.focus(); q.select(); }
    });
  }
  /* full results page */
  var qf = $('#q-full');
  if (qf) {
    var list = $('#q-full-results'), status = $('#q-status'), filters = $('#q-filters'), dom = -1, last = [], lastTs = [];
    var render = function () {
      list.textContent = '';
      var rows = last.filter(function (r) { return dom < 0 || DB.docs[r[0]][2] === dom; });
      status.textContent = qf.value.trim() ? rows.length + ' result' + (rows.length === 1 ? '' : 's') + (rows.length > 150 ? ' (showing the first 150)' : '') : '';
      rows.slice(0, 150).forEach(function (r) { list.appendChild(resultNode(r, lastTs, true)); });
    };
    var go = function () {
      var v = qf.value;
      if (v.trim().length < 2) { last = []; if (DB) render(); else { list.textContent = ''; status.textContent = ''; } return; }
      search(v, function (res, ts) {
        last = res; lastTs = ts;
        if (!filters.childNodes.length) {
          var mk = function (label, i) {
            var b = el('button', i === dom ? 'on' : ''); if (i >= 0) b.appendChild(el('span', 'dot d' + i)); b.appendChild(document.createTextNode(label));
            b.addEventListener('click', function () { dom = i; Array.prototype.forEach.call(filters.children, function (c) { c.classList.remove('on'); }); b.classList.add('on'); render(); });
            filters.appendChild(b);
          };
          mk('All domains', -1); DB.domains.forEach(mk);
        }
        render();
      });
    };
    var t2 = null;
    qf.addEventListener('input', function () { clearTimeout(t2); t2 = setTimeout(go, 100); });
    var m = /[?&]q=([^&]*)/.exec(location.search);
    if (m) { qf.value = decodeURIComponent(m[1].replace(/\+/g, ' ')); go(); }
    qf.focus();
  }

  /* ---------- local graph (lazy) ---------- */
  var lg = $('#local-graph');
  if (lg) {
    var start = function () { loadScript(ROOT + 'assets/graph.js'); };
    if ('IntersectionObserver' in window) {
      var io2 = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { io2.disconnect(); start(); } });
      io2.observe(lg);
    } else start();
  }
})();
