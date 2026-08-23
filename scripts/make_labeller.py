"""
Generate the offline Reddit labelling tool.

Reads data/reddit/coding_sample.jsonl and writes labelling/label.html — a single self-contained
page (data inlined, no server, no network) implementing the A0-A7 axes of reddit_codebook.md.

Design decisions that matter for coding quality, not just speed:

  * DEFAULTS ARE "NONE". Every axis starts at none/N-A/no-flags, matching the codebook's standing
    rule "when unsure between a label and none, prefer none". A coder only touches what applies, so
    the conservative choice is also the fastest one.
  * A0 GATES EVERYTHING. Marking a comment off-topic or uncodeable advances immediately and records
    it — off-topic comments are excluded from denominators, so they must be recorded, not skipped.
  * RANDOM ORDER, band hidden until after A0. The band is shown once the comment is on-topic (a
    coder legitimately needs the date for context) but not before, so the gate itself is not primed
    by "this is the bailout period".
  * AUTOSAVE to localStorage on every keystroke, PLUS an automatic file checkpoint every 10
    coded comments (dropped into the browser's download folder), plus an explicit export.
    The checkpoint exists because localStorage is not durable: it dies with the browser
    profile, a cleared cache, or the machine. That is not hypothetical — an OS reinstall on
    2026-08-18 destroyed an in-progress coding session that had never been exported.
    Losing hours of labels to a closed tab, a cleared cache or a dead disk is unrecoverable
    work, so the tool no longer relies on the coder remembering to press Export.

Run: python scripts/make_labeller.py
Then open labelling/label.html in a browser.
"""

import json
import os

IN_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "reddit", "coding_sample.jsonl")
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "labelling")
OUT_PATH = os.path.join(OUT_DIR, "label.html")

HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>JLR Reddit Coding — %(n)d comments</title>
<style>
  :root {
    --bg:#f7f7f5; --panel:#fff; --ink:#1a1a18; --muted:#6b6b66; --line:#e0e0dc;
    --accent:#2f6f4f; --accent-ink:#fff; --warn:#a33; --pilot:#8a5a00; --pilot-bg:#fdf3e0;
  }
  @media (prefers-color-scheme: dark) {
    :root:not([data-theme="light"]) {
      --bg:#16171a; --panel:#1e2024; --ink:#e8e8e4; --muted:#9a9a94; --line:#33353b;
      --accent:#4a9c72; --accent-ink:#0d0f10; --warn:#e07070; --pilot:#e0b062; --pilot-bg:#2a2317;
    }
  }
  * { box-sizing:border-box; }
  body { margin:0; background:var(--bg); color:var(--ink);
         font:15px/1.55 ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif; }
  header { position:sticky; top:0; z-index:10; background:var(--panel);
           border-bottom:1px solid var(--line); padding:10px 16px;
           display:flex; gap:14px; align-items:center; flex-wrap:wrap; }
  .bar { flex:1; min-width:180px; height:8px; background:var(--line); border-radius:4px; overflow:hidden; }
  .bar i { display:block; height:100%%; background:var(--accent); width:0; transition:width .2s; }
  .wrap { max-width:940px; margin:0 auto; padding:18px 16px 120px; }
  .card { background:var(--panel); border:1px solid var(--line); border-radius:10px;
          padding:16px 18px; margin-bottom:14px; }
  .meta { color:var(--muted); font-size:13px; display:flex; gap:14px; flex-wrap:wrap; align-items:center; }
  .thread { font-size:13px; color:var(--muted); margin:6px 0 12px; }
  .body { font-size:17px; line-height:1.65; white-space:pre-wrap; word-wrap:break-word; }
  h3 { font-size:13px; text-transform:uppercase; letter-spacing:.06em; color:var(--muted);
       margin:0 0 8px; font-weight:600; }
  .axis { margin-bottom:16px; padding-bottom:14px; border-bottom:1px dashed var(--line); }
  .axis:last-child { border-bottom:0; margin-bottom:0; padding-bottom:0; }
  .opts { display:flex; gap:7px; flex-wrap:wrap; }
  button.opt { font:inherit; font-size:14px; padding:7px 12px; border-radius:7px; cursor:pointer;
               border:1px solid var(--line); background:transparent; color:var(--ink); }
  button.opt:hover { border-color:var(--accent); }
  button.opt[aria-pressed="true"] { background:var(--accent); color:var(--accent-ink);
                                    border-color:var(--accent); font-weight:600; }
  .nav { position:fixed; bottom:0; left:0; right:0; background:var(--panel);
         border-top:1px solid var(--line); padding:10px 16px; display:flex; gap:10px;
         justify-content:center; align-items:center; flex-wrap:wrap; }
  .nav button { font:inherit; font-size:15px; padding:9px 20px; border-radius:8px; cursor:pointer;
                border:1px solid var(--line); background:transparent; color:var(--ink); }
  .primary { background:var(--accent)!important; color:var(--accent-ink)!important;
             border-color:var(--accent)!important; font-weight:600; }
  .pilot { background:var(--pilot-bg); color:var(--pilot); border:1px solid var(--pilot);
           padding:2px 8px; border-radius:99px; font-size:12px; font-weight:600; }
  .hint { color:var(--muted); font-size:12.5px; margin-top:6px; }
  a { color:var(--accent); }
  .done { text-align:center; padding:60px 20px; }
  kbd { background:var(--bg); border:1px solid var(--line); border-radius:4px;
        padding:1px 5px; font-size:12px; font-family:ui-monospace,monospace; }
</style>
</head>
<body>
<header>
  <strong>JLR coding</strong>
  <span id="pos" class="meta"></span>
  <div class="bar"><i id="prog"></i></div>
  <span id="saved" class="meta"></span>
  <span id="backup" class="meta"></span>
  <button onclick="exportJSON()" class="opt">Export</button>
</header>

<div class="wrap" id="app"></div>

<div class="nav">
  <button onclick="go(-1)">&larr; Back</button>
  <button onclick="go(1)" class="primary">Save &amp; next &nbsp;<kbd>Enter</kbd></button>
  <span class="meta" id="counts"></span>
</div>

<script>
const DATA = %(data)s;
const KEY = "jlr-coding-v1";
let labels = JSON.parse(localStorage.getItem(KEY) || "{}");
let i = Math.min(parseInt(localStorage.getItem(KEY+"-pos")||"0"), DATA.length-1);

const A1 = [["cyber-failure","Cyber / IT failure"],["economic-jobs-supplychain","Economic / jobs / supply chain"],
            ["national-cyber-resilience","National cyber resilience"],["political-bailout","Bailout politics"],
            ["other-ontopic","Other on-topic"]];
const SENT = [["-2","−2 strongly neg"],["-1","−1 mildly neg"],["0","0 neutral"],
              ["1","+1 mildly pos"],["2","+2 strongly pos"],["NA","N/A"]];
const A4 = [["blame-JLR-security","JLR security"],["blame-JLR-mgmt","JLR management"],
            ["blame-attackers","Attackers"],["blame-government","Government"],
            ["blame-supplychain/other","Supplier / other"]];
const A5 = [["sympathy-workers","Workers"],["sympathy-JLR","JLR the company"],
            ["sympathy-suppliers-firms","Supplier firms"]];
const A6 = [["pro-support","Pro support"],["anti-support","Anti support"],["none","None"]];
const A6SUB = [["corporate-welfare-foreign-owned","Corporate welfare / foreign-owned"],
               ["protect-jobs-manufacturing","Protect jobs / manufacturing"]];
const A7 = [["praise-JLR-comms","Praise JLR comms"],["national-cyber-issue","National cyber issue"],
            ["data-scope-unsupported","Data-scope unsupported"],["ransom-speculation","Ransom speculation"],
            ["job-loss-fear","Job-loss fear"],["attacker-identity","Attacker identity"],
            ["false-claim-candidate","False-claim candidate"]];

function blank() {
  return { a0:null, a1:null, a2:"NA", a3:"NA", a4:[], a5:[], a6:"none", a6sub:[], a7:[], note:"" };
}
function cur() {
  const id = DATA[i].id;
  if (!labels[id]) labels[id] = blank();
  return labels[id];
}
const CKPT = 10;   // write a real file to disk every CKPT coded comments
function codedCount() { return DATA.filter(c => labels[c.id] && labels[c.id].a0).length; }
function save() {
  localStorage.setItem(KEY, JSON.stringify(labels));
  localStorage.setItem(KEY+"-pos", i);
  const d = new Date();
  document.getElementById("saved").textContent =
    "saved " + d.toTimeString().slice(0,5);
  // localStorage dies with the browser profile, the OS, or a cleared cache. Every CKPT
  // comments, push a real file into Downloads so a machine loss costs at most CKPT comments.
  const n = codedCount();
  const last = parseInt(localStorage.getItem(KEY+"-ckpt") || "0");
  if (n >= last + CKPT) { exportJSON(n); localStorage.setItem(KEY+"-ckpt", n); }
  renderBackupStatus();
}
function renderBackupStatus() {
  const el = document.getElementById("backup"); if (!el) return;
  const n = codedCount(), last = parseInt(localStorage.getItem(KEY+"-ckpt") || "0");
  const behind = n - last;
  el.textContent = last ? ("file backup @ " + last + (behind ? " (+" + behind + " unsaved)" : "")) 
                        : (n ? "NO FILE BACKUP YET (" + n + " coded)" : "");
  el.style.color = behind >= CKPT || (!last && n) ? "#c00" : "";
  el.style.fontWeight = behind >= CKPT || (!last && n) ? "700" : "";
}
function setSingle(axis, v) { cur()[axis] = v; save(); render(); }
function toggle(axis, v) {
  const a = cur()[axis]; const k = a.indexOf(v);
  if (k >= 0) a.splice(k,1); else a.push(v);
  save(); render();
}
function opts(axis, list, multi) {
  const val = cur()[axis];
  return list.map(([v,label]) => {
    const on = multi ? val.includes(v) : val === v;
    const fn = multi ? `toggle('${axis}','${v}')` : `setSingle('${axis}','${v}')`;
    return `<button class="opt" aria-pressed="${on}" onclick="${fn}">${label}</button>`;
  }).join("");
}
function axis(id, title, inner, hint) {
  return `<div class="axis"><h3>${id} — ${title}</h3><div class="opts">${inner}</div>`
       + (hint ? `<div class="hint">${hint}</div>` : ``) + `</div>`;
}

function render() {
  if (i >= DATA.length) { finish(); return; }
  const c = DATA[i], L = cur();
  const coded = Object.values(labels).filter(x => x.a0).length;
  document.getElementById("pos").textContent = `${i+1} / ${DATA.length}`;
  document.getElementById("prog").style.width = (100*coded/DATA.length) + "%%";
  document.getElementById("counts").textContent = `${coded} coded`;

  const gate = axis("A0", "On-topic gate",
    opts("a0", [["ontopic","On-topic"],["OFFTOPIC","Off-topic"],["UNCODEABLE","Uncodeable"]], false),
    "Is this about the JLR incident or its consequences? Off-topic and uncodeable are recorded, not skipped — they define the denominator.");

  let rest = "";
  if (L.a0 === "ontopic") {
    rest = axis("A1","Primary frame (pick the one dominant)", opts("a1",A1,false))
         + axis("A2","Sentiment toward JLR", opts("a2",SENT,false))
         + axis("A3","Sentiment toward UK government response", opts("a3",SENT,false),
                "N/A if the government is not evaluated.")
         + axis("A4","Blame target(s) — multi", opts("a4",A4,true))
         + axis("A5","Sympathy target(s) — multi", opts("a5",A5,true))
         + axis("A6","Bailout stance", opts("a6",A6,false)
                + (L.a6 !== "none" ? `<div style="width:100%%;height:8px"></div>` + opts("a6sub",A6SUB,true) : ""),
                "Sub-frames appear once a stance is set.")
         + axis("A7","Content flags — multi", opts("a7",A7,true))
         + `<div class="axis"><h3>Note (optional)</h3>
            <input style="width:100%%;padding:8px;border:1px solid var(--line);border-radius:7px;
            background:transparent;color:var(--ink);font:inherit" value="${(L.note||"").replace(/"/g,"&quot;")}"
            oninput="cur().note=this.value;save()" placeholder="Only if something needs flagging for adjudication"></div>`;
  }

  const bandInfo = L.a0 === "ontopic"
    ? `<span>band <strong>${c.band}</strong></span><span>${c.created_iso.slice(0,10)}</span>` : "";

  document.getElementById("app").innerHTML = `
    <div class="card">
      <div class="meta">
        <span>r/${c.subreddit}</span><span>score ${c.score}</span>${bandInfo}
        ${c.pilot ? '<span class="pilot">PILOT</span>' : ''}
        <a href="${c.permalink}" target="_blank" rel="noopener">context ↗</a>
      </div>
      <div class="thread">in: ${(c.thread_title||"(unknown thread)").replace(/</g,"&lt;")}</div>
      <div class="body">${(c.body||"").replace(/</g,"&lt;")}</div>
    </div>
    <div class="card">${gate}${rest}</div>`;
}

function go(d) {
  if (d > 0 && !cur().a0) { alert("Set A0 first — every comment needs a gate decision."); return; }
  i = Math.max(0, i + d); save();
  window.scrollTo(0,0); render();
}
function finish() {
  document.getElementById("app").innerHTML = `<div class="card done">
    <h2>All ${DATA.length} comments coded.</h2>
    <p>Export now — the labels live in this browser only until you do.</p>
    <button class="opt primary" onclick="exportJSON()">Export labels</button></div>`;
}
function exportJSON(ckpt) {
  const rows = DATA.map(c => Object.assign({}, {
      id:c.id, subreddit:c.subreddit, band:c.band, created_utc:c.created_utc,
      score:c.score, link_id:c.link_id, coding_order:c.coding_order, pilot:c.pilot
    }, labels[c.id] || blank()));
  const blob = new Blob([JSON.stringify({
      generated_at: new Date().toISOString(),
      codebook: "taxonomies/reddit_codebook.md",
      instrument: "taxonomies/jlr_claims.md (FROZEN v1.0, 2026-08-13)",
      coder: "", labels: rows
    }, null, 2)], {type:"application/json"});
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "jlr_labels_" + new Date().toISOString().slice(0,10)
             + (ckpt ? "_ckpt" + String(ckpt).padStart(3,"0") : "_FINAL") + ".json";
  a.click();
  if (!ckpt) localStorage.setItem(KEY+"-ckpt", codedCount());
  renderBackupStatus();
}
document.addEventListener("keydown", e => {
  if (e.target.tagName === "INPUT") return;
  if (e.key === "Enter") { e.preventDefault(); go(1); }
  if (e.key === "1") setSingle("a0","ontopic");
  if (e.key === "0") { setSingle("a0","OFFTOPIC"); go(1); }
  if (e.key === "u") { setSingle("a0","UNCODEABLE"); go(1); }
});
window.addEventListener("beforeunload", save);
render();
renderBackupStatus();
</script>
</body>
</html>
"""


def main():
    with open(IN_PATH, encoding="utf-8") as f:
        rows = [json.loads(line) for line in f if line.strip()]
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(HTML % {"n": len(rows), "data": json.dumps(rows, ensure_ascii=False)})
    print(f"wrote {OUT_PATH} ({len(rows)} comments, {os.path.getsize(OUT_PATH)/1024:.0f} KB)")
    print("open it in a browser to start coding")


if __name__ == "__main__":
    main()
