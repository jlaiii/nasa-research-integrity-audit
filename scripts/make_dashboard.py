#!/usr/bin/env python3
"""
make_dashboard.py — build the plain-language, mobile-first front page (index.html) for ANY
investigation from its findings register. Subject-agnostic: wording comes from dashboard.json.

Inputs
  reports/findings.json     the register of record. Required per finding: id, status, confidence,
                            title, description, source_url. Recommended: plain_title, plain_meaning,
                            alternative_explanations, reproduction, team.
  dashboard.json            per-project wording: title, headline, lede, verdict, tiles, sections,
                            teams, files, glossary, repo, optional flow_svg. Run --init for a starter.
  reports/source-index.csv  optional; only its row count is shown.

Output
  index.html                self-contained (inline CSS/JS/data), no external assets, no tracking.
                            Renders from file://, from a private-repo clone, and on GitHub Pages.

Design rules
  * mobile-first, single column, tested at 390 px; two columns of cards from 760 px up
  * no emoji: each status has a CSS-drawn SHAPE plus its word, so colour is never the only cue
  * dark-mode aware, keyboard-reachable buttons, aria labels on the controls

Usage
  python3 scripts/make_dashboard.py                  # reads ./dashboard.json
  python3 scripts/make_dashboard.py --config x.json --out index.html
  python3 scripts/make_dashboard.py --init           # write a starter dashboard.json and exit
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT / "reports" / "findings.json"
SRC = ROOT / "reports" / "source-index.csv"
OUT = ROOT / "index.html"

# Plain-language labels for the five statuses. The shape is drawn by CSS.
STATUS = {
    "CONFIRMED":      {"shape": "dot",   "cls": "s-confirmed", "label": "CONFIRMED",      "short": "We checked it and it holds up"},
    "SUPPORTED":      {"shape": "tri",   "cls": "s-supported", "label": "SUPPORTED",      "short": "Several clues agree, some doubt remains"},
    "UNRESOLVED":     {"shape": "ring",  "cls": "s-unresolved", "label": "UNRESOLVED",    "short": "Something is odd, cause unknown"},
    "DISPROVEN":      {"shape": "cross", "cls": "s-disproven", "label": "DISPROVEN",      "short": "The suspicion was wrong or explained"},
    "NO ISSUE FOUND": {"shape": "check", "cls": "s-clean",     "label": "NO ISSUE FOUND", "short": "We looked and found nothing wrong"},
}

SECTIONS: dict = {}     # from dashboard.json: {"PUB": {"label": ..., "short": ...}}
TEAM_LABEL: dict = {}   # from dashboard.json: {"A": "Team A · papers"}

GLOSSARY: list = []   # from dashboard.json: [[term, definition], ...]

# A glossary that fits almost any investigation; used when dashboard.json supplies none.
DEFAULT_GLOSSARY = [
    ("DOI", "A permanent ID for a paper or dataset. It resolves to the same page forever."),
    ("Retraction", "The publisher withdraws a published paper. It stays online, marked 'Retracted'."),
    ("Record", "The entry in a database: title, authors, date, links. We grade the record and say what we did not read."),
    ("Checksum (SHA256)", "A fingerprint of a file. Same checksum means same bytes."),
    ("Provenance", "The paper trail: which instrument, which time, which processing, which file."),
    ("Wayback Machine", "The Internet Archive's saved snapshots of web pages, used to compare old and current versions."),
    ("Lead vs finding", "A lead is a computer flag. A finding needs a human check of the artifact and a stated alternative explanation."),
]

# Default how-to steps and the default list of file cards (both overridable in dashboard.json).
HOWTO = [
    "<b>Every finding has a coloured badge.</b> The badge tells you what we concluded. Each badge has its own shape as well as its own word, so colour is never the only clue.",
    "<b>Read the bold line first.</b> That is the finding in everyday words. The grey line under it says why it matters.",
    "<b>Want the proof?</b> Tap <em>Official wording, evidence and how to re-run</em> on any card for the formal statement, the alternative explanation we tested, the command that reproduces the check, and a link straight to the source.",
]

DEFAULT_FILES = [
    ("report.md", "The full report", "Scope, counts, findings, limits, how to re-run"),
    ("PLAIN_SUMMARY.md", "The one-page summary", "The same story in print, no jargon"),
    ("reports/findings.json", "The findings register", "Machine-readable, schema-tested"),
    ("SOURCES.md", "Sources", "Every primary source with a date and a verification status"),
    ("METHODOLOGY.md", "Methodology", "How sampling, grading and reaching verdicts work"),
    ("CHANGELOG.md", "What changed after re-checking", "Findings that were downgraded or refuted, and why"),
]

CSS = """
:root{
  --bg:#f6f7f9; --card:#ffffff; --ink:#141a22; --muted:#5a6572; --line:#e2e6ec;
  --accent:#123a6b; --accent-ink:#ffffff;
  --confirmed:#0a7d4f; --supported:#0b6e85; --unresolved:#a86500; --disproven:#6b7280; --clean:#1f5fbf;
  --shadow:0 1px 2px rgba(16,24,40,.06),0 1px 3px rgba(16,24,40,.04);
}
@media (prefers-color-scheme: dark){
  :root{ --bg:#0f141b; --card:#161d27; --ink:#e8edf3; --muted:#9aa7b6; --line:#26303d; --accent:#7db3ff; --accent-ink:#0b1016;
         --shadow:0 1px 2px rgba(0,0,0,.4); }
  :root{ --confirmed:#44c08a; --supported:#5fc4dc; --unresolved:#e0a23a; --disproven:#9aa7b6; --clean:#7db3ff; }
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
a{color:var(--accent)}
.wrap{max-width:980px;margin:0 auto;padding:0 14px}
header.bar{position:static;z-index:10;background:var(--bg);border-bottom:1px solid var(--line)}
@media(min-width:640px){header.bar{position:sticky;top:0}}
section[id],div[id]{scroll-margin-top:64px}
.bar .wrap{display:flex;align-items:center;gap:10px;min-height:52px;padding-top:6px;padding-bottom:6px;flex-wrap:wrap}
.brand{font-weight:700;font-size:15px;letter-spacing:.01em;text-decoration:none;color:var(--ink)}
.brand small{display:block;font-weight:500;font-size:11.5px;color:var(--muted);letter-spacing:.02em}
nav.jump{margin-left:auto;display:flex;gap:6px;flex-wrap:wrap}
nav.jump a{font-size:12.5px;text-decoration:none;color:var(--muted);border:1px solid var(--line);border-radius:999px;padding:4px 9px;background:var(--card)}
nav.jump a:hover{color:var(--ink);border-color:var(--muted)}
.hero{padding:22px 0 6px}
.kicker{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:0 0 8px}
h1{font-size:clamp(24px,6vw,38px);line-height:1.12;margin:0 0 10px;letter-spacing:-.02em}
.lede{font-size:clamp(16px,3.6vw,19px);color:var(--muted);margin:0 0 16px;max-width:62ch}
.verdict{border-left:4px solid var(--confirmed);background:var(--card);border-radius:10px;padding:12px 14px;box-shadow:var(--shadow);margin:0 0 16px}
.verdict b{font-size:17px}
.verdict p{margin:4px 0 0;color:var(--muted);font-size:14.5px}
.tiles{display:grid;grid-template-columns:repeat(2,1fr);gap:10px;margin:0 0 18px}
@media(min-width:640px){.tiles{grid-template-columns:repeat(4,1fr)}}
.tile{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px;box-shadow:var(--shadow)}
.tile .n{font-size:26px;font-weight:800;letter-spacing:-.02em;line-height:1}
.tile .l{font-size:12.5px;color:var(--muted);margin-top:4px}
h2{font-size:clamp(19px,4.4vw,24px);letter-spacing:-.01em;margin:26px 0 8px}
h3{font-size:16px;margin:18px 0 6px}
p.note{color:var(--muted);font-size:14px;margin:0 0 12px;max-width:70ch}
.howto{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:4px 14px 10px;box-shadow:var(--shadow)}
.howto ol{margin:8px 0 0;padding-left:20px}
.howto li{margin:6px 0;font-size:14.5px;color:var(--muted)}
.howto li b{color:var(--ink)}
.legend{display:grid;grid-template-columns:1fr;gap:8px;margin:10px 0 4px}
@media(min-width:700px){.legend{grid-template-columns:1fr 1fr}}
.leg{display:flex;gap:10px;align-items:flex-start;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 12px}
.leg .txt{font-size:13.5px;color:var(--muted)}
.leg .txt b{color:var(--ink);display:block;font-size:13.5px;letter-spacing:.02em}
/* status markers: shape + word, never colour alone */
.pill{display:inline-flex;align-items:center;gap:6px;font-size:11.5px;font-weight:700;letter-spacing:.04em;padding:3px 8px 3px 7px;border-radius:999px;border:1px solid currentColor;white-space:nowrap}
.mark{display:inline-block;flex:0 0 auto;width:10px;height:10px;position:relative}
.m-dot{border-radius:50%;background:currentColor}
.m-ring{border-radius:50%;border:2px solid currentColor}
.m-tri{width:0;height:0;border-left:5.5px solid transparent;border-right:5.5px solid transparent;border-bottom:9.5px solid currentColor;background:none}
.m-cross::before,.m-cross::after{content:"";position:absolute;left:1px;top:4px;width:9px;height:2px;background:currentColor}
.m-cross::before{transform:rotate(45deg)}.m-cross::after{transform:rotate(-45deg)}
.m-check::before{content:"";position:absolute;left:2px;top:1px;width:4px;height:7px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(40deg)}
.s-confirmed{color:var(--confirmed)}.s-supported{color:var(--supported)}.s-unresolved{color:var(--unresolved)}.s-disproven{color:var(--disproven)}.s-clean{color:var(--clean)}
.controls{position:static;background:var(--bg);padding:10px 0 8px;border-bottom:1px solid var(--line)}
@media(min-width:640px){.controls{position:sticky;top:52px;z-index:9}}
.chips{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:8px}
.chip{font:inherit;font-size:13px;padding:6px 10px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}
.chip[aria-pressed="true"]{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
.chip .c{opacity:.65;margin-left:4px;font-variant-numeric:tabular-nums}
.search{display:flex;gap:8px;align-items:center}
.search input{flex:1;font:inherit;font-size:15px;padding:9px 11px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--ink)}
.count{font-size:12.5px;color:var(--muted);white-space:nowrap}
main{padding-bottom:28px}
.cards{display:grid;grid-template-columns:1fr;gap:10px;margin-top:12px}
@media(min-width:760px){.cards{grid-template-columns:1fr 1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 13px 10px;box-shadow:var(--shadow);display:flex;flex-direction:column;gap:8px}
.card .top{display:flex;align-items:center;gap:8px;justify-content:space-between;flex-wrap:wrap}
.card .id{font:600 11.5px/1 ui-monospace,SFMono-Regular,Menlo,monospace;color:var(--muted);letter-spacing:.03em}
.card h4{margin:0;font-size:16.5px;line-height:1.3;letter-spacing:-.005em}
.card .means{margin:0;font-size:14px;color:var(--muted)}
.card details{margin-top:2px;border-top:1px dashed var(--line);padding-top:8px}
.card summary{cursor:pointer;font-size:12.5px;color:var(--accent);font-weight:600;list-style:none}
.card summary::-webkit-details-marker{display:none}
.card summary::after{content:" +";font-weight:700}
.card details[open] summary::after{content:" –"}
.card .meta{display:flex;gap:10px;flex-wrap:wrap;font-size:12px;color:var(--muted);margin-top:6px}
.conf{display:inline-flex;gap:3px;align-items:center}
.conf i{display:inline-block;width:7px;height:7px;border-radius:2px;background:var(--line)}
.conf i.on{background:var(--muted)}
.card .full{font-size:13.5px;color:var(--muted);margin:6px 0 0}
.card .src{font-size:12.5px;word-break:break-all}
footer{border-top:1px solid var(--line);margin-top:26px;padding:16px 0 30px;color:var(--muted);font-size:13px}
table.gloss{width:100%;border-collapse:collapse;font-size:13.5px}
table.gloss th,table.gloss td{text-align:left;padding:7px 8px;border-bottom:1px solid var(--line);vertical-align:top}
table.gloss th{width:32%;font-weight:600;color:var(--ink);white-space:nowrap}
@media(max-width:420px){table.gloss th{white-space:normal}}
.empty{padding:18px;border:1px dashed var(--line);border-radius:12px;color:var(--muted)}
.flow{width:100%;height:auto;margin:8px 0 4px}
.links{display:grid;grid-template-columns:1fr;gap:8px}
@media(min-width:700px){.links{grid-template-columns:1fr 1fr}}
.linkcard{display:block;text-decoration:none;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:11px 12px}
.linkcard b{color:var(--ink);font-size:14.5px}
.linkcard span{display:block;color:var(--muted);font-size:13px;margin-top:2px}
"""

JS = r"""
const DATA = JSON.parse(document.getElementById('findings').textContent);
const STATUS = DATA.statusMeta, SECTIONS = DATA.sections, TEAM = DATA.teamLabel;
let fStatus = 'ALL', fSect = 'ALL', q = '';
const $ = (s,r=document)=>r.querySelector(s);
const esc = s => String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const confDots = c => { const n = c==='HIGH'?3:c==='MEDIUM'?2:1;
  return '<span class="conf" title="confidence: '+esc(c)+'">' + [1,2,3].map(i=>'<i class="'+(i<=n?'on':'')+'"></i>').join('') + '</span>'; };

function chip(label, value, count, group){
  const on = (group==='status'?fStatus:fSect)===value;
  return '<button class="chip" data-group="'+group+'" data-value="'+esc(value)+'" aria-pressed="'+on+'">'+esc(label)+(count!==undefined?'<span class="c">'+count+'</span>':'')+'</button>';
}

function render(){
  const list = DATA.findings.filter(f=>{
    if (fStatus!=='ALL' && f.status!==fStatus) return false;
    if (fSect!=='ALL' && f.section!==fSect) return false;
    if (q){ const hay=(f.id+' '+f.title+' '+f.plain_title+' '+f.plain_meaning+' '+f.team).toLowerCase(); if(!hay.includes(q)) return false; }
    return true;
  });
  const st = {}; DATA.findings.forEach(f=>st[f.status]=(st[f.status]||0)+1);
  const sc = {}; DATA.findings.forEach(f=>sc[f.section]=(sc[f.section]||0)+1);
  $('#chips').innerHTML =
    chip('All','ALL',DATA.findings.length,'status') +
    Object.keys(STATUS).map(k=>chip(k,k,st[k]||0,'status')).join('') +
    '<span style="width:100%;height:0"></span>' +
    chip('Every area','ALL',undefined,'section') +
    Object.keys(SECTIONS).map(k=>chip(SECTIONS[k].label,k,sc[k]||0,'section')).join('');
  $('#count').textContent = list.length + ' of ' + DATA.findings.length;
  $('#cards').innerHTML = list.length ? list.map(f=>{
    const m = STATUS[f.status];
    return '<article class="card">'+
      '<div class="top"><span class="id">'+esc(f.id)+'</span>'+
      '<span class="pill '+m.cls+'"><span class="mark m-'+m.shape+'"></span>'+esc(m.label)+'</span></div>'+
      '<h4>'+esc(f.plain_title || f.title)+'</h4>'+
      '<p class="means">'+esc(f.plain_meaning || f.description)+'</p>'+
      '<div class="meta"><span>'+esc(SECTIONS[f.section]?SECTIONS[f.section].label:'')+'</span><span>'+esc(TEAM[f.team]||f.team)+'</span>'+
      '<span>'+confDots(f.confidence)+' '+esc(f.confidence)+' confidence</span></div>'+
      '<details><summary>Official wording, evidence and how to re-run</summary>'+
      '<p class="full"><b>'+esc(f.title)+'</b></p>'+
      '<p class="full">'+esc(f.description)+'</p>'+
      '<p class="full"><b>Checked against:</b> '+esc((f.alternative_explanations||[]).join(' · ')||'—')+'</p>'+
      '<p class="full"><b>Reproduce:</b> <code>'+esc(f.reproduction||'—')+'</code></p>'+
      '<p class="src"><a href="'+esc(f.source_url)+'" rel="nofollow noopener">'+esc(f.source_url)+'</a></p>'+
      '</details></article>';
  }).join('') : '<div class="empty">Nothing matches that filter. Clear the search or choose “All”.</div>';
  document.querySelectorAll('.chip').forEach(b=>b.onclick=()=>{
    if (b.dataset.group==='status') fStatus=b.dataset.value; else fSect=b.dataset.value; render();
  });
  document.getElementById('results').scrollIntoView({behavior:'smooth',block:'start'});
}

$('#q').addEventListener('input', e=>{ q=e.target.value.trim().toLowerCase(); render(); });
render();
"""

HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{page_title}</title>
<meta name="description" content="{meta_desc}">
<style>{css}</style>
</head>
<body>
<header class="bar"><div class="wrap">
  <a class="brand" href="#top">{brand}<small>{brand_sub}</small></a>
  <nav class="jump">
    <a href="#answer">Short answer</a>
    <a href="#howto">How to read</a>
    <a href="#results">Findings</a>
    <a href="#files">Files</a>
  </nav>
</div></header>

<div class="wrap" id="top">
  <section class="hero">
    <p class="kicker">{kicker}</p>
    <h1>{headline}</h1>
    <p class="lede">{lede}</p>
    <div class="verdict" id="answer">
      <b>{verdict_title}</b>
      {verdict_html}
    </div>
    <div class="tiles">
{tiles}
    </div>
  </section>

  <section id="howto">
    <h2>How to read this page</h2>
    <div class="howto">
      <ol>
{howto}
      </ol>
    </div>
    <h3>The five badges</h3>
    <div class="legend">{legend}</div>
  </section>

  <section id="results">
    <h2>All {n_findings} findings</h2>
    <p class="note">{results_note}</p>
    <div class="controls">
      <div class="chips" id="chips"></div>
      <div class="search">
        <input id="q" type="search" placeholder="Search findings" aria-label="Search findings">
        <span class="count" id="count"></span>
      </div>
    </div>
    <div class="cards" id="cards"></div>
  </section>

  <section>
    <h2>How the work was done</h2>
    <p class="note">{method_note}</p>
    {flow}
  </section>

  <section id="files">
    <h2>Where everything lives</h2>
    <div class="links">{files}</div>
  </section>

  <section>
    <h2>Words you might not know</h2>
    <table class="gloss"><tbody>
    {glossary}
    </tbody></table>
  </section>
</div>

<footer><div class="wrap">{footer}</div></footer>

<script id="findings" type="application/json">{data}</script>
<script>{js}</script>
</body>
</html>
"""


def section_of(finding: dict) -> str:
    """Section code: explicit field, else the middle token of the id (NASA-PUB-001 -> PUB)."""
    if finding.get("section"):
        return str(finding["section"])
    parts = finding.get("id", "").split("-")
    return parts[1] if len(parts) > 2 else "MAIN"


DEFAULT_FLOW = """<svg class="flow" viewBox="0 0 920 130" role="img" aria-label="Diagram: specialist teams feed a shared register, an independent re-check tests it, the result is this report">
      <defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#8b98a8"/></marker></defs>
      <g font-family="system-ui,sans-serif" font-size="13" fill="#1c2733">
        <rect x="8" y="40" width="200" height="50" rx="9" fill="#eef2f7" stroke="#c9d3df"/><text x="22" y="62">Specialist teams</text><text x="22" y="79" font-size="11">one area each, working at once</text>
        <path d="M212,65 L252,65" stroke="#8b98a8" stroke-width="2" marker-end="url(#a)"/>
        <rect x="258" y="40" width="196" height="50" rx="9" fill="#e8f1ff" stroke="#9dbde8"/><text x="272" y="62" font-weight="700">Shared register</text><text x="272" y="79" font-size="11">{n_findings} findings, each sourced</text>
        <path d="M458,65 L498,65" stroke="#8b98a8" stroke-width="2" marker-end="url(#a)"/>
        <rect x="504" y="40" width="180" height="50" rx="9" fill="#fff5e6" stroke="#e2c08d"/><text x="518" y="62" font-weight="700">Independent re-check</text><text x="518" y="79" font-size="11">tries to break it</text>
        <path d="M688,65 L728,65" stroke="#8b98a8" stroke-width="2" marker-end="url(#a)"/>
        <rect x="734" y="40" width="178" height="50" rx="9" fill="#e9f7f0" stroke="#8fc9ac"/><text x="748" y="62" font-weight="700">This page</text><text x="748" y="79" font-size="11">and the full report</text>
      </g>
    </svg>"""


def main() -> None:
    ap = argparse.ArgumentParser(description="build the plain-language index.html from the findings register")
    ap.add_argument("--root", help="project folder (default: the folder containing scripts/)")
    ap.add_argument("--config", help="dashboard.json path (default: ROOT/dashboard.json)")
    ap.add_argument("--out", help="output html (default: ROOT/index.html)")
    ap.add_argument("--init", action="store_true", help="write a starter dashboard.json and exit")
    args = ap.parse_args()

    global ROOT
    if args.root:
        ROOT = Path(args.root).resolve()
    reg = json.loads((ROOT / "reports" / "findings.json").read_text())
    cfg_path = Path(args.config) if args.config else ROOT / "dashboard.json"
    out_path = Path(args.out) if args.out else ROOT / "index.html"
    cfg = json.loads(cfg_path.read_text()) if cfg_path.exists() else {}
    if not cfg:
        print(f"note: no config at {cfg_path} — using derived defaults (run --init to write one)")

    if args.init:
        starter = {
            "title": cfg.get("title", "Research investigation"),
            "headline": cfg.get("headline", "We checked the public record. Here is what held up."),
            "lede": cfg.get("lede", "Plain-language front page: every finding graded and linked to its evidence."),
            "verdict_title": "The short answer",
            "verdict_html": "<p>ONE OR TWO SENTENCES IN PLAIN WORDS.</p>",
            "tiles": cfg.get("tiles", []),
            "sections": cfg.get("sections", {}),
            "teams": cfg.get("teams", {}),
            "glossary": cfg.get("glossary", []),
            "repo": cfg.get("repo", "https://github.com/USER/REPO"),
            "updated": cfg.get("updated", datetime.now(timezone.utc).strftime("%-d %B %Y")),
        }
        cfg_path.write_text(json.dumps(starter, indent=2) + "\n")
        print(f"wrote starter config -> {cfg_path}")
        return

    findings = []
    for f in reg["findings"]:
        g = dict(f)
        g["section"] = section_of(f)
        g["plain_title"] = f.get("plain_title") or f["title"]
        g["plain_meaning"] = f.get("plain_meaning") or f["description"]
        findings.append(g)
    counts = Counter(f["status"] for f in findings)
    src_path = ROOT / "reports" / "source-index.csv"
    n_src = len(list(csv.DictReader(open(src_path)))) if src_path.exists() else 0

    sections = dict(SECTIONS)
    for f in findings:
        sections.setdefault(f["section"], {"label": f["section"].title(), "short": f["section"].lower()})
    teams = dict(TEAM_LABEL)
    for f in findings:
        t = str(f.get("team", "") or "—")
        teams.setdefault(t, t)

    payload = {"findings": findings, "statusMeta": STATUS, "sections": sections,
               "teamLabel": teams, "counts": dict(counts)}
    data = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")

    legend = "".join(
        f'<div class="leg"><span class="pill {m["cls"]}"><span class="mark m-{m["shape"]}"></span>{m["label"]}</span>'
        f'<span class="txt"><b>{m["label"].title()}: {counts.get(k,0)} of {len(findings)}</b>{m["short"]}</span></div>'
        for k, m in STATUS.items())
    glossary = "".join(f"<tr><th>{term}</th><td>{defn}</td></tr>" for term, defn in (cfg.get("glossary") or DEFAULT_GLOSSARY))

    tiles_cfg = cfg.get("tiles") or [
        {"n": str(len(findings)), "l": "findings on the board"},
        {"n": str(counts.get("CONFIRMED", 0)), "l": "confirmed findings"},
        {"n": str(counts.get("NO ISSUE FOUND", 0)), "l": "checks that came back clean"},
        {"n": str(counts.get("DISPROVEN", 0)), "l": "suspicions we disproved"},
    ]
    tiles = "".join(f'<div class="tile"><div class="n">{t.get("n","")}</div><div class="l">{t.get("l","")}</div></div>' for t in tiles_cfg)
    howto = "".join(f"<li>{step}</li>" for step in (cfg.get("howto") or HOWTO))

    repo = (cfg.get("repo") or "").rstrip("/")
    files = "".join(f'<a class="linkcard" href="{repo}/blob/main/{href}"><b>{title}</b><span>{desc}</span></a>'
                    for href, title, desc in (cfg.get("files") or DEFAULT_FILES))
    if repo:
        files += f'<a class="linkcard" href="{repo}"><b>The repository on GitHub</b><span>Issues welcome: a correction with a source, or a reproduction report</span></a>'

    title = cfg.get("title", "Research findings")
    page_title = f"{title} — the plain-language view"
    meta_desc = (cfg.get("lede") or "")[:180].replace('"', "'")
    brand_sub = " · ".join(x for x in ["Independent", "evidence-linked", cfg.get("updated", "")] if x)
    flow = (cfg.get("flow_svg") or DEFAULT_FLOW).replace("{n_findings}", str(len(findings)))
    method_note = cfg.get("method_note") or "Specialist teams worked at the same time on separate areas, and a separate team was told to attack the others' conclusions. Nothing entered the board without a saved artifact: a downloaded file, a fetched page, a database record."
    results_note = cfg.get("results_note") or "Filter by badge or by area, or type a word. “Disproven” means we looked at a suspicion and it was wrong — we keep those on purpose, so you can see what did not pan out."
    footer = cfg.get("footer") or "Independent research. Every claim links to the artifact it rests on. Findings describe records, not motives."

    html = (HTML
            .replace("{css}", CSS).replace("{js}", JS).replace("{data}", data)
            .replace("{legend}", legend).replace("{glossary}", glossary)
            .replace("{n_findings}", str(len(findings))).replace("{n_sources}", str(n_src))
            .replace("{page_title}", page_title).replace("{meta_desc}", meta_desc)
            .replace("{brand}", title).replace("{brand_sub}", brand_sub)
            .replace("{kicker}", cfg.get("kicker", "Plain-language front page"))
            .replace("{headline}", cfg.get("headline", title))
            .replace("{lede}", cfg.get("lede", ""))
            .replace("{verdict_title}", cfg.get("verdict_title", "The short answer"))
            .replace("{verdict_html}", cfg.get("verdict_html", ""))
            .replace("{tiles}", tiles).replace("{howto}", howto)
            .replace("{results_note}", results_note).replace("{flow}", flow)
            .replace("{method_note}", method_note).replace("{files}", files)
            .replace("{footer}", footer))
    # config-injected strings may themselves carry the generic tokens (tiles, footer): fill them last
    html = (html.replace("{n_findings}", str(len(findings)))
                .replace("{n_sources}", str(n_src))
                .replace("{date}", cfg.get("updated", "")))
    out_path.write_text(html, encoding="utf-8")
    print(f"wrote {out_path} ({len(html):,} bytes) — {len(findings)} findings, {n_src} sources")
    print("status counts:", dict(counts))


if __name__ == "__main__":
    main()
