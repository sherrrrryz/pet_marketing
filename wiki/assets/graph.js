/* Pet Grooming Growth Wiki - force-directed graphs on canvas. No dependencies. */
(function () {
  'use strict';
  function css(name) { return getComputedStyle(document.documentElement).getPropertyValue(name).trim(); }
  function rng(seed) { var s = seed >>> 0; return function () { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }

  function Graph(canvas, nodes, edges, opt) {
    var g = this;
    g.c = canvas; g.ctx = canvas.getContext('2d'); g.nodes = nodes; g.edges = edges; g.opt = opt;
    g.k = 1; g.tx = 0; g.ty = 0; g.hover = null; g.sel = null; g.alpha = 1; g.raf = 0;
    g.minW = opt.minW || 1; g.hidden = {}; g.cross = false; g.labels = opt.labels !== false; g.find = '';
    g.adj = nodes.map(function () { return []; });
    edges.forEach(function (e) { g.adj[e.s].push(e); g.adj[e.t].push(e); });
    g.resize();
    g.layout(opt.pre || 260);
    g.fit();
    g.bind();
    g.draw();
  }
  Graph.prototype.colors = function () {
    this.col = { ink: css('--ink'), muted: css('--muted'), line: css('--line2'), bg: css('--panel'), d: [] };
    for (var i = 0; i < 9; i++) this.col.d[i] = css('--d' + i) || css('--d-1');
    this.col.none = css('--d-1');
  };
  Graph.prototype.resize = function () {
    var r = this.c.getBoundingClientRect(), dpr = window.devicePixelRatio || 1;
    this.w = Math.max(200, r.width); this.h = Math.max(160, r.height);
    this.c.width = Math.round(this.w * dpr); this.c.height = Math.round(this.h * dpr);
    this.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    this.colors();
  };
  Graph.prototype.visibleEdge = function (e) {
    var a = this.nodes[e.s], b = this.nodes[e.t];
    return e.w >= this.minW && !this.hidden[a.d] && !this.hidden[b.d] && (!this.cross || a.d !== b.d);
  };
  Graph.prototype.layout = function (iters) {
    var g = this, n = g.nodes, rand = rng(42), nd = g.opt.domains || 1, R = g.opt.spread || 420;
    n.forEach(function (p, i) {
      if (p.x == null) {
        var ang = (p.d / nd) * Math.PI * 2 + (rand() - .5) * .9, rr = p.center ? 0 : R * (.35 + rand() * .65);
        p.x = Math.cos(ang) * rr; p.y = Math.sin(ang) * rr; p.cx = Math.cos(ang) * R * .55; p.cy = Math.sin(ang) * R * .55;
      }
      p.vx = 0; p.vy = 0;
    });
    g.alpha = 1;
    for (var i = 0; i < iters; i++) g.tick();
  };
  Graph.prototype.tick = function () {
    var g = this, n = g.nodes, N = n.length, a = g.alpha, rep = g.opt.repel || 2600, i, j, p, q, dx, dy, d2, f;
    for (i = 0; i < N; i++) {
      p = n[i];
      for (j = i + 1; j < N; j++) {
        q = n[j]; dx = p.x - q.x; dy = p.y - q.y; d2 = dx * dx + dy * dy;
        if (d2 < 1) { dx = (i % 2 ? 1 : -1) * .5; dy = .5; d2 = 1; }
        if (d2 > 250000) continue;
        f = rep * a / d2; dx *= f; dy *= f;
        p.vx += dx; p.vy += dy; q.vx -= dx; q.vy -= dy;
      }
    }
    var L = g.opt.link || 90;
    g.edges.forEach(function (e) {
      if (e.w < g.minW) return;
      var s = n[e.s], t = n[e.t], dx = t.x - s.x, dy = t.y - s.y, d = Math.sqrt(dx * dx + dy * dy) || 1;
      var k = a * Math.min(.5, .04 + .03 * Math.log(1 + e.w)) / Math.sqrt(Math.min(g.adj[e.s].length, g.adj[e.t].length) || 1);
      var f = (d - L) / d * k; dx *= f; dy *= f;
      s.vx += dx; s.vy += dy; t.vx -= dx; t.vy -= dy;
    });
    var grav = g.opt.gravity == null ? .035 : g.opt.gravity, cl = g.opt.cluster || 0;
    for (i = 0; i < N; i++) {
      p = n[i];
      if (p.fixed) { p.vx = p.vy = 0; continue; }
      p.vx += (-p.x * grav + ((p.cx || 0) - p.x) * cl) * a; p.vy += (-p.y * grav + ((p.cy || 0) - p.y) * cl) * a;
      p.vx *= .6; p.vy *= .6; p.x += p.vx; p.y += p.vy;
    }
    g.alpha *= .985;
  };
  Graph.prototype.fit = function () {
    var g = this, x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    g.nodes.forEach(function (p) { if (g.hidden[p.d]) return; x0 = Math.min(x0, p.x - p.r); x1 = Math.max(x1, p.x + p.r); y0 = Math.min(y0, p.y - p.r); y1 = Math.max(y1, p.y + p.r); });
    if (x0 > x1) return;
    var pad = g.opt.pad || 40;
    g.k = Math.min((g.w - pad * 2) / (x1 - x0 || 1), (g.h - pad * 2) / (y1 - y0 || 1), g.opt.maxK || 2.2);
    g.tx = g.w / 2 - (x0 + x1) / 2 * g.k; g.ty = g.h / 2 - (y0 + y1) / 2 * g.k;
  };
  Graph.prototype.run = function () {
    var g = this;
    if (g.raf) return;
    (function loop() {
      g.raf = 0;
      if (g.alpha > .02) { g.tick(); g.draw(); g.raf = requestAnimationFrame(loop); } else g.draw();
    })();
  };
  Graph.prototype.neigh = function (p) {
    var g = this, set = {}; set[p.i] = 1;
    g.adj[p.i].forEach(function (e) { if (g.visibleEdge(e)) { set[e.s] = 1; set[e.t] = 1; } });
    return set;
  };
  Graph.prototype.draw = function () {
    var g = this, c = g.ctx, col = g.col, focus = g.hover || g.sel, set = focus ? g.neigh(focus) : null;
    c.clearRect(0, 0, g.w, g.h);
    c.save(); c.translate(g.tx, g.ty); c.scale(g.k, g.k);
    c.lineCap = 'round';
    g.edges.forEach(function (e) {
      if (!g.visibleEdge(e)) return;
      var s = g.nodes[e.s], t = g.nodes[e.t], on = focus && (e.s === focus.i || e.t === focus.i);
      c.globalAlpha = focus ? (on ? .9 : .05) : Math.min(.7, .3 + e.w * .03);
      c.strokeStyle = on ? (col.d[focus.d] || col.none) : col.line;
      c.lineWidth = Math.min(5, .6 + Math.log(1 + e.w) * .7) / Math.sqrt(g.k);
      c.beginPath(); c.moveTo(s.x, s.y); c.lineTo(t.x, t.y); c.stroke();
    });
    var find = g.find, boost = g.k < 1 ? 1 / Math.sqrt(g.k) : 1;
    function R(p) { return p.r * boost; }
    g.nodes.forEach(function (p) {
      if (g.hidden[p.d]) return;
      var dim = (set && !set[p.i]) || (find && p.t.toLowerCase().indexOf(find) < 0);
      c.globalAlpha = dim ? .13 : 1;
      c.fillStyle = col.d[p.d] || col.none;
      c.beginPath(); c.arc(p.x, p.y, R(p), 0, 6.2832); c.fill();
      if (p === g.sel || p === g.hover || p.center) { c.lineWidth = 2.5 / g.k; c.strokeStyle = col.ink; c.stroke(); }
    });
    // labels: biggest first, skip any that would overlap one already placed
    c.textAlign = 'center'; c.textBaseline = 'top';
    var fs = (g.opt.font || 11) / g.k;
    c.font = '600 ' + fs + 'px -apple-system, "Segoe UI", Roboto, sans-serif';
    var placed = [];
    g.nodes.slice().sort(function (a, b) {
      return ((b === focus) - (a === focus)) || ((b.center ? 1 : 0) - (a.center ? 1 : 0)) || (b.r - a.r);
    }).forEach(function (p) {
      if (g.hidden[p.d]) return;
      var inSet = set && set[p.i], match = find && p.t.toLowerCase().indexOf(find) >= 0;
      if (!(inSet || match || (!focus && !find && g.labels))) return;
      var t = p.t.length > 30 && p !== focus ? p.t.slice(0, 28) + '…' : p.t;
      var lines = g.opt.wrap && t.length > 18 ? wrap(t, 18) : [t];
      var w = 0; lines.forEach(function (ln) { w = Math.max(w, c.measureText(ln).width); });
      var y0 = p.y + R(p) + 2 / g.k, box = [p.x - w / 2, y0, p.x + w / 2, y0 + lines.length * fs * 1.12];
      var clash = placed.some(function (o) { return box[0] < o[2] && box[2] > o[0] && box[1] < o[3] && box[3] > o[1]; });
      if (clash && p !== focus && !match && !p.center) return;
      placed.push(box);
      c.globalAlpha = 1;
      lines.forEach(function (ln, li) {
        var y = y0 + li * fs * 1.12;
        c.lineWidth = 3 / g.k; c.strokeStyle = col.bg; c.strokeText(ln, p.x, y);
        c.fillStyle = col.ink; c.fillText(ln, p.x, y);
      });
    });
    c.restore(); c.globalAlpha = 1;
  };
  function wrap(t, n) {
    var out = [], cur = '';
    t.split(' ').forEach(function (w) { if ((cur + ' ' + w).trim().length > n && cur) { out.push(cur); cur = w; } else cur = (cur + ' ' + w).trim(); });
    if (cur) out.push(cur);
    return out.slice(0, 3);
  }
  Graph.prototype.at = function (mx, my) {
    var g = this, x = (mx - g.tx) / g.k, y = (my - g.ty) / g.k, best = null, bd = 1e9;
    g.nodes.forEach(function (p) {
      if (g.hidden[p.d]) return;
      var dx = p.x - x, dy = p.y - y, d = Math.sqrt(dx * dx + dy * dy) - p.r * (g.k < 1 ? 1 / Math.sqrt(g.k) : 1);
      if (d < 6 / g.k && d < bd) { bd = d; best = p; }
    });
    return best;
  };
  Graph.prototype.bind = function () {
    var g = this, c = g.c, drag = null, moved = false, pan = null, lastTap = 0;
    function pos(e) { var r = c.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; }
    c.addEventListener('pointerdown', function (e) {
      var m = pos(e), p = g.at(m[0], m[1]); moved = false;
      if (p && g.opt.drag !== false) { drag = p; p.fixed = true; } else pan = [m[0] - g.tx, m[1] - g.ty];
      try { c.setPointerCapture(e.pointerId); } catch (x) {}
    });
    c.addEventListener('pointermove', function (e) {
      var m = pos(e);
      if (drag) { moved = true; drag.x = (m[0] - g.tx) / g.k; drag.y = (m[1] - g.ty) / g.k; g.alpha = Math.max(g.alpha, .25); g.run(); return; }
      if (pan) { if (Math.abs(m[0] - g.tx - pan[0]) + Math.abs(m[1] - g.ty - pan[1]) > 3) moved = true; g.tx = m[0] - pan[0]; g.ty = m[1] - pan[1]; g.draw(); return; }
      var p = g.at(m[0], m[1]);
      if (p !== g.hover) { g.hover = p; c.style.cursor = p ? 'pointer' : (g.opt.pan === false ? 'default' : 'grab'); c.title = p ? p.t : ''; g.draw(); }
    });
    function up(e) {
      var m = pos(e), p = drag || g.at(m[0], m[1]);
      if (drag) { drag.fixed = false; drag = null; }
      pan = null;
      if (!moved) {
        var now = Date.now(), dbl = now - lastTap < 350; lastTap = now;
        if (g.opt.onClick) g.opt.onClick(p, dbl);
      }
    }
    c.addEventListener('pointerup', up);
    c.addEventListener('pointerleave', function () { if (g.hover && !drag) { g.hover = null; g.draw(); } });
    if (g.opt.zoom !== false) c.addEventListener('wheel', function (e) {
      e.preventDefault();
      var m = pos(e), f = Math.exp(-e.deltaY * .0015), k = Math.max(.15, Math.min(6, g.k * f));
      g.tx = m[0] - (m[0] - g.tx) * (k / g.k); g.ty = m[1] - (m[1] - g.ty) * (k / g.k); g.k = k; g.draw();
    }, { passive: false });
    var rt = 0;
    window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { g.resize(); g.fit(); g.draw(); }, 120); });
    document.addEventListener('wiki-theme', function () { g.colors(); g.draw(); });
    if (window.matchMedia) { try { matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function () { g.colors(); g.draw(); }); } catch (x) {} }
  };

  /* ---------- local neighbourhood graph on entry pages ---------- */
  (function local() {
    var cv = document.getElementById('local-graph'), src = document.getElementById('local-graph-data');
    if (!cv || !src || cv.__done) return;
    cv.__done = true;
    var data = JSON.parse(src.textContent);
    var nodes = data.n.map(function (a, i) { return { i: i, t: a[0], u: a[1], d: a[2], center: !!a[3], r: a[3] ? 9 : 6 }; });
    nodes[0].x = 0; nodes[0].y = 0; nodes[0].fixed = false;
    var edges = data.e.map(function (e) { return { s: e[0], t: e[1], w: 1 }; });
    new Graph(cv, nodes, edges, {
      domains: 7, spread: 90, repel: 900, link: 55, gravity: .11, pre: 220, pad: 34, maxK: 1.25, font: 10.5, labelMin: 99, labels: true,
      allLabels: nodes.length <= 9, zoom: false, drag: false, pan: false, wrap: true,
      onClick: function (p) { if (p && p.u) location.href = p.u; }
    });
  })();

  /* ---------- global type-level graph ---------- */
  (function global() {
    var cv = document.getElementById('global-graph'), D = window.__wikiGraph;
    if (!cv || !D) return;
    var root = document.body.getAttribute('data-root') || '';
    var nodes = D.nodes.map(function (a, i) { return { i: i, t: a[0], u: a[1], d: a[2], n: a[3], deg: a[4], r: 3.5 + Math.sqrt(a[3]) * 1.7 }; });
    var edges = D.edges.map(function (e) { return { s: e[0], t: e[1], w: e[2] }; });
    var info = document.getElementById('g-info');
    var slider = document.getElementById('g-min'), out = document.getElementById('g-min-out');
    var maxW = edges.reduce(function (m, e) { return Math.max(m, e.w); }, 1);
    slider.max = Math.max(2, Math.min(20, maxW));
    // pick a default threshold that leaves a readable number of edges
    var def = 1;
    while (def < slider.max && edges.filter(function (e) { return e.w >= def; }).length > nodes.length * 3.2) def++;
    slider.value = def; out.textContent = def;
    function show(p) {
      if (!p) { info.hidden = true; return; }
      info.hidden = false; info.textContent = '';
      var x = document.createElement('button'); x.className = 'close'; x.textContent = '✕'; x.onclick = function () { G.sel = null; info.hidden = true; G.draw(); };
      info.appendChild(x);
      var h = document.createElement('h3'); h.textContent = p.t; info.appendChild(h);
      var m = document.createElement('div'); m.className = 'muted'; m.textContent = D.domains[p.d] + ' · ' + p.n + ' pages'; info.appendChild(m);
      var a = document.createElement('a'); a.href = root + p.u; a.textContent = 'Open this type →'; a.style.fontWeight = '650'; info.appendChild(a);
      var links = G.adj[p.i].map(function (e) { return { o: G.nodes[e.s === p.i ? e.t : e.s], w: e.w }; }).sort(function (a, b) { return b.w - a.w; });
      var cap = document.createElement('div'); cap.className = 'muted'; cap.style.marginTop = '8px'; cap.textContent = 'Linked types (' + links.length + ')'; info.appendChild(cap);
      var ul = document.createElement('ul');
      links.slice(0, 40).forEach(function (l) {
        var li = document.createElement('li'), dot = document.createElement('span'); dot.className = 'dot d' + l.o.d; dot.style.flex = 'none';
        var la = document.createElement('a'); la.href = root + l.o.u; la.textContent = l.o.t;
        var w = document.createElement('span'); w.className = 'w'; w.textContent = l.w;
        li.appendChild(dot); li.appendChild(la); li.appendChild(w); ul.appendChild(li);
      });
      info.appendChild(ul);
    }
    var G = new Graph(cv, nodes, edges, {
      domains: D.domains.length, spread: 420, repel: 3200, link: 75, gravity: .03, cluster: .05, pre: 320, minW: def, labelMin: 8, font: 11,
      onClick: function (p, dbl) { if (p && dbl) { location.href = root + p.u; return; } G.sel = p; show(p); G.draw(); }
    });
    slider.addEventListener('input', function () { G.minW = +slider.value; out.textContent = slider.value; G.alpha = .5; G.run(); });
    document.getElementById('g-labels').addEventListener('change', function (e) { G.labels = e.target.checked; G.draw(); });
    document.getElementById('g-cross').addEventListener('change', function (e) { G.cross = e.target.checked; G.draw(); });
    document.getElementById('g-find').addEventListener('input', function (e) { G.find = e.target.value.trim().toLowerCase(); G.draw(); });
    Array.prototype.forEach.call(document.querySelectorAll('.lg-item input'), function (cb) {
      cb.addEventListener('change', function () { G.hidden[+cb.getAttribute('data-dom')] = !cb.checked; G.fit(); G.draw(); });
    });
    window.__wikiGraphInstance = G;
  })();
})();
