// 所有测算只在这里算一次；幻灯片文字从这里取数。全部是 outside-in 估算，不是 MoeGo 内部数据。
// Every modelled number in the deck is computed here once. All inputs are outside-in estimates.
const r = Math.round;

// ---------- 1. 商家每月增量贡献 (contribution, not ticket) ----------
const shops = {
  salon: { ticket: 80, dogs: 375, contrib: 34, newClient: 146, overdue: 60, missed: 16, addonPrice: 15, addonKeep: 0.37, fee: 90 },
  van:   { ticket: 125, dogs: 100, contrib: 109, newClient: 501, overdue: 20, missed: 14, addonPrice: 20, addonKeep: 0.85, fee: 60 },
  home:  { ticket: 75, dogs: 96, contrib: 70, newClient: 322, overdue: 12, missed: 5, addonPrice: 15, addonKeep: 0.90, fee: null },
};
// 2026-12-24 与 01-marketing 复核后的口径 (booking-funnel、lapsed、email-sms 三个 revenue-impact.md)：
// - missed 只数“没接到、也没再打来”的新客。salon：两人店 11.6 个，按 375/280 放大约 16；van：04 cost-and-roi 的 14
// - 新客约上后按 88% 到店；回填里一半是老客提前来，不是新增；约满且有 waitlist 时空出的日期能再卖，算全额
// - 点头时间：每周 20 分钟，按 $30/小时
const show = 0.88, newShare = 0.5, approval = r(20 * 52 / 12 / 60 * 30);
const rates = {
  low:  { rebook: 0.03, cancel: 0.05, fill: { salon: 0.15, van: 0.20, home: 0.20 }, lead: 0.05, addon: 0.01 },
  base: { rebook: 0.08, cancel: 0.05, fill: { salon: 0.30, van: 0.40, home: 0.40 }, lead: 0.15, addon: 0.04 },
  high: { rebook: 0.12, cancel: 0.05, fill: { salon: 0.45, van: 0.55, home: 0.55 }, lead: 0.25, addon: 0.08 },
};
function value(shop, sc, full = false, s = shops[shop]) {
  const q = rates[sc];
  const rebook = full ? 0 : r(s.overdue * q.rebook * s.contrib);
  const fill = r(s.dogs * q.cancel * q.fill[shop] * (full ? 1 : newShare) * s.contrib);
  const lead = full ? 0 : r(s.missed * q.lead * show * s.newClient);
  const addon = r(s.dogs * q.addon * s.addonPrice * s.addonKeep);
  return { rebook, fill, lead, addon, existing: rebook + fill, total: rebook + fill + lead + addon };
}
const v = {};
for (const k of Object.keys(shops)) v[k] = { low: value(k, 'low'), base: value(k, 'base'), high: value(k, 'high'), full: value(k, 'base', true) };

// 低票价情形：354 位 mobile groomer 在 2023 年自报平均 $107。每站变动成本仍按 $16，新客价值同比例缩小
const van107 = { ...shops.van, ticket: 107, contrib: 107 - (shops.van.ticket - shops.van.contrib) };
van107.newClient = r(shops.van.newClient * van107.contrib / shops.van.contrib);
const v107 = { shop: van107, low: value('van', 'low', false, van107), base: value('van', 'base', false, van107), high: value('van', 'high', false, van107), full: value('van', 'base', true, van107) };

// 加购之前先看涨价：同一家店的杠杆 (KB 02 unit-economics)
const levers = {
  salon: { dog: 33461, price10: 21517, addon: 13546, price5: 10759, noshow: 5019 },
  van: { dog: 26154, price10: 14630, addon: 9000 },
};
levers.van107 = { dog: r(levers.van.dog * van107.contrib / shops.van.contrib), price10: r(levers.van.price10 * 107 / 125), addon: levers.van.addon };

// ---------- 2. Holdout 统计功效 ----------
function mde(p, nT, nC, deff) { return 2.8 * Math.sqrt(deff * p * (1 - p) * (1 / nT + 1 / nC)); }
const pilot = { shops: 100, salons: 50, vans: 50, months: 3, holdout: 0.15, base: 0.10, deff: 1.5 };
pilot.pets = (pilot.salons * shops.salon.overdue + pilot.vans * shops.van.overdue) * pilot.months;
pilot.control = r(pilot.pets * pilot.holdout); pilot.treated = pilot.pets - pilot.control;
pilot.mde = mde(pilot.base, pilot.treated, pilot.control, pilot.deff);
const oneShop = { pets: shops.salon.overdue * 3 };
oneShop.mde = mde(pilot.base, oneShop.pets * 0.85, oneShop.pets * 0.15, 1);

// ---------- 3. MoeGo 侧经济性 (年化, 第 12 个月口径) ----------
const mg = { merchants: 10000, subPerMonth: 150, gmv: 0.9e9, take: 0.0075, growthUnits: 5000, ultimateActive: 2000,
  upgradePrice: 75, cogs: 24, cogsLight: 8, fte: 7, fteCost: 190000 };
mg.valuePerMerchant = mg.subPerMonth * 12 + (mg.gmv / mg.merchants) * mg.take;
mg.pod = mg.fte * mg.fteCost;
// 留存收益只算真正使用 agent 的商家：现有 Ultimate + 升级者 + 在 Growth 用基础版的人
function moego(upg, growthActive, churnPts, gmvLift) {
  const up = mg.growthUnits * upg, light = mg.growthUnits * growthActive;
  const users = mg.ultimateActive + up + light;
  const upgrade = up * mg.upgradePrice * 12;
  const churn = users * churnPts * mg.valuePerMerchant;
  const pay = mg.gmv * gmvLift * mg.take;
  const cogs = ((mg.ultimateActive + up) * mg.cogs + light * mg.cogsLight) * 12;
  return { upg, growthActive, users, churnPts, gmvLift, upgrade, churn, pay, cogs, pod: mg.pod, net: upgrade + churn + pay - cogs - mg.pod };
}
// 商家价值下调后，salon 总价值约为原来的 56%，第一批技能净值约为原来的七成；升级率、少流失、GMV 提升取中间，按约六成下调 (判断，不是实测)
const econ = { low: moego(0.05, 0.15, 0.012, 0), base: moego(0.12, 0.30, 0.024, 0.006), high: moego(0.21, 0.45, 0.036, 0.012) };
function solve(f) { let a = 0, b = 1; for (let i = 0; i < 60; i++) { const c = (a + b) / 2; if (f(c).net > 0) b = c; else a = c; } return b; }
econ.breakevenUpg = solve(u => moego(u, 0.30, 0.024, 0.006));
econ.breakevenChurn = solve(c => moego(0.12, 0.30, c, 0.006)) * 100;
// 到 Gate 1 (约 6 个月：2 个月地基 + 3 个月 pilot + 1 个月到店观察) 的投入
const gate1 = { months: 6, people: mg.pod * 6 / 12, other: 100000 }; gate1.total = gate1.people + gate1.other;

// 召回净增要到几个点，salon 第一批技能扣掉点头时间后才值差价的 n 倍
const needPts = n => (n * shops.salon.fee + approval - v.salon.base.fill) / (shops.salon.overdue * shops.salon.contrib) * 100;
econ.combo = moego(0.35, 0.30, 0.08, 0.006); // 7 人队伍大致打平需要的组合

const usd = n => (n < 0 ? '-$' : '$') + Math.abs(r(n)).toLocaleString('en-US');
const k = n => (n < 0 ? '-$' : '$') + r(Math.abs(n) / 1000) + 'K';
const m = n => (n < 0 ? '-$' : '$') + (Math.abs(n) / 1e6).toFixed(2) + 'M';
const pt = n => (n * 100).toFixed(1);
module.exports = { show, newShare, approval, needPts, shops, rates, v, v107, levers, pilot, oneShop, mg, econ, gate1, usd, k, m, pt };
if (require.main === module) console.log(JSON.stringify({ v, v107, levers, pilot, oneShop, mg, econ, gate1 }, null, 1));
