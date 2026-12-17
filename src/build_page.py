import json, sys
days = json.load(open('/home/user/apt/days.json'))
PHASES = json.load(open('/home/user/apt/phases.json'))
nvid = sum(len(d['v']) for d in days)
nread = sum(len(d['r']) for d in days)
ndes = sum(1 for d in days if d.get('q'))
outpath = sys.argv[1] if len(sys.argv) > 1 else '/home/user/apt/site/index.html'

TEMPLATE = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TCS NQT Aptitude Sprint: 45 days, 45 minutes a day</title>
<meta name="claude:search" content="A 45-day aptitude study plan for the TCS NQT and other service-company placement tests, 45 minutes a day: numerical ability, reasoning, verbal ability, then timed mocks. Each day lists free videos and practice sets with tick boxes, and progress is kept in the browser. Like a study tracker or syllabus checklist for placement aptitude.">
<meta name="description" content="45-day TCS NQT aptitude plan, 45 minutes a day: numerical, reasoning, verbal and mocks. Free videos and practice sets.">
<style>
:root{
  --bg:#f6f5f1;--card:#ffffff;--ink:#1d2430;--soft:#5b6472;--line:#e3e1da;
  --acc:#1f6f6b;--acc2:#e7f2f1;--done:#2e7d4f;--warn:#b3261e;--tag:#6a3fb5;--tag2:#f1ebfa;
}
@media (prefers-color-scheme:dark){:root{
  --bg:#12161c;--card:#1a2029;--ink:#e8ebf0;--soft:#9aa4b2;--line:#2a323d;
  --acc:#5cc2bb;--acc2:#1d3332;--done:#6fd19a;--warn:#ff8a80;--tag:#b99af0;--tag2:#2a2240;
}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--acc)}
.wrap{max-width:860px;margin:0 auto;padding:20px 16px 80px}
h1{font-size:28px;line-height:1.2;margin:8px 0 4px;letter-spacing:-.01em}
.sub{color:var(--soft);margin:0 0 12px}
.credit{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--acc);border-radius:10px;padding:10px 12px;font-size:14px;margin:12px 0}
.tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:14px 0}
.tile{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px}
.tile b{display:block;font-size:22px}
.tile span{color:var(--soft);font-size:12px}
.bar{height:10px;background:var(--line);border-radius:99px;overflow:hidden;margin:6px 0 14px}
.bar i{display:block;height:100%;background:var(--acc);width:0;transition:width .3s}
.box{background:var(--card);border:1px solid var(--line);border-radius:10px;margin:10px 0}
.box>summary{cursor:pointer;padding:10px 12px;font-weight:600}
.box .in{padding:0 14px 12px;font-size:14px}
.box ol,.box ul{padding-left:20px;margin:6px 0}
.row{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0}
button{font:inherit;font-size:13px;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:99px;padding:6px 12px;cursor:pointer}
button.on{background:var(--acc);border-color:var(--acc);color:#fff}
input[type=date]{font:inherit;font-size:13px;padding:5px 8px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--ink)}
.ph{margin:22px 0 8px;font-size:13px;text-transform:uppercase;letter-spacing:.08em;color:var(--soft);display:flex;justify-content:space-between}
details.day{background:var(--card);border:1px solid var(--line);border-radius:10px;margin:6px 0}
details.day>summary{list-style:none;cursor:pointer;padding:10px 12px;display:flex;gap:10px;align-items:center}
details.day>summary::-webkit-details-marker{display:none}
.dn{font-weight:700;min-width:58px;color:var(--acc)}
.dt{flex:1}
.dt small{display:block;color:var(--soft);font-size:12px}
.cnt{font-size:12px;color:var(--soft);white-space:nowrap}
.tag{font-size:11px;border-radius:99px;padding:1px 8px;background:var(--tag2);color:var(--tag);white-space:nowrap}
details.day.full{opacity:.62}
details.day.full .dn{color:var(--done)}
details.day.today{outline:2px solid var(--acc)}
.sec{padding:2px 14px 10px}
.sec h4{margin:8px 0 4px;font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--soft)}
label.it{display:flex;gap:8px;align-items:flex-start;padding:4px 0}
label.it input{margin-top:4px;width:17px;height:17px;accent-color:var(--acc);flex:none}
label.it.ck a,label.it.ck span.tx{text-decoration:line-through;color:var(--soft)}
.note{background:var(--acc2);border-radius:8px;padding:8px 10px;font-size:14px;margin:8px 0 4px}
.hide-done details.day.full{display:none}
textarea{width:100%;min-height:70px;font:12px/1.4 ui-monospace,monospace;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);padding:8px}
.foot{color:var(--soft);font-size:13px;margin-top:30px;border-top:1px solid var(--line);padding-top:12px}
.warn{color:var(--warn);font-size:13px}
pre.flow{font:12px/1.35 ui-monospace,monospace;background:var(--bg);border-radius:8px;padding:8px;overflow-x:auto}
@media (max-width:560px){.tiles{grid-template-columns:repeat(2,1fr)} h1{font-size:23px}}
</style>
</head>
<body>
<div class="wrap">
<h1>TCS NQT Aptitude Sprint: 45 days</h1>
<p class="sub">45 minutes a day for about 6 and a half weeks. Surface-level aptitude that gets the job done for the TCS NQT Foundation section, and for Infosys, Wipro, Accenture, Cognizant and Capgemini tests, which ask the same core topics. %%NVID%% free videos, %%NREAD%% free practice sets and guides, %%NDES%% timed test and mock days.</p>

<div class="credit">
Built from the best free material: <a href="https://www.youtube.com/playlist?list=PLpyc33gOcbVBvdfzlSn97a1TlfysSPwm-" target="_blank" rel="noopener">CareerRide</a> (TCS NQT numerical, reasoning and verbal video series), <a href="https://www.indiabix.com/" target="_blank" rel="noopener">IndiaBix</a> (topic practice and online tests), <a href="https://prepinsta.com/tcs-nqt/" target="_blank" rel="noopener">PrepInsta</a> (TCS NQT pattern questions) and <a href="https://www.geeksforgeeks.org/" target="_blank" rel="noopener">GeeksforGeeks</a> (latest pattern). This page only links to them. All content belongs to its creators.
</div>

<div class="tiles">
  <div class="tile"><b id="sDays">0</b><span>days complete / 45</span></div>
  <div class="tile"><b id="sVid">0</b><span>videos watched / %%NVID%%</span></div>
  <div class="tile"><b id="sRead">0</b><span>practice sets done / %%NREAD%%</span></div>
  <div class="tile"><b id="sDes">0</b><span>test and mock days / %%NDES%%</span></div>
</div>
<div class="bar"><i id="bar"></i></div>

<details class="box">
<summary>How a day works (45 minutes)</summary>
<div class="in">
<pre class="flow">Watch (25-30 min at 1.5x)  >  Practice 10 questions (15 min)  >  tick the boxes</pre>
<ol>
<li><b>Why 45 minutes:</b> aptitude is learned by solving, not by watching. 30 minutes leaves no time to practice, and 1 hour is hard to keep up with DSA and projects. 45 minutes fits one method plus 10 questions.</li>
<li><b>Days 1 to 22, Numerical ability:</b> number system, percentages, profit and loss, ratio, averages, time and work, speed and distance, interest, probability, data interpretation.</li>
<li><b>Days 23 to 32, Reasoning ability:</b> series, coding-decoding, blood relations, directions, seating, syllogism, statements, visual reasoning.</li>
<li><b>Days 33 to 38, Verbal ability:</b> grammar and error spotting, sentence completion, reading passages, email writing.</li>
<li><b>Days 39 to 45, Mocks and test day:</b> timed section tests, an advanced quant and reasoning day, a full mock, weak spots, and a test-day plan.</li>
<li><b>Timed tests are built in:</b> each phase ends with a test (tagged <span class="tag">Mock</span>). Use a timer: about 1 minute per question, like the real test.</li>
<li><b>Every 7th day:</b> a light review day. Redo wrong questions, read your Formula Sheet.</li>
<li><b>Stop the video once you get the method.</b> You do not need to watch every example. The practice is what counts.</li>
<li><b>Keep one notebook</b> called Formula Sheet. Every shortcut and formula goes there. It becomes your last-week revision book.</li>
<li><b>Best start:</b> pick a Monday so review days fall on Sundays.</li>
</ol>
</div>
</details>

<details class="box">
<summary>What this plan skips on purpose</summary>
<div class="in">
<ol>
<li><b>The coding section of TCS NQT:</b> your DSA plan covers it. On day 44 you only look at a few past TCS coding questions.</li>
<li><b>Deep and rare topics:</b> logarithms, surds, stocks and shares, races and games, and heavy geometry. They rarely show up in the Foundation section, so they are left out.</li>
<li><b>Long mock series and paid test packs:</b> 1 full mock plus section tests is enough for a surface-level goal. Do more free mocks only if you have time.</li>
</ol>
<p><b>Test pattern (TCS NQT, 2026):</b> Foundation: Verbal 25 Q in 25 min, Reasoning 20 Q in 25 min, Numerical 20 Q in 25 min. Advanced: quant and reasoning about 15 Q in 25 min, then 2 coding questions in 90 min. No negative marking. You cannot go back to a section after it ends.</p>
<p><b>Interview one-liner:</b> Aptitude tests check how fast and how accurately you think under a timer, so the trick is to learn one method per topic and practice it until it is quick.</p>
</div>
</details>

<details class="box">
<summary>Is my progress public?</summary>
<div class="in">
<p>No. Your ticks are saved only in this browser on this device (localStorage). They are not saved in the GitHub repo. Anyone else who opens this page starts with zero ticks and cannot see yours.</p>
<p>Switching phone or laptop? Use <b>Backup</b> to copy a code, then <b>Restore</b> on the other device. Clearing browser data erases ticks, so take a backup now and then.</p>
</div>
</details>

<div class="row">
  <label for="start" style="font-size:13px">Start date:</label>
  <input type="date" id="start">
  <span id="startWarn" class="warn"></span>
</div>
<div class="row" id="chips"></div>
<div class="row">
  <button id="goBtn">Go to current day</button>
  <button id="hideBtn">Hide done days</button>
  <button id="backupBtn">Backup</button>
  <button id="restoreBtn">Restore</button>
  <button id="resetBtn">Reset</button>
</div>
<div id="bk" style="display:none" class="box"><div class="in" style="padding-top:12px">
  <div id="bkMsg" style="font-size:13px;margin-bottom:6px"></div>
  <textarea id="bkText"></textarea>
  <div class="row"><button id="bkApply" style="display:none">Load this backup</button><button id="bkClose">Close</button></div>
</div></div>

<div id="list"></div>

<div class="foot">
Videos are free on YouTube and belong to their creator, CareerRide. Practice: <a href="https://www.indiabix.com/" target="_blank" rel="noopener">IndiaBix</a> and <a href="https://prepinsta.com/tcs-nqt/" target="_blank" rel="noopener">PrepInsta</a>. Test pattern from <a href="https://www.geeksforgeeks.org/competitive-exam-experiences/tcs-nqt-exam-preparation-and-guide/" target="_blank" rel="noopener">GeeksforGeeks</a>. The test pattern can change, so check the official TCS NextStep notice before your test. Links checked on 17 Dec 2026.
</div>
</div>

<script>
const DATA = %%DATA%%;
const PHASES = %%PHASES%%;
const KEY = "apt45.v1";
let st = {t:{}, start:"", ph:-1, hide:false};
try { st = Object.assign(st, JSON.parse(localStorage.getItem(KEY) || "{}")); } catch(e) {}
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch(e) {} };
const esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const isDes = d => !!d.q;
const isRev = d => d.top.startsWith("Weekly review");

function items(d){
  const a = [];
  d.v.forEach((x,i)=>a.push("v"+d.n+"-"+i));
  d.r.forEach((x,i)=>a.push("r"+d.n+"-"+i));
  d.x.forEach((x,i)=>a.push("x"+d.n+"-"+i));
  return a;
}
function dateOf(n){
  if (!st.start) return null;
  const t = new Date(st.start + "T00:00:00");
  if (isNaN(t)) return null;
  t.setDate(t.getDate() + n - 1);
  return t;
}
const fmt = t => t.toLocaleDateString("en-IN", {weekday:"short", day:"numeric", month:"short"});
const vurl = v => "https://www.youtube.com/watch?v=" + encodeURIComponent(v.id) + (v.s ? "&t=" + v.s + "s" : "");

function render(){
  const L = document.getElementById("list");
  let h = "", lastPh = -1;
  DATA.forEach(d => {
    if (st.ph >= 0 && d.ph !== st.ph) return;
    if (d.ph !== lastPh){
      const ds = DATA.filter(x=>x.ph===d.ph);
      h += `<div class="ph"><span>${esc(PHASES[d.ph])}</span><span>Days ${ds[0].n} to ${ds[ds.length-1].n}</span></div>`;
      lastPh = d.ph;
    }
    const dt = dateOf(d.n);
    let body = "";
    if (d.v.length) body += `<div class="sec"><h4>Watch</h4>` + d.v.map((v,i)=>`<label class="it" data-k="v${d.n}-${i}"><input type="checkbox"><a href="${esc(vurl(v))}" target="_blank" rel="noopener">${esc(v.t)}</a></label>`).join("") + `</div>`;
    if (d.r.length) body += `<div class="sec"><h4>Practice</h4>` + d.r.map((r,i)=>`<label class="it" data-k="r${d.n}-${i}"><input type="checkbox"><a href="${esc(r.u)}" target="_blank" rel="noopener">${esc(r.t)}</a></label>`).join("") + `</div>`;
    if (d.x.length) body += `<div class="sec"><h4>Do</h4>` + d.x.map((x,i)=>`<label class="it" data-k="x${d.n}-${i}"><input type="checkbox"><span class="tx">${esc(x.t)}</span></label>`).join("") + `</div>`;
    if (d.note) body += `<div class="sec"><div class="note">${esc(d.note)}</div></div>`;
    const tag = isRev(d) ? '<span class="tag">Review</span>' : (d.q ? '<span class="tag">Mock</span>' : "");
    h += `<details class="day" id="day${d.n}" data-n="${d.n}"><summary><span class="dn">Day ${d.n}</span><span class="dt">${esc(d.top)}${dt?`<small>${fmt(dt)}</small>`:""}</span>${tag}<span class="cnt"></span></summary>${body}</details>`;
  });
  L.innerHTML = h;
  L.querySelectorAll("label.it").forEach(lab => {
    const k = lab.dataset.k, cb = lab.querySelector("input");
    cb.checked = !!st.t[k];
    cb.addEventListener("change", () => { if (cb.checked) st.t[k] = 1; else delete st.t[k]; save(); refresh(); });
  });
  document.body.classList.toggle("hide-done", !!st.hide);
  refresh();
}

function refresh(){
  let dd=0, vi=0, rd=0, ds=0;
  DATA.forEach(d => {
    const its = items(d), got = its.filter(k=>st.t[k]).length, full = its.length && got===its.length;
    if (full){ dd++; if (isDes(d)) ds++; }
    d.v.forEach((x,i)=>{ if (st.t["v"+d.n+"-"+i]) vi++; });
    d.r.forEach((x,i)=>{ if (st.t["r"+d.n+"-"+i]) rd++; });
    const el = document.getElementById("day"+d.n);
    if (el){
      el.classList.toggle("full", !!full);
      el.querySelector(".cnt").textContent = got + "/" + its.length;
      el.querySelectorAll("label.it").forEach(l => l.classList.toggle("ck", !!st.t[l.dataset.k]));
    }
  });
  document.getElementById("sDays").textContent = dd;
  document.getElementById("sVid").textContent = vi;
  document.getElementById("sRead").textContent = rd;
  document.getElementById("sDes").textContent = ds;
  document.getElementById("bar").style.width = (dd/DATA.length*100).toFixed(1) + "%";
  markToday();
}
function todayN(){
  if (!st.start) return null;
  const s = new Date(st.start + "T00:00:00"), now = new Date();
  now.setHours(0,0,0,0);
  const n = Math.round((now - s)/86400000) + 1;
  return (n>=1 && n<=DATA.length) ? n : null;
}
function markToday(){
  document.querySelectorAll("details.day.today").forEach(e=>e.classList.remove("today"));
  const n = todayN();
  if (n){ const el = document.getElementById("day"+n); if (el) el.classList.add("today"); }
}
function chips(){
  const c = document.getElementById("chips");
  const all = [["All",-1]].concat(PHASES.map((p,i)=>[p,i]));
  c.innerHTML = all.map(([p,i])=>`<button data-ph="${i}" class="${st.ph===i?"on":""}">${esc(p)}</button>`).join("");
  c.querySelectorAll("button").forEach(b => b.onclick = () => { st.ph = +b.dataset.ph; save(); chips(); render(); });
}
function startWarn(){
  const w = document.getElementById("startWarn");
  if (!st.start){ w.textContent = "Tip: start on a Monday, so review days land on Sundays."; return; }
  const t = new Date(st.start + "T00:00:00");
  w.textContent = (t.getDay() !== 1) ? "Not a Monday. That is fine, review days will just fall on other days." : "";
}

document.getElementById("start").value = st.start || "";
document.getElementById("start").addEventListener("change", e => { st.start = e.target.value; save(); startWarn(); render(); });
document.getElementById("goBtn").onclick = () => {
  let n = todayN();
  if (!n){ const d = DATA.find(d => items(d).some(k=>!st.t[k])); n = d ? d.n : DATA.length; }
  if (st.ph >= 0 && DATA[n-1].ph !== st.ph){ st.ph = -1; save(); chips(); render(); }
  const el = document.getElementById("day"+n);
  if (el){ el.open = true; el.scrollIntoView({behavior:"smooth", block:"start"}); }
};
const hb = document.getElementById("hideBtn");
const hbSync = () => { hb.classList.toggle("on", !!st.hide); hb.textContent = st.hide ? "Show done days" : "Hide done days"; };
hb.onclick = () => { st.hide = !st.hide; save(); hbSync(); document.body.classList.toggle("hide-done", st.hide); };
hbSync();
const bk = document.getElementById("bk"), bkText = document.getElementById("bkText"), bkMsg = document.getElementById("bkMsg"), bkApply = document.getElementById("bkApply");
document.getElementById("backupBtn").onclick = () => {
  bk.style.display = "block"; bkApply.style.display = "none";
  bkMsg.textContent = "Copy this code and keep it somewhere safe (notes app, WhatsApp to yourself).";
  bkText.value = btoa(unescape(encodeURIComponent(JSON.stringify({t:st.t, start:st.start}))));
  bkText.select();
};
document.getElementById("restoreBtn").onclick = () => {
  bk.style.display = "block"; bkApply.style.display = "inline-block";
  bkMsg.textContent = "Paste your backup code, then press Load. This replaces the ticks on this device.";
  bkText.value = ""; bkText.focus();
};
bkApply.onclick = () => {
  try {
    const o = JSON.parse(decodeURIComponent(escape(atob(bkText.value.trim()))));
    if (!o || typeof o.t !== "object") throw 0;
    st.t = o.t; st.start = o.start || ""; save();
    document.getElementById("start").value = st.start; startWarn(); render();
    bkMsg.textContent = "Loaded. Your ticks are back.";
  } catch(e) { bkMsg.textContent = "That code did not work. Copy the whole code and try again."; }
};
document.getElementById("bkClose").onclick = () => { bk.style.display = "none"; };
const rb = document.getElementById("resetBtn"); let armed = false;
rb.onclick = () => {
  if (!armed){ armed = true; rb.textContent = "Sure? Press again to erase all ticks"; setTimeout(()=>{ armed=false; rb.textContent="Reset"; }, 4000); return; }
  st.t = {}; save(); armed = false; rb.textContent = "Reset"; render();
};
startWarn(); chips(); render();
</script>
</body>
</html>
'''
data = [{k: v for k, v in d.items()} for d in days]
out = (TEMPLATE.replace('%%DATA%%', json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
       .replace('%%PHASES%%', json.dumps(PHASES))
       .replace('%%NVID%%', str(nvid)).replace('%%NREAD%%', str(nread)).replace('%%NDES%%', str(ndes)))
import os; os.makedirs(os.path.dirname(outpath), exist_ok=True)
open(outpath, 'w').write(out)
print('ok', len(out), nvid, nread, ndes)
