// 版式代码。文案在 content_zh.js，数字在 model.js，来源在 sources.js。
// 运行：node build.js [输出路径]   英文版：LANG_FILE=content_en.js node build.js out.pptx
const path = require('path'), fs = require('fs');
const P = require('pptxgenjs'), JSZip = require(require.resolve('jszip', { paths: [require.resolve('pptxgenjs')] }));
const React = require('react'), { renderToStaticMarkup } = require('react-dom/server'), sharp = require('sharp'), Fa = require('react-icons/fa');
const { applyTheme } = require('./apply_theme'), { fixCharts, uniqueIds } = require('./fix_charts');
const T = require('./' + (process.env.LANG_FILE || 'content_zh.js')), SRC = require('./sources');
const OUT = process.argv[2] || path.join(__dirname, '..', T.meta.file);
const EA = process.env.EA_FONT || 'PingFang SC', LANG = process.env.DECK_LANG || 'zh-CN';

const THEME = { name: 'Full Book', headFontFace: 'Arial', bodyFontFace: 'Arial', colors: {
  dk1: '17231F', lt1: 'FFFFFF', dk2: '12403A', lt2: 'EAF2EF', accent1: '1E7263', accent2: 'D9512C', accent3: 'E3A52B', accent4: '7FB5A6', accent5: '56655F', accent6: 'C9DCD6', hlink: '1E7263', folHlink: '56655F' } };
const HEX = THEME.colors;
const pres = new P(); pres.layout = 'LAYOUT_WIDE'; pres.title = T.meta.title; pres.author = 'Independent concept'; pres.company = 'Independent concept';
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const C = pres.SchemeColor;
const INK = C.text1, WHITE = C.background1, DEEP = C.text2, TINT = C.background2, GREEN = C.accent1, RED = C.accent2, AMB = C.accent3, SOFT = C.accent4, MUTE = C.accent5, LINE = C.accent6;
const X0 = 0.6, W0 = 12.13, Y0 = 1.62, YB = 6.62;

const foot = [
  { placeholder: { options: { name: 'source', type: 'body', x: X0, y: 6.7, w: 12.13, h: 0.42, fontSize: 10, color: MUTE, margin: 0, valign: 'top' }, text: '' } },
];
pres.defineSlideMaster({ title: 'COVER', background: { color: DEEP }, objects: [
  { placeholder: { options: { name: 'title', type: 'title', x: 0.9, y: 2.05, w: 11, h: 1.1, fontSize: 48, bold: true, align: 'left', color: WHITE, margin: 0, valign: 'middle' }, text: '' } },
  { placeholder: { options: { name: 'subtitle', type: 'body', x: 0.9, y: 3.25, w: 11, h: 0.7, fontSize: 22, color: LINE, margin: 0, valign: 'top' }, text: '' } },
  { placeholder: { options: { name: 'disclaimer', type: 'body', x: 0.9, y: 5.7, w: 9.4, h: 1.0, fontSize: 13, color: LINE, margin: 0, valign: 'top' }, text: '' } } ] });
pres.defineSlideMaster({ title: 'CONTENT', background: { color: WHITE }, objects: [
  { placeholder: { options: { name: 'title', type: 'title', x: X0, y: 0.62, w: W0, h: 0.8, fontSize: 28, bold: true, align: 'left', color: DEEP, margin: 0, valign: 'middle' }, text: '' } },
  { text: { text: T.meta.footer, options: { x: X0, y: 7.12, w: 6, h: 0.22, fontSize: 10, color: MUTE, margin: 0, isTextBox: true, lang: LANG } } }, ...foot ],
  slideNumber: { x: 12.13, y: 7.1, w: 0.6, h: 0.25, fontSize: 10, color: MUTE, align: 'right', margin: 0 } });

// ---------- helpers ----------
const warn = []; let cur = 0;
const cw = (s, pt) => [...String(s)].reduce((a, ch) => a + (ch.charCodeAt(0) > 0x2e7f || '“”‘’…—·×'.includes(ch) ? 1 : /[A-Z0-9$%]/.test(ch) ? 0.62 : 0.52), 0) * pt / 72;
function lines(text, pt, w) { return String(text).split('\n').reduce((n, l) => n + Math.max(1, Math.ceil(cw(l, pt) * 1.03 / w)), 0); }
function fit(text, pt, w, h, where) { const need = lines(text, pt, w) * pt * 1.32 / 72; if (need > h + 0.03) warn.push(`slide ${cur} ${where}: need ${need.toFixed(2)} has ${h.toFixed(2)} "${String(text).slice(0, 24)}"`); }
function tx(s, text, x, y, w, h, o = {}) {
  const plain = Array.isArray(text) ? text.map(t => t.text + (t.options && t.options.breakLine ? '\n' : '')).join('') : text;
  const mx = typeof o.margin === 'number' ? o.margin / 72 : 0;
  fit(plain, o.fontSize || 14, w - 2 * mx, h, o.name || 'text');
  const { name, ...r } = o;
  s.addText(text, { x, y, w, h, fontSize: 14, color: INK, margin: 0, valign: 'top', isTextBox: true, lang: LANG, objectName: name || 'Text', ...r });
}
function box(s, x, y, w, h, fill = TINT, o = {}) { s.addShape(pres.ShapeType.roundRect, { x, y, w, h, fill: { color: fill }, line: o.line ? { color: o.line, width: 1 } : { type: 'none' }, rectRadius: o.r ?? 0.1, objectName: o.name || 'Card' }); }
function pill(s, text, x, y, w, fill, color = WHITE, h = 0.32, fs = 12) { s.addText(text, { shape: pres.ShapeType.roundRect, rectRadius: h / 2, x, y, w, h, fill: { color: fill }, color, fontSize: fs, bold: true, align: 'center', valign: 'middle', margin: 0, lang: LANG, isTextBox: true, objectName: 'Tag' }); fit(text, fs, w - 0.1, h + 0.1, 'pill'); }
// 深色条、气泡都是“底图 + 独立文本框”：有的预览器会忽略内边距，文字会冲出右边
function take(s, text, y, h = 0.62, x = X0, w = W0) { box(s, x, y, w, h, DEEP, { name: 'Takeaway card' }); s.addText(text, { x: x + 0.25, y, w: w - 0.5, h, color: WHITE, fontSize: 16, bold: true, valign: 'middle', margin: 0, lang: LANG, isTextBox: true, objectName: 'Takeaway' }); fit(text, 16, (w - 0.5) * 0.93, h, 'take'); }
function footnote(s, text, y = 6.36) { tx(s, text, X0, y, W0, 0.26, { fontSize: 11, color: MUTE, name: 'Footnote' }); }
const TONE = { good: [C.accent6, DEEP], warn: ['FBEBC8', INK], bad: ['F9DDD3', '8E2F14'], mute: ['EDEFEE', INK] };
const iconCache = {};
async function icon(name, hex) { const key = name + hex; if (!iconCache[key]) { const svg = renderToStaticMarkup(React.createElement(Fa[name], { color: '#' + hex, size: '256' })); iconCache[key] = 'image/png;base64,' + (await sharp(Buffer.from(svg)).png().toBuffer()).toString('base64'); } return iconCache[key]; }
function table(s, cols, rows, y, o = {}) {
  const size = o.size || 14, ws = cols.map(c => c[1]), hdr = cols.map((c, i) => ({ text: c[0], options: { bold: true, color: WHITE, fill: { color: GREEN }, fontSize: size, align: i && o.right ? 'right' : i && o.center ? 'center' : 'left', valign: 'middle' } }));
  const body = rows.map((r, ri) => r.map((c, i) => { const cell = typeof c === 'object' ? c : { t: c }; const b = cell.b !== undefined; const tone = cell.tone && TONE[cell.tone];
    const text = b ? cell.b : cell.t; const need = lines(text, size, ws[i] - 0.22);
    return { text, need, options: { fontSize: size, bold: b || !!(o.boldLast && ri === rows.length - 1), color: tone ? tone[1] : INK, fill: { color: tone ? tone[0] : (o.boldLast && ri === rows.length - 1 ? TINT : WHITE) }, align: (o.center || o.right) && i ? (o.right ? 'right' : 'center') : 'left', valign: 'middle' } }; }));
  let rowH = body.map(r => Math.max(o.rowH || 0.4, Math.max(...r.map(c => c.need)) * size * 1.25 / 72 + 0.1)); const hh = 0.38;
  const limit = o.limit || YB - 0.05; let total = hh + rowH.reduce((a, b) => a + b, 0);
  if (o.stretch && y + total < limit) { const add = Math.min((limit - y - total) / rowH.length, 0.3); rowH = rowH.map(h => h + add); total += add * rowH.length; } if (y + total > limit) warn.push(`slide ${cur} table: ends ${(y + total).toFixed(2)} limit ${limit}`);
  body.forEach(r => r.forEach(c => delete c.need));
  s.addTable([hdr, ...body], { x: o.x ?? X0, y, w: ws.reduce((a, b) => a + b, 0), colW: ws, rowH: [hh, ...rowH], border: { type: 'solid', pt: 0.75, color: HEX.accent6 }, margin: [0.04, 0.1, 0.04, 0.1], lang: LANG, objectName: 'Table' });
  return y + total;
}
const chartBase = (title) => ({ showTitle: true, title, titleFontSize: 14, titleFontFace: '+mn-lt', titleColor: INK, titleBold: true, catAxisLabelColor: INK, valAxisLabelColor: MUTE, catAxisLabelFontFace: '+mn-lt', valAxisLabelFontFace: '+mn-lt', catAxisLabelFontSize: 12, valAxisLabelFontSize: 11, dataLabelFontFace: '+mn-lt', dataLabelFontSize: 12, dataLabelColor: INK, legendFontFace: '+mn-lt', legendFontSize: 12, legendColor: INK, valGridLine: { color: 'DDE6E3', size: 0.75 }, catGridLine: { style: 'none' }, altText: title });
const hbar = (s, ch, x, y, w, h, o = {}) => s.addChart(pres.ChartType.bar, [{ name: ch.title, labels: ch.labels, values: ch.values }], { ...chartBase(ch.title), x, y, w, h, barDir: 'bar', catAxisOrientation: 'maxMin', valAxisHidden: true, valGridLine: { style: 'none' }, chartColors: [GREEN], showValue: true, dataLabelPosition: 'outEnd', dataLabelFormatCode: '#,##0', barGapWidthPct: 45, showLegend: false, valAxisMinVal: 0, ...o });
function bubble(s, kind, text, x, y, w, sub) {
  const pt = 13, pw = kind === 'out' || kind === 'in' ? w * 0.86 : w; const inner = pw - 0.32; const h = lines(text, pt, inner * 0.87) * pt * 1.3 / 72 + (sub ? 0.25 : 0) + 0.18;
  const st = { out: [GREEN, WHITE], in: ['FFFFFF', INK], card: ['FFFFFF', INK], sys: ['FBEBC8', INK], ledger: [DEEP, WHITE] }[kind];
  const bx = kind === 'in' ? x + w - pw : x;
  const runs = [{ text, options: { fontSize: pt, bold: kind === 'card' || kind === 'ledger', breakLine: !!sub, lang: /^[\x00-\x7f’–…]+$/.test(text) ? 'en-US' : LANG } }]; if (sub) runs.push({ text: sub, options: { fontSize: 12, color: kind === 'card' ? GREEN : st[1], lang: LANG } });
box(s, bx, y, pw, h, st[0], { r: 0.09, name: 'Bubble ' + kind });
  s.addText(runs, { x: bx + 0.16, y, w: inner, h, color: st[1], margin: 0, valign: 'middle', isTextBox: true, objectName: 'Mock ' + kind });
  return y + h + 0.07;
}
function specRows(s, spec, x, y, w, h) {
  const lw = 1.55, pt = 14, gap = 0; const hs = spec.map(r => lines(r[1], pt, w - lw - 0.25) * pt * 1.3 / 72 + 0.14); const tot = hs.reduce((a, b) => a + b, 0); const extra = Math.max(0, (h - tot) / spec.length); if (tot > h + .02) warn.push(`slide ${cur} spec overflow ${tot.toFixed(2)} > ${h}`);
  s.addTable(spec.map(r => [{ text: r[0], options: { bold: true, color: GREEN, fontSize: pt, valign: 'middle' } }, { text: r[1], options: { color: INK, fontSize: pt, valign: 'middle' } }]), { x, y, w, colW: [lw, w - lw], rowH: hs.map(v => v + extra), border: { type: 'none' }, margin: [0.02, 0.05, 0.02, 0.05], lang: LANG, objectName: 'Spec table',
  });
}
const arrow = (s, x, y, w = 0.32, h = 0.3, fill = SOFT, shape = 'rightArrow', rot = 0) => s.addShape(pres.ShapeType[shape], { x, y, w, h, rotate: rot, fill: { color: fill }, line: { type: 'none' }, objectName: 'Arrow' });

// ---------- layouts ----------
const L = {
  cover(s, d) { s.addText(d.subtitle, { placeholder: 'subtitle', lang: LANG }); s.addText(d.disclaimer, { placeholder: 'disclaimer', lang: LANG });
    tx(s, d.meta, 0.9, 4.1, 8, 0.35, { fontSize: 14, color: SOFT });
    // 档期格子：空位被填上
    const g = [1,1,0,1,1, 1,0,1,1,1, 1,1,1,2,1, 0,1,1,1,2]; g.forEach((v, i) => { const c = i % 5, r = (i / 5) | 0; s.addShape(pres.ShapeType.roundRect, { x: 9.9 + c * 0.52, y: 0.75 - 0.05 + r * 0.36 - 0.1, w: 0.44, h: 0.28, rectRadius: 0.05, fill: v === 0 ? { color: DEEP } : { color: v === 2 ? AMB : GREEN }, line: { color: v === 2 ? AMB : SOFT, width: 1 }, objectName: 'Calendar cell' }); }); },
  exec(s, d) {
    box(s, X0, Y0, 4.0, 4.9, DEEP); tx(s, d.thesisHead, 0.9, 1.9, 3.4, 0.3, { color: AMB, bold: true }); tx(s, d.thesis, 0.9, 2.28, 3.4, 2.1, { fontSize: 18, bold: true, color: WHITE });
    tx(s, d.kpiHead, 0.9, 4.62, 3.4, 0.3, { color: AMB, bold: true }); tx(s, d.kpi, 0.9, 4.95, 3.4, 0.5, { fontSize: 24, bold: true, color: WHITE }); tx(s, d.kpiNote, 0.9, 5.55, 3.4, 0.6, { color: LINE });
    d.points.forEach((p, i) => { const y = Y0 + i * 0.99; box(s, 4.85, y, 7.88, 0.9); s.addText(String(i + 1), { shape: pres.ShapeType.ellipse, x: 5.05, y: y + 0.24, w: 0.42, h: 0.42, fill: { color: GREEN }, color: WHITE, bold: true, fontSize: 14, align: 'center', valign: 'middle', margin: 0, objectName: 'Number' }); tx(s, p[0], 5.62, y, 1.3, 0.9, { bold: true, fontSize: 15, color: DEEP, valign: 'middle' }); tx(s, p[1], 6.95, y + 0.04, 5.62, 0.82, { valign: 'middle' }); }); },
  market(s, d) {
    d.stats.forEach((q, i) => { const y = Y0 + i * 1.22; box(s, X0, y, 5.0, 1.1); tx(s, q[0], 0.8, y, 1.75, 1.1, { fontSize: 26, bold: true, color: GREEN, valign: 'middle' }); tx(s, q[1], 2.62, y + 0.05, 2.85, 1.0, { valign: 'middle' }); });
    s.addChart(pres.ChartType.line, d.chart.series.map(a => ({ name: a[0], labels: d.chart.labels, values: a[1] })), { ...chartBase(d.chart.title), x: 5.9, y: Y0, w: 6.83, h: 3.55, chartColors: [GREEN, MUTE], lineSize: 3, lineDataSymbolSize: 7, valAxisMinVal: 90, valAxisMaxVal: 140, valAxisMajorUnit: 10, showLegend: true, legendPos: 'b', showValue: false });
    take(s, d.take, 5.4, 0.82); footnote(s, d.foot); },
  levers(s, d) { hbar(s, d.charts[0], X0, Y0, 6.3, 3.55, { valAxisMaxVal: 40000 }); hbar(s, d.charts[1], 7.1, Y0, 5.63, 3.55, { valAxisMaxVal: 40000 });
    d.takes.forEach((t, i) => { const w = 3.9, x = X0 + i * (w + 0.215); box(s, x, 5.35, w, 0.88, i === 1 ? DEEP : TINT); tx(s, t, x + 0.2, 5.35, w - 0.4, 0.88, { bold: true, fontSize: 15, valign: 'middle', color: i === 1 ? WHITE : DEEP }); }); footnote(s, d.foot); },
  table(s, d) { const lim = d.take ? (d.foot ? 5.5 : 5.78) : d.foot ? 6.27 : YB; const e = table(s, d.cols, d.rows, Y0, { size: d.size, rowH: d.rowH, center: d.center, limit: lim, stretch: true }); if (d.take) take(s, d.take, e + 0.16, 0.62); if (d.foot) footnote(s, d.foot, d.take ? 6.4 : Math.min(6.36, Math.max(e + 0.12, 6.3))); },
  async cards3(s, d) { for (let i = 0; i < 3; i++) { const c = d.cards[i], w = 3.9, x = X0 + i * (w + 0.215); box(s, x, Y0, w, 3.75); s.addShape(pres.ShapeType.ellipse, { x: x + 0.25, y: 1.87, w: 0.62, h: 0.62, fill: { color: GREEN }, line: { type: 'none' }, objectName: 'Icon circle' }); s.addImage({ data: await icon(c[0], 'FFFFFF'), x: x + 0.41, y: 2.03, w: 0.3, h: 0.3, altText: c[1] }); tx(s, c[1], x + 1.05, 1.87, w - 1.25, 0.62, { fontSize: 16, bold: true, valign: 'middle', color: DEEP }); tx(s, c[2], x + 0.25, 2.68, w - 0.5, 0.75, { fontSize: 36, bold: true, color: GREEN, valign: 'middle' }); tx(s, c[3], x + 0.25, 3.5, w - 0.5, 0.95, { fontSize: 15 }); tx(s, c[4], x + 0.25, 4.62, w - 0.5, 0.6, { fontSize: 12, color: MUTE }); }
    take(s, d.take, 5.6, 0.82); },
  whynow(s, d) { d.items.forEach((it, i) => { const y = Y0 + i * 0.96; box(s, X0, y, 6.5, 0.86); pill(s, it[0], 0.8, y + 0.27, 0.95, i === 3 ? AMB : GREEN, i === 3 ? INK : WHITE); tx(s, it[1], 1.92, y, 0.95, 0.86, { bold: true, fontSize: 15, valign: 'middle', color: DEEP }); tx(s, it[2], 2.9, y + 0.03, 4.05, 0.8, { valign: 'middle' }); });
    hbar(s, d.chart, 7.35, Y0 - 0.05, 5.38, 2.9, { dataLabelFormatCode: '0%', valAxisMaxVal: 1 }); tx(s, d.chartNote, 7.45, 4.58, 5.2, 0.8, { fontSize: 12, color: MUTE }); take(s, d.take, 5.65, 0.7); },
  gap(s, d) { const lx = 2.45, pw = 10.28, u = pw / 4; d.marks.forEach((m, i) => tx(s, m, lx + (i === 4 ? pw - 1 : i * u), Y0, 1, 0.28, { fontSize: 12, bold: true, color: MUTE, align: i === 4 ? 'right' : 'left' }));
    [[d.today, d.todayBlocks, 1.98], [d.agent, d.agentBlocks, 2.88]].forEach(([lab, bl, y]) => { tx(s, lab, X0, y, 1.75, 0.76, { bold: true, fontSize: 15, valign: 'middle', color: DEEP }); bl.forEach(b => { const t = b[3] === 'good' ? [GREEN, WHITE] : TONE[b[3]]; s.addText(b[0], { shape: pres.ShapeType.roundRect, rectRadius: 0.08, x: lx + b[1] * u, y, w: b[2] * u - 0.07, h: 0.76, fill: { color: t[0] }, color: t[1], bold: true, fontSize: 14, align: 'center', valign: 'middle', margin: 4, lang: LANG, isTextBox: true, objectName: 'Phase' }); fit(b[0], 14, b[2] * u - 0.2, 0.76, 'gap block'); }); });
    d.facts.forEach((f, i) => { const w = 3.9, x = X0 + i * (w + 0.215); box(s, x, 3.98, w, 2.2); tx(s, f[0], x + 0.25, 4.15, w - 0.5, 0.35, { fontSize: 18, bold: true, color: GREEN }); tx(s, f[1], x + 0.25, 4.6, w - 0.5, 1.45, { fontSize: 15 }); }); footnote(s, d.foot); },
  vision(s, d) { const cx = X0, bw = 3.95; // loop 2x2 + centre
    const pos = [[X0, Y0], [X0 + 4.35, Y0], [X0 + 4.35, Y0 + 1.95], [X0, Y0 + 1.95]]; box(s, X0 - 0.0, Y0, 8.3, 3.5, WHITE, { line: LINE, name: 'Loop frame' });
    d.loop.forEach((l, i) => { const [x, y] = [[X0 + 0.15, Y0 + 0.15], [X0 + 5.2, Y0 + 0.15], [X0 + 5.2, Y0 + 2.0], [X0 + 0.15, Y0 + 2.0]][i]; box(s, x, y, 2.95, 1.35); tx(s, [{ text: l[0] + '  ', options: { bold: true, fontSize: 18, color: GREEN } }, { text: l[1], options: { fontSize: 13, color: MUTE } }], x + 0.2, y + 0.12, 2.6, 0.38, { fontSize: 18 }); tx(s, l[2], x + 0.2, y + 0.58, 2.6, 0.7, {}); });
    s.addText([{ text: d.center[0], options: { fontSize: 18, bold: true, breakLine: true } }, { text: d.center[1], options: { fontSize: 13, breakLine: true } }, { text: d.center[2], options: { fontSize: 13 } }], { shape: pres.ShapeType.ellipse, x: X0 + 3.32, y: Y0 + 0.92, w: 1.66, h: 1.66, fill: { color: DEEP }, color: WHITE, align: 'center', valign: 'middle', margin: 0, lang: LANG, objectName: 'Agent' });
    arrow(s, X0 + 3.95, Y0 + 0.42, 0.4, 0.3, AMB); arrow(s, X0 + 6.5, Y0 + 1.6, 0.4, 0.3, AMB, 'rightArrow', 90); arrow(s, X0 + 3.95, Y0 + 2.8, 0.4, 0.3, AMB, 'leftArrow'); arrow(s, X0 + 1.4, Y0 + 1.6, 0.4, 0.3, AMB, 'rightArrow', 270);
    box(s, 9.15, Y0, 3.58, 3.5, TINT); tx(s, d.skillsHead, 9.38, Y0 + 0.14, 3, 0.3, { bold: true, color: DEEP, fontSize: 16 }); d.skills.forEach((k, i) => { const y = Y0 + 0.55 + i * 0.41; s.addText(String(i + 1), { shape: pres.ShapeType.ellipse, x: 9.38, y: y + 0.03, w: 0.28, h: 0.28, fill: { color: i < 3 ? GREEN : SOFT }, color: i < 3 ? WHITE : INK, bold: true, fontSize: 11, align: 'center', valign: 'middle', margin: 0, objectName: 'Number' }); tx(s, k, 9.8, y, 2.8, 0.34, { fontSize: 15, valign: 'middle', bold: i < 3 }); });
    tx(s, d.dataHead, X0, 5.28, 2.1, 0.42, { bold: true, color: DEEP, valign: 'middle' }); const n = d.data.length, dw = 10.0 / n; d.data.forEach((k, i) => pill(s, k, 2.73 + i * dw, 5.28, dw - 0.1, LINE, DEEP, 0.42, 13)); take(s, d.take, 5.92, 0.66); },
  map(s, d) { const rows = d.rows.map(r => { const t = r.slice(1, 5).reduce((a, v, i) => a + v * d.weights[i], 0); return [{ b: r[0] }, ...r.slice(1, 5).map(v => ({ t: '●'.repeat(v) + '○'.repeat(5 - v) })), { b: t.toFixed(2) }, { t: r[5], tone: r[6] }]; });
    for (let i = 1; i < rows.length; i++) if (+rows[i][5].b > +rows[i - 1][5].b + 1e-9) warn.push('map not sorted at ' + rows[i][0].b); table(s, d.cols.map((c, i) => [c, [3.1, 1.5, 1.5, 1.5, 1.5, 0.9, 2.13][i]]), rows, Y0, { center: true, rowH: 0.42, limit: 6.3 }); footnote(s, d.foot); },
  notdo(s, d) { table(s, d.heads.map((h, i) => [h, [3.3, 4.5, 4.33][i]]), d.rows.map(r => [{ b: r[0] }, r[1], { t: r[2], tone: 'good' }]), Y0, { rowH: 0.6 }); },
  feature(s, d) { pill(s, d.phase, X0, Y0 - 0.08, 0.95, GREEN); pill(s, d.auto, X0 + 1.05, Y0 - 0.08, cw(d.auto, 12) + 0.45, LINE, DEEP); specRows(s, d.spec, X0, 2.02, 7.0, 4.5);
    box(s, 7.95, Y0 - 0.08, 4.78, 5.02, TINT); tx(s, d.mockHead, 8.2, Y0 + 0.06, 4.3, 0.3, { bold: true, fontSize: 15, color: DEEP }); tx(s, d.mockSub, 8.2, Y0 + 0.38, 4.3, 0.27, { fontSize: 12, color: MUTE }); let y = Y0 + 0.74; d.mock.forEach(m => { y = bubble(s, m[0], m[1], 8.2, y, 4.28, m[2]); }); if (y > 6.52) warn.push(`slide ${cur} mock ends ${y.toFixed(2)}`); },
  timeline(s, d) { pill(s, d.phase, X0, Y0 - 0.08, 0.95, GREEN); pill(s, d.auto, X0 + 1.05, Y0 - 0.08, cw(d.auto, 12) + 0.45, LINE, DEEP); tx(s, d.mockHead, 4.4, Y0 - 0.08, 6, 0.32, { fontSize: 13, color: MUTE, valign: 'middle' });
    const w = 2.27; d.steps.forEach((t, i) => { const x = X0 + i * (w + 0.195); box(s, x, 2.02, w, 1.88, i === 4 ? DEEP : TINT); tx(s, t[0], x + 0.17, 2.1, 1.0, 0.36, { fontSize: 18, bold: true, color: i === 4 ? AMB : GREEN }); tx(s, t[1], x + 0.17, 2.47, w - 0.3, 0.3, { fontSize: 15, bold: true, color: i === 4 ? WHITE : DEEP }); tx(s, t[2], x + 0.17, 2.8, w - 0.3, 1.08, { fontSize: 13, color: i === 4 ? WHITE : INK }); });
    specRows(s, d.spec, X0, 4.0, W0, 1.95); take(s, d.value, 6.05, 0.55); },
  week(s, d) { tx(s, d.heads[0], 1.75, Y0 - 0.02, 4, 0.3, { bold: true, color: GREEN }); tx(s, d.heads[1], 7.3, Y0 - 0.02, 4, 0.3, { bold: true, color: GREEN });
    d.days.forEach((r, i) => { const y = 1.95 + i * 0.62; box(s, X0, y, W0, 0.54, i % 2 ? WHITE : TINT); tx(s, r[0], 0.8, y, 0.8, 0.54, { bold: true, fontSize: 15, valign: 'middle', color: DEEP }); tx(s, r[1], 1.75, y, 3.9, 0.54, { valign: 'middle', fontSize: 15 }); pill(s, r[2], 5.85, y + 0.1, 1.05, r[2].startsWith('0') ? LINE : AMB, INK, 0.34, 13); tx(s, r[3], 7.3, y, 5.3, 0.54, { valign: 'middle', fontSize: 15 }); }); footnote(s, d.foot); },
  steps7(s, d) { const w = 1.9; d.steps.forEach((t, i) => { const x = X0 + i * (w + 0.146); box(s, x, Y0, w, 2.55, i === 5 ? DEEP : TINT); tx(s, t[0], x + 0.16, Y0 + 0.14, w - 0.3, 0.3, { bold: true, color: i === 5 ? AMB : GREEN, fontSize: 15 }); tx(s, t[1], x + 0.16, Y0 + 0.5, w - 0.3, 0.35, { bold: true, fontSize: 15, color: i === 5 ? WHITE : DEEP }); tx(s, t[2], x + 0.16, Y0 + 0.92, w - 0.3, 1.5, { color: i === 5 ? WHITE : INK }); });
    tx(s, d.entryHead, X0, 4.42, 8, 0.35, { bold: true, fontSize: 16, color: DEEP }); d.entries.forEach((e, i) => { const x = X0 + (i % 2) * 6.17, y = 4.85 + (i >> 1) * 0.68; box(s, x, y, 5.96, 0.58, WHITE, { line: LINE }); tx(s, e, x + 0.2, y, 5.6, 0.58, { valign: 'middle' }); }); tx(s, d.foot, X0, 6.26, W0, 0.42, { fontSize: 11, color: MUTE }); },
  ladder(s, d) { d.levels.forEach((l, i) => { const w = 3.85, x = X0 + i * (w + 0.29), h = 1.15 + i * 0.32, y = Y0 + 1.79 - h; box(s, x, y, w, h, [TINT, LINE, DEEP][i]); tx(s, l[0], x + 0.22, y + 0.12, 2, 0.4, { fontSize: 20, bold: true, color: i === 2 ? WHITE : DEEP }); tx(s, l[1], x + 0.22, y + 0.53, w - 0.4, 0.28, { color: i === 2 ? WHITE : INK }); tx(s, l[2], x + 0.22, y + 0.82, w - 0.4, 0.28, { fontSize: 13, color: i === 2 ? AMB : MUTE, bold: i === 2 }); });
    [[d.upHead, d.up, GREEN], [d.downHead, d.down, INK], [d.neverHead, d.never, RED]].forEach((c, i) => { const w = 3.85, x = X0 + i * (w + 0.29); tx(s, c[0], x, 3.68, w, 0.35, { fontSize: 16, bold: true, color: c[2] }); s.addText(c[1].map((t, j) => ({ text: t, options: { bullet: { indent: 14 }, breakLine: j < c[1].length - 1, paraSpaceAfter: 6 } })), { x, y: 4.06, w, h: 1.5, fontSize: 15, color: INK, margin: 0, valign: 'top', isTextBox: true, lang: LANG, objectName: 'List' }); }); take(s, d.take, 5.62, 0.6); footnote(s, d.foot); },
  measure(s, d) { box(s, X0, Y0, 6.9, 3.0); const f = d.flow; const node = (t, x, y, w, fill, col) => { s.addText([{ text: t[0], options: { bold: true, fontSize: 15, breakLine: true } }, { text: t[1], options: { fontSize: 13 } }], { shape: pres.ShapeType.roundRect, rectRadius: 0.1, x, y, w, h: 0.95, fill: { color: fill }, color: col, align: 'center', valign: 'middle', margin: 4, lang: LANG, isTextBox: true, objectName: 'Node' }); };
    node(f[0], 0.85, 2.38, 2.5, WHITE, INK); node(f[1], 4.3, 1.8, 2.9, GREEN, WHITE); node(f[2], 4.3, 2.95, 2.9, AMB, INK); arrow(s, 3.6, 2.3, 0.45, 0.3, SOFT, 'rightArrow', -25); arrow(s, 3.6, 3.08, 0.45, 0.3, SOFT, 'rightArrow', 25); tx(s, d.result, 0.85, 4.05, 6.4, 0.42, { bold: true, fontSize: 18, color: DEEP, align: 'center', valign: 'middle' });
    d.stats.forEach((q, i) => { const y = Y0 + i * 1.55; box(s, 7.75, y, 4.98, 1.45, i ? DEEP : TINT); tx(s, q[0], 8.0, y + 0.12, 4.5, 0.5, { fontSize: 24, bold: true, color: i ? AMB : GREEN }); tx(s, q[1], 8.0, y + 0.66, 4.5, 0.72, { color: i ? WHITE : INK }); });
    d.rules.forEach((r, i) => { const w = 3.9, x = X0 + i * (w + 0.215); box(s, x, 4.85, w, 0.95, WHITE, { line: LINE }); tx(s, r, x + 0.2, 4.85, w - 0.4, 0.95, { valign: 'middle', fontSize: 15 }); }); tx(s, d.foot, X0, 6.0, W0, 0.45, { fontSize: 11, color: MUTE }); },
  roi(s, d) { const ch = d.chart; s.addChart(pres.ChartType.bar, ch.series.map(a => ({ name: a[0], labels: ch.labels, values: a[1] })), { ...chartBase(ch.title), x: X0, y: Y0 - 0.05, w: 7.0, h: 4.6, barDir: 'bar', barGrouping: 'stacked', catAxisOrientation: 'maxMin', chartColors: [SOFT, GREEN, DEEP, AMB], barGapWidthPct: 45, valAxisLabelFormatCode: '#,##0', valAxisMinVal: 0, valAxisMaxVal: 1500, valAxisMajorUnit: 250, valAxisPosition: 'b', showLegend: true, legendPos: 'b', showValue: false });
    table(s, d.tableCols.map((c, i) => [c, [2.12, 0.86, 0.95, 0.95][i]]), d.tableRows.map((r, i) => i % 2 ? r : [{ b: r[0] }, ...r.slice(1).map(z => ({ b: z }))]), Y0, { x: 7.85, right: true, rowH: 0.42, limit: 4.15 });
    d.points.forEach((q, i) => { const y = 4.24 + i * 1.02; box(s, 7.85, y, 4.88, 0.94, i ? TINT : DEEP); tx(s, q, 8.05, y, 4.5, 0.94, { valign: 'middle', color: i ? INK : WHITE, bold: !i }); }); footnote(s, d.foot); },
  pricing(s, d) { d.tiers.forEach((t, i) => { const w = 2.9, x = X0 + i * (w + 0.177), hi = i === d.highlight; box(s, x, Y0, w, 2.42, hi ? DEEP : TINT); tx(s, t[0], x + 0.2, Y0 + 0.12, w - 0.4, 0.38, { fontSize: 18, bold: true, color: hi ? WHITE : DEEP }); tx(s, t[1], x + 0.2, Y0 + 0.52, w - 0.4, 0.28, { fontSize: 13, color: hi ? AMB : MUTE, bold: hi }); s.addText(t[2].map((q, j) => ({ text: q, options: { bullet: { indent: 12 }, breakLine: j < t[2].length - 1, paraSpaceAfter: 4 } })), { x: x + 0.2, y: Y0 + 0.9, w: w - 0.35, h: 1.45, fontSize: 14, color: hi ? WHITE : INK, margin: 0, valign: 'top', isTextBox: true, lang: LANG, objectName: 'Tier features' }); fit(t[2].join('\n'), 14, w - 0.55, 1.45, 'tier'); });
    tx(s, d.optHead, X0, 4.2, 8, 0.32, { bold: true, fontSize: 16, color: DEEP }); table(s, [3.3, 8.83].map((w, i) => [d.optCols[i], w]), d.opts.map(o => [{ b: o[0] }, { t: o[1], tone: o[2] }]), 4.58, { rowH: 0.4, limit: 6.3 }); footnote(s, d.foot, 6.4); },
  econ(s, d) { table(s, d.cols.map((c, i) => [c, [3.05, 1.6, 1.65, 1.65][i]]), d.rows.map((r, i) => i === d.rows.length - 1 ? [{ b: r[0] }, ...r.slice(1).map(z => ({ t: z, tone: z.startsWith('-') ? 'bad' : 'good' }))] : r), Y0, { right: true, rowH: 0.46, boldLast: true, size: 14, limit: 6.1 });
    box(s, 8.8, Y0, 3.93, 2.45, DEEP); tx(s, d.sideHead, 9.02, Y0 + 0.15, 3.5, 0.4, { fontSize: 17, bold: true, color: AMB }); tx(s, d.side.join('\n'), 9.02, Y0 + 0.65, 3.5, 1.7, { color: WHITE, paraSpaceAfter: 4 }); box(s, 8.8, 4.2, 3.93, 1.75); tx(s, d.mustHead, 9.02, 4.33, 3.5, 0.35, { fontSize: 16, bold: true, color: DEEP }); tx(s, d.must.join('\n'), 9.02, 4.75, 3.5, 1.1, { paraSpaceAfter: 4 }); tx(s, d.foot, X0, 6.2, W0, 0.45, { fontSize: 11, color: MUTE }); },
  arch(s, d) { const lh = 0.66; d.layers.forEach((l, i) => { const y = Y0 + i * (lh + 0.1), hi = i === 2; box(s, X0, y, 9.0, lh, hi ? DEEP : TINT); tx(s, l[0], 0.8, y, 1.5, lh, { bold: true, fontSize: 15, color: hi ? AMB : DEEP, valign: 'middle' }); const n = l[1].length, av = 7.05, tot = l[1].reduce((a, t) => a + cw(t, 13) + 0.3, 0), sp = Math.min(0.14, (av - tot) / Math.max(1, n - 1)); if (tot > av) warn.push(`slide ${cur} arch row ${i} ${tot.toFixed(2)}`); let x = 2.35; l[1].forEach(t => { const w = cw(t, 13) + 0.3; pill(s, t, x, y + 0.14, w, hi ? GREEN : WHITE, hi ? WHITE : INK, 0.38, 13); x += w + sp; }); });
    const H = 5 * lh + 0.4; box(s, 9.85, Y0, 2.88, H, TINT); tx(s, d.sideHead, 10.05, Y0 + 0.18, 2.5, 0.35, { bold: true, fontSize: 16, color: GREEN }); s.addText(d.side.map((t, j) => ({ text: t, options: { bullet: { indent: 14 }, breakLine: j < d.side.length - 1, paraSpaceAfter: 10 } })), { x: 10.05, y: Y0 + 0.7, w: 2.5, h: 2.7, fontSize: 15, margin: 0, color: INK, valign: 'top', isTextBox: true, lang: LANG, objectName: 'Ledger' });
    d.points.forEach((q, i) => { const w = 3.9, x = X0 + i * (w + 0.215); box(s, x, 5.55, w, 0.98, WHITE, { line: LINE }); tx(s, q, x + 0.2, 5.55, w - 0.4, 0.98, { valign: 'middle' }); }); },
  p0(s, d) { d.panels.forEach((p, i) => { const w = 5.96, x = X0 + i * 6.17; box(s, x, Y0, w, 3.8); tx(s, p[0], x + 0.25, Y0 + 0.14, w - 0.5, 0.42, { fontSize: 20, bold: true, color: DEEP }); p[1].forEach((r, j) => { const y = Y0 + 0.68 + j * 1.02; pill(s, r[0], x + 0.25, y + 0.28, 1.0, [MUTE, RED, GREEN][j], WHITE, 0.34, 13); tx(s, r[1], x + 1.42, y, w - 1.65, 0.96, { valign: 'middle', bold: j === 2 }); }); }); take(s, d.take, 5.58, 0.66); footnote(s, d.foot); },
  roadmap(s, d) { const lx = X0, cwid = W0 / 12; d.months.forEach((m, i) => { tx(s, m, lx + i * cwid, Y0 - 0.02, cwid, 0.28, { fontSize: 12, align: 'center', color: MUTE }); }); const fills = [MUTE, GREEN, DEEP, AMB];
    d.phases.forEach((p, i) => { const x = lx + p[1] * cwid, w = p[2] * cwid - 0.06; s.addText(p[0], { shape: pres.ShapeType.homePlate, x, y: Y0 + 0.3, w, h: 0.6, fill: { color: fills[i] }, color: i === 3 ? INK : WHITE, bold: true, fontSize: 15, align: 'center', valign: 'middle', margin: 0, lang: LANG, isTextBox: true, objectName: 'Phase' });
      const cwd = 2.9, cx = X0 + i * (cwd + 0.177); box(s, cx, 2.72, cwd, 3.52); tx(s, d.monthLabel(p[1] + 1, p[1] + p[2]), cx + 0.2, 2.84, cwd - 0.4, 0.35, { bold: true, fontSize: 17, color: DEEP }); tx(s, d.taskHead, cx + 0.2, 3.22, 2, 0.26, { fontSize: 12, bold: true, color: MUTE }); tx(s, p[3].join('\n'), cx + 0.2, 3.48, cwd - 0.35, 1.1, { paraSpaceAfter: 3 }); tx(s, d.gateHead, cx + 0.2, 4.72, 2, 0.26, { fontSize: 12, bold: true, color: RED }); tx(s, p[4], cx + 0.2, 4.98, cwd - 0.35, 1.15, { bold: true }); }); footnote(s, d.foot); },
  decisions(s, d) { tx(s, d.decHead, X0, Y0 - 0.02, 5, 0.35, { bold: true, fontSize: 18, color: GREEN }); d.decisions.forEach((q, i) => { const y = 2.05 + i * 0.74; box(s, X0, y, 6.9, 0.64); s.addText(String(i + 1), { shape: pres.ShapeType.ellipse, x: 0.78, y: y + 0.12, w: 0.4, h: 0.4, fill: { color: GREEN }, color: WHITE, bold: true, fontSize: 14, align: 'center', valign: 'middle', margin: 0, objectName: 'Number' }); tx(s, q[0], 1.35, y, 3.35, 0.64, { bold: true, fontSize: 15, valign: 'middle' }); tx(s, q[1], 4.8, y, 2.6, 0.64, { fontSize: 13, valign: 'middle', color: MUTE }); });
    tx(s, d.openHead, 7.95, Y0 - 0.02, 4.7, 0.35, { bold: true, fontSize: 18, color: DEEP }); s.addText(d.open.map((t, j) => ({ text: t, options: { bullet: { indent: 14 }, breakLine: j < d.open.length - 1, paraSpaceAfter: 8 } })), { x: 7.95, y: 2.1, w: 4.78, h: 3.55, fontSize: 15, color: INK, margin: 0, valign: 'top', isTextBox: true, lang: LANG, objectName: 'Open questions' }); take(s, d.close, 5.85, 0.76); },
  sens(s, d) { hbar(s, d.chart, X0, Y0, 7.4, 4.6, { valAxisMaxVal: 800 }); d.points.forEach((q, i) => { const y = Y0 + i * 1.55; box(s, 8.25, y, 4.48, 1.42, i ? TINT : DEEP); tx(s, q, 8.5, y, 4.0, 1.42, { fontSize: 16, valign: 'middle', bold: !i, color: i ? INK : WHITE }); }); footnote(s, d.foot); },
  messages(s, d) { tx(s, d.heads[0], 2.5, Y0 - 0.02, 5, 0.3, { bold: true, color: GREEN }); tx(s, d.heads[1], 8.85, Y0 - 0.02, 3.5, 0.3, { bold: true, color: GREEN }); d.items.forEach((m, i) => { const y = 2.0 + i * 1.44; box(s, X0, y, W0, 1.3); tx(s, m[0], 0.85, y, 1.5, 1.3, { bold: true, fontSize: 16, valign: 'middle', color: DEEP }); box(s, 2.5, y + 0.05, 6.1, 1.2, GREEN, { name: 'SMS bubble' }); s.addText(m[1], { x: 2.68, y: y + 0.05, w: 5.74, h: 1.2, color: WHITE, fontSize: 13, margin: 0, valign: 'middle', lang: 'en-US', isTextBox: true, objectName: 'SMS' }); fit(m[1], 13, 5.0, 1.17, 'sms'); tx(s, m[2], 8.85, y, 3.7, 1.3, { valign: 'middle' }); }); footnote(s, d.foot); },
  limits(s, d) { d.items.forEach((m, i) => { const w = 5.96, x = X0 + (i % 2) * 6.17, y = Y0 + (i >> 1) * 1.62; box(s, x, y, w, 1.46); tx(s, m[0], x + 0.25, y + 0.18, w - 0.5, 0.36, { bold: true, fontSize: 17, color: GREEN }); tx(s, m[1], x + 0.25, y + 0.62, w - 0.5, 0.75, { fontSize: 15 }); }); },
  sources(s, d) { table(s, d.cols.map((c, i) => [c, [0.45, 3.5, 2.5, 5.68][i]]), d.rows, Y0 - 0.12, { size: 10, rowH: 0.27, limit: 6.75 }); },
};

(async () => {
  const per = 14, all = SRC.map((r, i) => [String(i + 1), r[1], r[3], r[5]]); const slides = T.slides.slice(); const n = Math.ceil(all.length / per);
  for (let i = 0; i < n; i++) slides.push({ sec: slides[slides.length - 1].sec, layout: 'sources', title: T.sourcesTitle(`${i + 1}/${n}`), cols: T.sourcesCols, rows: all.slice(i * per, (i + 1) * per), notes: T.sourcesNotes });
  let last = null;
  for (const d of slides) { cur++; if (d.sec !== last) { pres.addSection({ title: d.sec }); last = d.sec; }
    const s = pres.addSlide({ masterName: d.layout === 'cover' ? 'COVER' : 'CONTENT', sectionTitle: d.sec }); s.addText(d.title, { placeholder: 'title', lang: LANG });
    if (d.layout !== 'cover') { fit(d.title, 28, W0, 0.6, 'TITLE'); tx(s, d.sec, X0, 0.36, 5, 0.24, { fontSize: 12, bold: true, color: GREEN, name: 'Section label' });
      if (d.src) { const t = `${T.meta.sourceLabel}：` + d.src.map(i => `[${i}] ${SRC[i - 1][1]}`).join('；'); fit(t, 10, 12.13, 0.42, 'source'); s.addText(t, { placeholder: 'source', lang: LANG }); } else s.addText(' ', { placeholder: 'source' }); }
    await L[d.layout](s, d); s.addNotes(d.notes || ''); }
  await pres.writeFile({ fileName: OUT }); await applyTheme(OUT, THEME);
  // 东亚字体写进主题；去掉 pptxgenjs 写入 run 的空白占位
  const z = await JSZip.loadAsync(fs.readFileSync(OUT)); const tp = 'ppt/theme/theme1.xml'; let th = await z.file(tp).async('string'); th = th.replace(/<a:ea typeface="[^"]*"\/>/g, `<a:ea typeface="${EA}"/>`); z.file(tp, th);
  await fixCharts(z);
  await uniqueIds(z);
  for (const k of Object.keys(z.files)) if (z.files[k].dir) delete z.files[k]; // 目录项会让部分云端服务打不开
  fs.writeFileSync(OUT, await z.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' }));
  console.log(`${cur} slides -> ${OUT}`); warn.forEach(w => console.log('WARN', w));
})().catch(e => { console.error(e); process.exit(1); });
