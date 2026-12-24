// pptxgenjs 写出的图表 XML 不完全符合 dml-chart.xsd，这里按 schema 重排并清理。每次生成都会执行。
// CT_LineSer / CT_BarSer / CT_LineChart / CT_BarChart 的子元素顺序见 ECMA-376 dml-chart.xsd
const LINE_SER = ['idx', 'order', 'tx', 'spPr', 'marker', 'dPt', 'dLbls', 'trendline', 'errBars', 'cat', 'val', 'smooth', 'extLst'];
const BAR_SER = ['idx', 'order', 'tx', 'spPr', 'invertIfNegative', 'pictureOptions', 'dPt', 'dLbls', 'trendline', 'errBars', 'cat', 'val', 'shape', 'extLst'];
const LINE = ['grouping', 'varyColors', 'ser', 'dLbls', 'dropLines', 'hiLowLines', 'upDownBars', 'marker', 'smooth', 'axId', 'extLst'];
const BAR = ['barDir', 'grouping', 'varyColors', 'ser', 'dLbls', 'gapWidth', 'overlap', 'serLines', 'axId', 'extLst'];

// 拆出一段 XML 的顶层子元素
function children(xml) {
  const out = [], re = /<(\/?)([\w:]+)([^>]*?)(\/?)>/g; let depth = 0, start = 0, name = '', m;
  while ((m = re.exec(xml))) {
    if (m[1]) { if (--depth === 0) out.push([name, xml.slice(start, re.lastIndex)]); continue; }
    if (depth === 0) { start = m.index; name = m[2].replace(/^c:/, ''); }
    if (m[4]) { if (depth === 0) out.push([name, xml.slice(start, re.lastIndex)]); } else depth++;
  }
  return out;
}
// 只留 schema 允许的元素，并按 schema 顺序排列（同名元素保持原顺序）
const arrange = (kids, order) => order.map(n => kids.filter(k => k[0] === n).map(k => k[1]).join('')).join('');

function fixChart(c) {
  c = c.replace(/<c:multiLvlStrRef>([\s\S]*?)<\/c:multiLvlStrRef>/g, (_, b) => '<c:strRef>' + b.replace(/multiLvlStrCache/g, 'strCache').replace(/<\/?c:lvl>/g, '') + '</c:strRef>');
  c = c.replace(/<c:showLeaderLines [^>]*\/>/g, '').replace(/<c:roundedCorners val="1"\/>/, '<c:roundedCorners val="0"/>');
  const axes = new Set([...c.matchAll(/<c:(?:cat|val|date|ser)Ax>\s*<c:axId val="(\d+)"/g)].map(m => m[1]));
  c = c.replace(/<c:(line|bar)Chart>([\s\S]*?)<\/c:\1Chart>/g, (_, type, body) => {
    let kids = children(body).filter(([n, x]) => n !== 'axId' || axes.has(x.match(/val="(\d+)"/)[1])); // 去掉没有声明的第三个轴
    if (type === 'line' && !kids.some(k => k[0] === 'grouping')) kids.push(['grouping', '<c:grouping val="standard"/>']);
    kids = kids.map(([n, x]) => n !== 'ser' ? [n, x] : [n, '<c:ser>' + arrange(children(x.replace(/^<c:ser>|<\/c:ser>$/g, '')), type === 'line' ? LINE_SER : BAR_SER) + '</c:ser>']);
    let out = arrange(kids, type === 'line' ? LINE : BAR);
    if (/<c:grouping val="clustered"\/>/.test(out)) out = out.replace(/<c:dLblPos [^>]*\/>/g, '').replace(/(<\/c:txPr>\s*)(<c:showLegendKey)/g, '$1<c:dLblPos val="outEnd"/>$2');
    return `<c:${type}Chart>${out}</c:${type}Chart>`;
  });
  return c;
}
async function fixCharts(zip) {
  for (const f of Object.keys(zip.files).filter(n => /^ppt\/charts\/chart\d+\.xml$/.test(n))) zip.file(f, fixChart(await zip.file(f).async('string')));
}
// pptxgenjs 在同一页会写出重复的图形 id，不同页也共用同一批 id；给每个图形一个全稿唯一的 id
async function uniqueIds(zip) {
  const num = f => +f.match(/(\d+)\.xml$/)[1];
  for (const f of Object.keys(zip.files).filter(n => /^ppt\/slides\/slide\d+\.xml$/.test(n))) {
    let i = num(f) * 1000;
    zip.file(f, (await zip.file(f).async('string')).replace(/(<p:cNvPr id=")(\d+)(")/g, (_, a, id, c) => a + (id === '1' ? 1 : ++i) + c));
  }
}
module.exports = { fixCharts, fixChart, uniqueIds };
