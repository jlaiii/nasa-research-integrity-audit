#!/usr/bin/env python3
"""
build_dashboard.py — generate index.html, the plain-language, mobile-first front page.

Inputs (never edited here):
  reports/findings.json   the register of record (31 findings; plain_title / plain_meaning fields
                          fall back to title / description when absent)
  reports/source-index.csv the source list (count shown on the page)

Output: index.html at the repository root, fully self-contained (no external CSS/JS/fonts/images),
so it renders identically from file://, from GitHub, and on GitHub Pages.

Design rules baked in:
  * mobile-first: single column, tested at 390 px; cards stack, no horizontal scroll
  * no emoji: every status marker is a CSS-drawn shape plus a text label (colour is never the only cue)
  * colour-blind safe: the five statuses differ in shape AND word
  * zero dependencies, one file

Usage: python3 scripts/build_dashboard.py
"""
from __future__ import annotations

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

SECTIONS = {
    "PUB": {"label": "Papers & retractions", "short": "papers"},
    "IMG": {"label": "Images", "short": "images"},
    "NUM": {"label": "Data & numbers", "short": "data"},
    "HIS": {"label": "History & old links", "short": "history"},
}

TEAM_LABEL = {
    "A": "Team A · papers", "A2": "Team A2 · duplicate papers", "B": "Team B · images",
    "C": "Team C · data catalogue", "D": "Team D · history", "E": "Team E · re-check",
    "E2": "Team E2 · outside record", "F": "Team F · context", "lead": "Lead pipeline",
    "lead+B": "Lead + Team B", "G": "Team G · repository QA",
}

GLOSSARY = [
    ("DOI", "A permanent ID number for a paper or dataset, like 10.1016/j.ympev.2007.02.010. Every DOI resolves to the same page forever."),
    ("Retraction", "The publisher withdraws a published paper. The paper stays online, marked 'Retracted'."),
    ("Expression of concern", "A warning note from the publisher that a paper is under review — not yet a retraction."),
    ("Preprint, journal, record", "A record is the entry in a database (title, authors, date, links). We check the record, not the paper's full text, unless we say so."),
    ("OpenAlex", "A free public database of scholarly works. We used it to count papers and find retracted ones."),
    ("Crossref", "The registration agency for DOIs. Its records carry the official 'this was retracted by that notice' links."),
    ("ROR", "Research Organization Registry — an ID for an institution. NASA's main one covers NASA HQ only, which is why a single search misses the field centres."),
    ("Perceptual hash", "A short 'image fingerprint' computed from brightness patterns. Similar fingerprints mean 'look at this pair', not 'this is a copy'."),
    ("Checksum (SHA256)", "A number fingerprint of a file. If two files have the same checksum, they are byte-for-byte the same."),
    ("Composite", "One picture built from several exposures, or from a black-and-white camera plus colour from another. NASA normally says so in the caption."),
    ("False colour", "Colours assigned to wavelengths your eye cannot see (infrared, ultraviolet, radar). Standard scientific practice."),
    ("Provenance", "The paper trail: which instrument, which time, which processing, which file. Science archives keep it; image galleries often don't."),
    ("GISTEMP", "NASA's global surface-temperature index, published as a table you can download."),
    ("CKAN", "The software behind data.nasa.gov, NASA's public data catalogue."),
    ("Wayback Machine", "The Internet Archive's saved snapshots of web pages. We used it to compare old and current versions of pages and data files."),
    ("PDS", "Planetary Data System — NASA's science archive for planetary missions, with strict metadata rules."),
    ("NTRS", "NASA Technical Reports Server — technical reports. It was unreachable from our machine, so it is listed as a gap."),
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
<title>NASA research integrity audit — the plain-language view</title>
<meta name="description" content="An independent audit of NASA's published papers, images and open data, written so anyone can follow it. 31 findings, graded, each with a link to the evidence.">
<style>{css}</style>
</head>
<body>
<header class="bar"><div class="wrap">
  <a class="brand" href="#top">NASA Research Integrity Audit<small>Independent · evidence-linked · 31 Dec 2026</small></a>
  <nav class="jump">
    <a href="#answer">Short answer</a>
    <a href="#howto">How to read</a>
    <a href="#results">Findings</a>
    <a href="#files">Files</a>
  </nav>
</div></header>

<div class="wrap" id="top">
  <section class="hero">
    <p class="kicker">Plain-language front page</p>
    <h1>We checked NASA's public papers, pictures and data.<br>Here is what held up &mdash; and what didn't.</h1>
    <p class="lede">An independent team of research agents examined {n_pubs} publication records, {n_images} NASA images, {n_datasets} data-catalogue entries and {n_links} download links. Every item below links to the original evidence so you can check it yourself.</p>
    <div class="verdict" id="answer">
      <b>The short answer</b>
      <p>We found <strong>no case where our evidence proves someone made results up</strong>. We did find {n_retracted} retracted papers with a NASA-centre author, one 2026 retraction over references that could not be found, one 1990 paper that looks like it was published twice, and a data catalogue with messy records. Most viral &ldquo;NASA faked it&rdquo; claims we tested turned out to be things NASA itself already documents.</p>
    </div>
    <div class="tiles">
      <div class="tile"><div class="n">{n_findings}</div><div class="l">findings on the board</div></div>
      <div class="tile"><div class="n">0</div><div class="l">confirmed cases of fabrication</div></div>
      <div class="tile"><div class="n">{n_retracted}</div><div class="l">retracted papers with a NASA-centre author</div></div>
      <div class="tile"><div class="n">{n_images}</div><div class="l">images compared by fingerprint</div></div>
    </div>
  </section>

  <section id="howto">
    <h2>How to read this page</h2>
    <div class="howto">
      <ol>
        <li><b>Every finding has a coloured badge.</b> The badge tells you what we concluded. Each badge has its own shape as well as its own word, so colour is never the only clue.</li>
        <li><b>Read the bold line first.</b> That is the finding in everyday words. The grey line under it says why it matters.</li>
        <li><b>Want the proof?</b> Tap <em>Official wording, evidence and how to re-run</em> on any card for the formal statement, the alternative explanation we tested, the command that reproduces the check, and a link straight to the source.</li>
      </ol>
    </div>
    <h3>The five badges</h3>
    <div class="legend">{legend}</div>
  </section>

  <section id="results">
    <h2>All {n_findings} findings</h2>
    <p class="note">Filter by badge or by area, or type a word (try <em>temperature</em>, <em>Pluto</em>, <em>retract</em>, <em>catalogue</em>). “Disproven” means we looked at a suspicion and it was wrong &mdash; we keep those on purpose, so you can see what did not pan out.</p>
    <div class="controls">
      <div class="chips" id="chips"></div>
      <div class="search">
        <input id="q" type="search" placeholder="Search findings (e.g. Pluto, temperature, retraction)" aria-label="Search findings">
        <span class="count" id="count"></span>
      </div>
    </div>
    <div class="cards" id="cards"></div>
  </section>

  <section>
    <h2>How the work was done</h2>
    <p class="note">Seven specialist teams worked at the same time, each on its own area, and two separate teams were told to attack the others' conclusions. Nothing entered the board without a saved artifact: a downloaded file, a fetched page, a database record.</p>
    <svg class="flow" viewBox="0 0 920 190" role="img" aria-label="Diagram: seven teams feed a shared register, which an independent re-check tests, which produces the report">
      <defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#8b98a8"/></marker></defs>
      <g font-family="system-ui,sans-serif" font-size="12" fill="#1c2733">
        <g>
          <rect x="8" y="6" width="210" height="34" rx="7" fill="#eef2f7" stroke="#c9d3df"/><text x="20" y="28">Team A · papers &amp; retractions</text>
          <rect x="8" y="48" width="210" height="34" rx="7" fill="#eef2f7" stroke="#c9d3df"/><text x="20" y="70">Team B · images &amp; captions</text>
          <rect x="8" y="90" width="210" height="34" rx="7" fill="#eef2f7" stroke="#c9d3df"/><text x="20" y="112">Team C · data catalogue</text>
          <rect x="8" y="132" width="210" height="34" rx="7" fill="#eef2f7" stroke="#c9d3df"/><text x="20" y="154">Team D · old links &amp; archives</text>
        </g>
        <g>
          <rect x="242" y="6" width="196" height="34" rx="7" fill="#eef2f7" stroke="#c9d3df"/><text x="254" y="28">Team F · why it's normal</text>
          <rect x="242" y="48" width="196" height="34" rx="7" fill="#eef2f7" stroke="#c9d3df"/><text x="254" y="70">Lead · hash &amp; number scripts</text>
          <rect x="242" y="90" width="196" height="34" rx="7" fill="#eef2f7" stroke="#c9d3df"/><text x="254" y="112">Team A2 · duplicate papers</text>
          <rect x="242" y="132" width="196" height="34" rx="7" fill="#eef2f7" stroke="#c9d3df"/><text x="254" y="154">Team G · repo QA</text>
        </g>
        <path d="M446,86 L486,86" stroke="#8b98a8" stroke-width="2" marker-end="url(#a)"/>
        <rect x="492" y="44" width="160" height="84" rx="9" fill="#e8f1ff" stroke="#9dbde8"/>
        <text x="504" y="66" font-weight="700">Shared register</text>
        <text x="504" y="84">31 findings</text><text x="504" y="100">each with source,</text><text x="504" y="116">status, confidence</text>
        <path d="M660,86 L700,86" stroke="#8b98a8" stroke-width="2" marker-end="url(#a)"/>
        <rect x="706" y="44" width="100" height="84" rx="9" fill="#fff5e6" stroke="#e2c08d"/>
        <text x="716" y="66" font-weight="700">Team E</text><text x="716" y="84">tries to</text><text x="716" y="100">break it</text>
        <path d="M806,86 L846,86" stroke="#8b98a8" stroke-width="2" marker-end="url(#a)"/>
        <rect x="852" y="44" width="62" height="84" rx="9" fill="#e9f7f0" stroke="#8fc9ac"/>
        <text x="862" y="78" font-weight="700">Report</text><text x="862" y="96">you are</text><text x="862" y="112">reading</text>
      </g>
    </svg>
  </section>

  <section id="files">
    <h2>Where everything lives</h2>
    <div class="links">
      <a class="linkcard" href="{repo}/blob/main/report.md"><b>The full report</b><span>15 sections: what was examined, counts, findings, limits, how to re-run</span></a>
      <a class="linkcard" href="{repo}/blob/main/PLAIN_SUMMARY.md"><b>The one-page summary</b><span>The same story as this page, in print</span></a>
      <a class="linkcard" href="{repo}/blob/main/reports/findings.json"><b>The findings register</b><span>Machine-readable list of all {n_findings} findings, schema-tested</span></a>
      <a class="linkcard" href="{repo}/blob/main/SOURCES.md"><b>Sources ({n_sources})</b><span>Every primary source with a date and a verification status</span></a>
      <a class="linkcard" href="{repo}/blob/main/METHODOLOGY.md"><b>Methodology</b><span>How sampling, grading and image/number tests work</span></a>
      <a class="linkcard" href="{repo}/blob/main/CHANGELOG.md"><b>What changed after re-checking</b><span>Findings that were downgraded or refuted, and why</span></a>
      <a class="linkcard" href="{repo}/tree/main/research"><b>Per-team chapters</b><span>Papers, images, numbers, history, and the pass/fail lists</span></a>
      <a class="linkcard" href="{repo}/tree/main/scripts"><b>The scripts</b><span>Re-run the image scan, the temperature check, the retraction count</span></a>
      <a class="linkcard" href="{repo}"><b>The repository on GitHub</b><span>Issues welcome: a correction with a source, or a reproduction report</span></a>
    </div>
  </section>

  <section>
    <h2>Words you might not know</h2>
    <table class="gloss"><tbody>
    {glossary}
    </tbody></table>
  </section>
</div>

<footer><div class="wrap">
  Built {date} by an independent research agent (Dossier) with 8 specialist sub-agents. No funding, no affiliation with NASA.
  Nothing here says anyone cheated: findings describe records, not motives. Every claim links to the artifact it rests on.
</div></footer>

<script id="findings" type="application/json">{data}</script>
<script>{js}</script>
</body>
</html>
"""


def plain_fields(f: dict) -> dict:
    """Derive section and plain-language labels; fill gaps with the formal text."""
    f = dict(f)
    f["section"] = f["id"].split("-")[1] if "-" in f["id"] else "PUB"
    f["plain_title"] = f.get("plain_title") or f["title"]
    f["plain_meaning"] = f.get("plain_meaning") or f["description"]
    return f


def main() -> None:
    reg = json.loads(REG.read_text())
    findings = [plain_fields(f) for f in reg["findings"]]
    sources = list(csv.DictReader(open(SRC)))
    counts = Counter(f["status"] for f in findings)

    payload = {
        "findings": findings,
        "statusMeta": STATUS,
        "sections": SECTIONS,
        "teamLabel": TEAM_LABEL,
        "counts": dict(counts),
    }
    data = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")

    legend = "".join(
        f'<div class="leg"><span class="pill {m["cls"]}"><span class="mark m-{m["shape"]}"></span>{m["label"]}</span>'
        f'<span class="txt"><b>{m["label"].title()}: {counts.get(k,0)} of {len(findings)}</b>{m["short"]}</span></div>'
        for k, m in STATUS.items()
    )
    glossary = "".join(f"<tr><th>{term}</th><td>{defn}</td></tr>" for term, defn in GLOSSARY)

    html = (HTML
            .replace("{css}", CSS)
            .replace("{js}", JS)
            .replace("{data}", data)
            .replace("{legend}", legend)
            .replace("{glossary}", glossary)
            .replace("{n_findings}", str(len(findings)))
            .replace("{n_sources}", str(len(sources)))
            .replace("{n_pubs}", "1,440").replace("{n_images}", "826")
            .replace("{n_datasets}", "600").replace("{n_links}", "320")
            .replace("{n_retracted}", "16")
            .replace("{repo}", "https://github.com/jlaiii/nasa-research-integrity-audit")
            .replace("{date}", datetime.now(timezone.utc).strftime("%-d %B %Y")))
    OUT.write_text(html, encoding="utf-8")
    print(f"wrote {OUT} ({len(html):,} bytes) with {len(findings)} findings, {len(sources)} sources")
    print("status counts:", dict(counts))


if __name__ == "__main__":
    main()
