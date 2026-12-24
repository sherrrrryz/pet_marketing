// 由 sources.js 生成 ../sources.md；页码从 content 的 src 数组反查，保证和 deck 一致
const fs = require('fs'), path = require('path');
const S = require('./sources'), T = require('./content_zh.js');
const pages = S.map(() => []);
T.slides.forEach((d, i) => (d.src || []).forEach(n => pages[n - 1].push(i + 1)));
const KIND = { moego: 'MoeGo 官方页面', vendor: '竞品与厂商', gov: '政府数据与法规', research: '调查与行业数据', kb: '本地知识库（含估算）' };
const READ = { open: '打开原页或原文件', kb: '经本地知识库转引', search: '只看到搜索摘要' };
let o = `# 来源清单\n\n编号与 deck 里的 [n] 一致。由 \`src/sources.js\` 生成，请改那里，再运行 \`node src/make_sources.js\`。\n\n`;
o += `- **打开原页或原文件**：制作时读过内容。\n- **经本地知识库转引**：数字取自知识库页面，那一页附有原始链接；没有再次打开原页。\n- 标为“本地知识库”的条目多是模型或整理，不是外部证据。\n- 厂商数字是厂商自述，没有独立核实。\n\n`;
for (const k of Object.keys(KIND)) { const rows = S.map((r, i) => [r, i]).filter(([r]) => r[0] === k); if (!rows.length) continue;
  o += `## ${KIND[k]}\n\n| # | 来源 | 日期 | 读取方式 | 用来支持什么 | 页码 |\n|---|---|---|---|---|---|\n`;
  rows.forEach(([r, i]) => { const url = /^https?:/.test(r[2]) ? r[2] : '../../' + r[2]; o += `| ${i + 1} | [${r[1]}](${url}) | ${r[3]} | ${READ[r[4]] || r[4]} | ${r[5]} | ${pages[i].join('、') || '仅作背景'} |\n`; }); o += '\n'; }
o += `## MoeGo 能力的公开状态（2026-12-24）\n\n| 能力 | 状态 | 依据 |\n|---|---|---|\n`;
[['Smart Schedule、路线优化', '已上线', '2'], ['Workflows、campaign', '已上线', '10'], ['Rebook reminder', '已上线；过期后停发', '6、7'], ['Abandoned booking recovery', '已上线；每次 1 条', '3、9'], ['Grooming waitlist', '已上线；推荐时段，由员工操作', '8'], ['Review Booster', '已上线；按评分门槛发链接', '13'], ['Leads、Google Ads 关联', 'Beta', '11'], ['MoeGo Calling', 'Closed beta', '5'], ['AI Receptionist', '仅 waitlist', '4'], ['经营 agent、官方 MCP', '公开页面未找到（不等于没有）；第三方 Cotlet 提供非官方浏览器通道', '14、15、54']].forEach(r => { o += `| ${r[0]} | ${r[1]} | [${r[2]}] |\n`; });
fs.writeFileSync(path.join(__dirname, '../sources.md'), o); console.log('sources.md', S.length, 'unused:', pages.map((p, i) => p.length ? 0 : i + 1).filter(Boolean).join(','));
for (const r of S) if (!/^https?:/.test(r[2]) && !fs.existsSync(path.join(__dirname, '../../..', r[2]))) console.log('MISSING FILE', r[2]);
