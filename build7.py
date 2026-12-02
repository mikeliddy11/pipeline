import csv, json

rows = list(csv.DictReader(open('lead-sheet.csv', encoding='utf-8')))
leads = [{
    'n': r['business_name'], 'p': r['phone'], 'c': r['city'], 'k': r['niche'],
    'e': r['evidence'], 's': r['site_found'] or '', 'r': r['google_rating'],
    'v': r['review_count'], 'd': r['demo_url'] or '', 'g': r['priority'],
} for r in rows]
DATA = json.dumps(leads, ensure_ascii=False)

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pipeline CRM</title>
<meta name="description" content="Lead pipeline and call log for Palm Beach County trades.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%23452078'/%3E%3Ctext x='16' y='22' font-family='Arial' font-size='16' fill='%23fff' text-anchor='middle'%3EP%3C/text%3E%3C/svg%3E">
<style>
:root{
  --royal:#452078; --purple:#7541C8; --lav:#EDE5FA; --bg:#F8F7FC;
  --ink:#1F2233; --muted:#6B6F80; --line:#E6E2F0; --card:#fff;
  --green:#1B6B3A; --red:#B3261E; --amber:#8A5A00;
  --sh:0 1px 2px rgba(69,32,120,.06),0 8px 24px -12px rgba(69,32,120,.18);
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
h1,h2,h3{margin:0;letter-spacing:-.02em}
button{font-family:inherit}
a{color:inherit}
.app{display:flex;min-height:100vh}
/* ---- sidebar ---- */
aside.side{display:none}
@media(min-width:900px){
  aside.side{display:flex;flex-direction:column;width:232px;flex:0 0 232px;background:linear-gradient(180deg,#452078,#391A66);color:#fff;padding:18px 12px;position:sticky;top:0;height:100vh}
  .side .mark{display:flex;align-items:center;gap:9px;padding:4px 8px 18px;font-weight:600;font-size:15px;letter-spacing:.01em}
  .side .mark i{width:26px;height:26px;border-radius:7px;background:#fff;color:var(--royal);display:grid;place-items:center;font-style:normal;font-weight:700;font-size:14px}
  .side nav{display:flex;flex-direction:column;gap:2px}
  .side nav button{display:flex;align-items:center;gap:10px;background:transparent;border:0;color:#D8CCEE;padding:11px 12px;border-radius:9px;font-size:14px;text-align:left;cursor:pointer;min-height:44px}
  .side nav button:hover{background:rgba(255,255,255,.08);color:#fff}
  .side nav button[aria-selected="true"]{background:rgba(255,255,255,.16);color:#fff;font-weight:600}
  .side .foot{margin-top:auto;font-size:11.5px;color:#B9A6DA;padding:12px 10px 4px;line-height:1.5}
  .mobilebar{display:none!important}
}
main{flex:1;min-width:0}
.topbar{background:var(--card);border-bottom:1px solid var(--line);position:sticky;top:0;z-index:35}
.topbar-in{max-width:1180px;margin:0 auto;padding:12px 16px;display:flex;align-items:center;gap:12px}
.topbar h1{font-size:17px;font-weight:600}
.topbar .count{margin-left:auto;font-size:12.5px;color:var(--muted);white-space:nowrap}
.mobilebar{position:fixed;bottom:0;left:0;right:0;background:var(--card);border-top:1px solid var(--line);display:grid;grid-template-columns:repeat(6,1fr);z-index:45;padding-bottom:env(safe-area-inset-bottom)}
.mobilebar button{background:none;border:0;padding:9px 2px 8px;font-size:10px;color:var(--muted);cursor:pointer;min-height:52px}
.mobilebar button[aria-selected="true"]{color:var(--purple);font-weight:600}
.wrap{max-width:1180px;margin:0 auto;padding:16px 16px 96px}
/* ---- cards, tiles ---- */
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;box-shadow:var(--sh);padding:16px;margin-top:14px}
.card > h2{font-size:12px;text-transform:uppercase;letter-spacing:.08em;color:var(--muted);font-weight:600}
.tiles{display:grid;grid-template-columns:repeat(2,1fr);gap:10px;margin-top:14px}
@media(min-width:700px){.tiles{grid-template-columns:repeat(4,1fr)}}
.tile{background:var(--card);border:1px solid var(--line);border-radius:14px;box-shadow:var(--sh);padding:14px}
.tile .k{display:block;font-size:10.5px;letter-spacing:.07em;text-transform:uppercase;color:var(--muted)}
.tile .v{display:block;font-size:26px;font-weight:700;margin-top:3px;color:var(--royal)}
.tile.warn .v{color:var(--red)}
.tile.good .v{color:var(--green)}
/* ---- charts ---- */
.bars{display:flex;align-items:flex-end;gap:5px;height:110px;margin-top:16px}
.bar{flex:1;background:linear-gradient(180deg,var(--purple),#9C6FE0);border-radius:5px 5px 2px 2px;min-height:3px;position:relative}
.bar span{position:absolute;bottom:-19px;left:0;right:0;text-align:center;font-size:9px;color:var(--muted)}
.hbars{margin-top:14px}
.hbar{display:grid;grid-template-columns:104px 1fr 34px;align-items:center;gap:8px;margin-bottom:7px;font-size:12px}
.hbar .tr{height:9px;background:var(--lav);border-radius:999px;overflow:hidden}
.hbar .tr i{display:block;height:100%;background:var(--purple);border-radius:999px}
.hbar b{text-align:right;font-weight:600;color:var(--royal)}
/* ---- controls ---- */
.searchrow{display:flex;gap:8px;margin-top:14px;flex-wrap:wrap}
input.f,select.f,textarea.f{width:100%;min-height:46px;padding:11px 13px;font:inherit;font-size:15px;border:1px solid var(--line);border-radius:10px;background:#fff;color:var(--ink)}
input.f:focus,select.f:focus,textarea.f:focus{outline:2px solid var(--purple);outline-offset:1px;border-color:var(--purple)}
textarea.f{min-height:76px;resize:vertical}
#q{flex:1 1 220px}
.filters{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}
@media(min-width:760px){.filters{grid-template-columns:repeat(4,1fr)}}
.chips{display:flex;gap:6px;overflow-x:auto;padding:10px 0 2px}
.chip{flex:0 0 auto;min-height:36px;padding:0 13px;border:1px solid var(--line);background:#fff;border-radius:999px;font-size:12.5px;color:var(--muted);cursor:pointer}
.chip[aria-pressed="true"]{background:var(--purple);border-color:var(--purple);color:#fff}
/* ---- lead rows ---- */
ul.leads{list-style:none;margin:12px 0 0;padding:0}
ul.leads li{display:flex;align-items:center;gap:9px;padding:12px 0;border-bottom:1px solid var(--line);flex-wrap:wrap}
ul.leads li .who{flex:1 1 200px;min-width:0}
ul.leads li .who b{display:block;font-size:15px}
ul.leads li .who .m{display:block;font-size:12.5px;color:var(--muted);margin-top:2px}
.pill{font-size:10.5px;text-transform:uppercase;letter-spacing:.05em;padding:3px 9px;border-radius:999px;border:1px solid var(--line);color:var(--muted);white-space:nowrap}
.pill.p-high{background:#FDEDEC;color:var(--red);border-color:#F5CFCC;font-weight:600}
.pill.p-medium{background:#FFF6E5;color:var(--amber);border-color:#F2E0BC}
.pill.p-low{background:#F1F0F5;color:var(--muted)}
.pill.st-new{background:var(--lav);color:var(--royal);border-color:#D9C9F2}
.pill.st-attempted,.pill.st-contacted{background:#FFF6E5;color:var(--amber);border-color:#F2E0BC}
.pill.st-interested,.pill.st-qualified{background:#E9F5EE;color:var(--green);border-color:#CBE6D6}
.pill.st-not_interested,.pill.st-closed_lost{background:#FDEDEC;color:var(--red);border-color:#F5CFCC}
.pill.st-closed_won{background:#E4F3EA;color:var(--green);border-color:#9BD0AE;font-weight:700}
/* ---- buttons ---- */
.btn{min-height:44px;padding:0 15px;border-radius:10px;border:1px solid var(--line);background:#fff;font-size:14px;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:7px;color:var(--ink);text-decoration:none}
.btn.primary{background:var(--purple);color:#fff;border-color:var(--purple);font-weight:600}
.btn.primary:hover{background:#6435B0}
.btn.ghost{background:transparent}
.btn.small{min-height:38px;padding:0 12px;font-size:12.5px;border-radius:9px}
/* GREEN CALL BUTTON — do not restyle */
.btn.call{background:#1B6B3A;color:#fff;border-color:#1B6B3A;font-weight:600;text-decoration:none;gap:7px}
.btn.call:hover{background:#155630}
.btn.gvout{color:#1B6B3A;border-color:#BFD9C8;font-weight:600}
/* ---- board ---- */
.board{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(228px,1fr);gap:11px;overflow-x:auto;padding:14px 0 8px}
.col{background:#F3F0FA;border:1px solid var(--line);border-radius:12px;padding:10px;min-height:130px}
.col h3{font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin-bottom:8px;display:flex;justify-content:space-between}
.card-l{background:#fff;border:1px solid var(--line);border-radius:10px;padding:9px;margin-bottom:8px;cursor:grab;font-size:13px;box-shadow:0 1px 2px rgba(69,32,120,.05)}
.card-l b{display:block;font-size:13.5px}
.card-l .m{color:var(--muted);font-size:11.5px}
.col.over{outline:2px dashed var(--purple);outline-offset:-3px}
/* ---- follow ups ---- */
.fu{display:flex;gap:10px;align-items:center;padding:11px 0;border-bottom:1px solid var(--line);flex-wrap:wrap}
.fu .who{flex:1 1 190px}
.fu .due{font-size:12px;color:var(--muted)}
.fu.late .due{color:var(--red);font-weight:600}
.fu input[type=date]{min-height:38px;padding:6px 8px;border:1px solid var(--line);border-radius:8px;font:inherit;font-size:12.5px}
/* ---- timeline ---- */
.tl{margin:12px 0 0;padding:0;list-style:none}
.tl li{position:relative;padding:0 0 14px 22px;border-left:2px solid var(--lav)}
.tl li:last-child{border-left-color:transparent;padding-bottom:0}
.tl li::before{content:"";position:absolute;left:-6px;top:3px;width:10px;height:10px;border-radius:50%;background:var(--purple);box-shadow:0 0 0 3px #fff}
.tl .t{font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.05em}
.tl .d{font-size:13.5px;margin-top:2px}
.tl .badge{display:inline-block;font-size:10px;padding:2px 7px;border-radius:999px;background:var(--lav);color:var(--royal);margin-left:6px}
/* ---- sheet ---- */
.sheet{position:fixed;inset:0;background:rgba(31,22,54,.5);display:none;z-index:60;align-items:flex-end;justify-content:center}
.sheet[data-open="1"]{display:flex}
.sheet-in{background:#fff;width:100%;max-width:580px;max-height:92vh;overflow:auto;border-radius:16px 16px 0 0;padding:18px 18px calc(18px + env(safe-area-inset-bottom))}
@media(min-width:700px){.sheet{align-items:center}.sheet-in{border-radius:16px}}
.sheet h3{font-size:19px}
.sheet .sub{color:var(--muted);font-size:13px;margin:3px 0 12px}
label.f{display:block;font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin:12px 0 4px}
.grid2{display:grid;gap:10px}
@media(min-width:560px){.grid2{grid-template-columns:1fr 1fr}}
.outcomes{display:grid;grid-template-columns:repeat(2,1fr);gap:6px;margin-top:6px}
.outcomes button{min-height:44px;border:1px solid var(--line);background:#fff;border-radius:9px;font-size:13px;cursor:pointer}
.outcomes button[aria-pressed="true"]{background:var(--purple);color:#fff;border-color:var(--purple)}
.rec{display:flex;align-items:center;gap:10px;margin-top:8px;flex-wrap:wrap}
.rec .dot{width:10px;height:10px;border-radius:50%;background:#C9CFD8}
.rec.on .dot{background:#D93025;animation:pulse 1.2s infinite}
@keyframes pulse{50%{opacity:.35}}
.msg{font-size:13px;margin-top:10px;min-height:18px}
.msg.ok{color:var(--green)}.msg.err{color:var(--red)}
.foot{display:flex;gap:8px;margin-top:16px}
.foot .btn{flex:1}
/* ---- pending call bar ---- */
.pend{position:sticky;top:0;z-index:30;background:#E9F5EE;border-bottom:1px solid #BFD9C8;padding:9px 16px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;font-size:13.5px}
.pend .btn{min-height:36px;padding:0 12px;font-size:12.5px}
/* ---- quick actions ---- */
.fab{position:fixed;right:16px;bottom:74px;width:54px;height:54px;border-radius:50%;background:var(--purple);color:#fff;border:0;font-size:26px;line-height:1;cursor:pointer;box-shadow:0 10px 24px -8px rgba(69,32,120,.6);z-index:46}
@media(min-width:900px){.fab{bottom:24px;right:24px}}
.qmenu{position:fixed;right:16px;bottom:136px;background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:var(--sh);padding:6px;display:none;z-index:47;min-width:196px}
@media(min-width:900px){.qmenu{bottom:86px;right:24px}}
.qmenu[data-open="1"]{display:block}
.qmenu button{display:block;width:100%;text-align:left;background:none;border:0;padding:11px 12px;font-size:14px;border-radius:9px;cursor:pointer;min-height:44px}
.qmenu button:hover{background:var(--lav)}
.empty{color:var(--muted);font-size:13.5px;padding:18px 0}
.hide{display:none!important}
.note{font-size:12.5px;color:var(--muted);margin-top:8px}

/* ===== PURPLE EMPHASIS ===== */
body{background:#EDE5FA;background-image:linear-gradient(180deg,#E3D6F7 0,#EDE5FA 380px);background-repeat:no-repeat}
.topbar{background:linear-gradient(95deg,#452078 0,#5B2B95 55%,#391A66 100%);border-bottom:0}
.topbar h1{color:#fff;font-weight:700;letter-spacing:-.01em}
.topbar .count{color:#D5C6F0}
.side{background:linear-gradient(180deg,#452078,#391A66)}
.side .mark{color:#fff}
.side .mark i{background:#7541C8;color:#fff}
.side nav button{color:#CDBCEC}
.side nav button[aria-selected="true"]{background:#7541C8;color:#fff}
.side .foot{color:#B49FD9}
.card{border-color:#E4DCF5}
.card>h2{color:#fff;background:#452078;padding:8px 14px;margin:-16px -16px 12px;border-radius:14px 14px 0 0;font-weight:700;letter-spacing:.07em;display:block}
.tiles .tile:first-child{background:linear-gradient(135deg,#452078,#7541C8);border-left:0}
.tiles .tile:first-child .k{color:#D9CBF2}
.tiles .tile:first-child .v{color:#fff}
.tile{border-left:3px solid #7541C8}
.bar{background:linear-gradient(180deg,#7541C8,#452078)}
.col{background:#E0D3F5;border-color:#CBB6EA}
.col h3{color:#452078}
.chip{background:#EDE5FA;border-color:#DCCEF5;color:#452078;font-weight:600}
#mbar{background:#452078;border-top:0}
#mbar button{color:#C9B8E8}
#mbar button[aria-selected="true"]{color:#fff;background:#7541C8}
#mbar button[aria-selected="true"] svg{color:#fff}
.sheet-in{border-top:4px solid #7541C8}

.build{background:#7541C8;color:#fff;font-size:10px;font-weight:700;letter-spacing:.09em;text-transform:uppercase;padding:4px 9px;border-radius:999px;white-space:nowrap}
.card{box-shadow:0 2px 12px rgba(69,32,120,.08)}
.tile{box-shadow:0 2px 10px rgba(69,32,120,.07)}
</style>
</head>
<body>
<div class="app">
  <aside class="side">
    <div class="mark"><i>P</i> Pipeline</div>
    <nav id="sidenav" role="tablist"></nav>
    <div class="foot">Palm Beach County<br>113 leads, browser verified 1 Dec</div>
  </aside>
  <main>
    <div class="topbar"><div class="topbar-in">
      <h1 id="ttl">Dashboard</h1><span class="build" id="build">Purple v3</span>
      <span class="count" id="topstat"></span>
    </div></div>
    <div id="pend" class="pend hide"><span id="pend-txt"></span><button class="btn small primary" id="pend-log" type="button">Log it</button><button class="btn small ghost" id="pend-x" type="button">Not now</button></div>
    <div class="wrap">
      <section id="v-dash" class="view"></section>
      <section id="v-leads" class="view hide"></section>
      <section id="v-board" class="view hide"></section>
      <section id="v-fu" class="view hide"></section>
      <section id="v-act" class="view hide"></section>
      <section id="v-set" class="view hide"></section>
    </div>
  </main>
</div>
<div class="mobilebar" id="mbar"></div>
<button class="fab" id="fab" type="button" aria-label="Quick actions">+</button>
<div class="qmenu" id="qmenu">
  <button data-quick="lead" type="button">Add lead</button>
  <button data-quick="call" type="button">Log a call</button>
  <button data-quick="note" type="button">Add a note</button>
  <button data-quick="fu" type="button">Schedule follow-up</button>
  <button data-quick="status" type="button">Change status</button>
</div>

<div class="sheet" id="sheet" data-open="0" role="dialog" aria-modal="true" aria-labelledby="s-name">
  <div class="sheet-in">
    <h3 id="s-name">Business</h3>
    <p class="sub" id="s-meta"></p>
    <div style="display:flex;gap:8px;margin:2px 0 6px;flex-wrap:wrap">
      <a class="btn call" id="s-call" href="#"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" style="width:15px;height:15px"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.2a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>Call</a>
      <a class="btn gvout" id="s-gv" href="#" target="_blank" rel="noopener">Open in Google Voice</a>
      <button class="btn small ghost" type="button" id="s-copy">Copy number</button>
    </div>
    <div class="grid2">
      <div><label class="f" for="s-status">Status</label><select class="f" id="s-status"></select></div>
      <div><label class="f" for="s-prio">Priority</label><select class="f" id="s-prio"></select></div>
    </div>
    <label class="f">Timeline</label>
    <ul class="tl" id="s-tl"></ul>

    <label class="f">Log a call</label>
    <div class="outcomes" id="outcomes"></div>
    <div class="grid2">
      <div><label class="f" for="s-dur">Talk time (seconds)</label><input class="f" id="s-dur" type="number" min="0" inputmode="numeric" placeholder="90"></div>
      <div><label class="f" for="s-fu">Follow up</label><input class="f" id="s-fu" type="date"></div>
    </div>
    <label class="f" for="s-note">What was said</label>
    <textarea class="f" id="s-note" placeholder="Objection, what they need, what you promised"></textarea>
    <label class="f" for="s-next">Next action</label>
    <input class="f" id="s-next" placeholder="Send the demo link, then call back Thursday">
    <label class="f">Recording</label>
    <div class="rec" id="recwrap">
      <span class="dot"></span>
      <button class="btn small" type="button" id="recbtn">Record</button>
      <span id="rectime" style="font-size:13px;color:var(--muted)">0:00</span>
      <audio id="recaudio" controls class="hide" style="height:34px"></audio>
    </div>
    <label style="display:flex;gap:8px;align-items:flex-start;font-size:12.5px;color:var(--muted);margin-top:8px">
      <input type="checkbox" id="consent" style="margin-top:2px">
      <span>The other person knows and agreed to this being recorded. Nothing records until you press Record.</span>
    </label>
    <p class="note" id="recnote">Browser recording captures your microphone only. It cannot capture the phone audio, so put the call on speaker.</p>
    <label class="f" for="s-transcript">Transcript (paste from any transcriber)</label>
    <textarea class="f" id="s-transcript" placeholder="Paste a transcript to keep it with the call"></textarea>
    <label class="f" for="s-summary">Summary</label>
    <textarea class="f" id="s-summary" placeholder="What they need, objections, promises, next step"></textarea>
    <button class="btn small ghost" type="button" id="draftbtn" style="margin-top:6px">Draft summary from my note</button>
    <p class="msg" id="s-msg" role="status" aria-live="polite"></p>
    <div class="foot">
      <button class="btn" type="button" id="s-cancel">Close</button>
      <button class="btn primary" type="button" id="s-save">Save call</button>
    </div>
  </div>
</div>

<div class="sheet" id="quick" data-open="0" role="dialog" aria-modal="true" aria-labelledby="q-title">
  <div class="sheet-in">
    <h3 id="q-title">Quick action</h3>
    <p class="sub" id="q-sub"></p>
    <div id="q-body"></div>
    <p class="msg" id="q-msg" role="status" aria-live="polite"></p>
    <div class="foot">
      <button class="btn" type="button" id="q-cancel">Close</button>
      <button class="btn primary" type="button" id="q-save">Save</button>
    </div>
  </div>
</div>

<script>
var DATA = [];
var API = 'https://jarvis-3f05e00a.base44.app/functions/crm';
var SESSION = (function(){try{return localStorage.getItem('crm_session')||'';}catch(e){return '';}})();
var STATUSES = [['new','New'],['attempted','Attempted'],['contacted','Contacted'],['interested','Interested'],['follow_up','Follow-up'],['qualified','Qualified'],['not_interested','Not interested'],['closed_won','Won'],['closed_lost','Lost']];
var OUTCOMES = [['answered','Connected'],['voicemail','Voicemail'],['no_answer','No answer'],['busy','Busy'],['callback','Call back'],['wrong_number','Wrong number'],['interested','Interested'],['not_interested','Not interested']];
var PRIOS = [['high','Hot'],['medium','Warm'],['low','Cold']];
var VIEWS = [['dash','Dashboard'],['leads','Leads'],['board','Pipeline'],['fu','Follow-ups'],['act','Activity'],['set','Settings']];
var LEADS = {}, CALLS = [], ACTS = [], FUS = [], LEADBYID = {}, view = 'dash';
var fGroup = 'all', fStatus = 'all', fPrio = 'all', fFu = 'all', fContact = 'all', term = '';
var active = null, outcome = '', recorder = null, chunks = [], recTimer = null, recSecs = 0, audioB64 = '', fuTab = 'overdue', qMode = '';

function $(s){return document.querySelector(s);}
function dg(p){return String(p||'').replace(/\D/g,'').slice(-10);}
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function today(){var d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');}
function api(p){ return fetch(API,{method:'POST',headers:{'Content-Type':'application/json','x-session':SESSION},body:JSON.stringify(p)}).then(function(r){return r.json();}).then(function(d){ if(d&&d.error==='session expired'){ try{localStorage.removeItem('crm_session');}catch(e){} location.reload(); } return d; }).catch(function(){ return {ok:false}; }); }
function st(phone){ return LEADS[phone] || {}; }
function defPrio(l){ return l.g==='A_CALL_FIRST'?'high':(l.g==='B_DEAD_SITE'?'high':(l.g==='C_CHECK'?'medium':'low')); }
function effPrio(l){ var s=st(dg(l.p)); return s.priority_locked ? (s.priority||'medium') : defPrio(l); }
function statusLabel(k){ for(var i=0;i<STATUSES.length;i++){ if(STATUSES[i][0]===k) return STATUSES[i][1]; } return 'New'; }
function prioLabel(k){ return k==='high'?'Hot':(k==='low'?'Cold':'Warm'); }
function leadByPhone(p){ return DATA.filter(function(x){return dg(x.p)===p;})[0]; }

var isTouch = window.matchMedia && window.matchMedia('(hover:none) and (pointer:coarse)').matches;
function gvUrl(phone){ return 'https://voice.google.com/u/0/calls?a=nc,%2B1'+dg(phone); }
function pendGet(){ try{ return JSON.parse(sessionStorage.getItem('pend')||'null'); }catch(e){ return null; } }
function pendSet(v){ try{ if(v) sessionStorage.setItem('pend', JSON.stringify(v)); else sessionStorage.removeItem('pend'); }catch(e){} paintPend(); }
function paintPend(){
  var p = pendGet(), el = document.getElementById('pend');
  if(!el) return;
  if(!p){ el.classList.add('hide'); return; }
  el.classList.remove('hide');
  document.getElementById('pend-txt').innerHTML = 'Called <b>'+esc(p.name)+'</b>? Nothing is logged until you log it.';
  document.getElementById('pend-log').setAttribute('data-lead', p.phone);
}
function handleCall(el){
  var phone = el.getAttribute('data-call');
  var l = leadByPhone(phone);
  pendSet({phone:phone, name:(l?l.n:'this lead')});
  if(!isTouch){ window.open(gvUrl(phone),'_blank','noopener'); return true; }
  return false;
}

/* ---------- nav ---------- */
function paintNav(){
  $('#sidenav').innerHTML = VIEWS.map(function(v){return '<button role="tab" data-view="'+v[0]+'" aria-selected="'+(view===v[0])+'">'+v[1]+'</button>';}).join('');
  $('#mbar').innerHTML = VIEWS.map(function(v){return '<button data-view="'+v[0]+'" aria-selected="'+(view===v[0])+'">'+v[1]+'</button>';}).join('');
}
function go(v){
  view = v; paintNav();
  var t = VIEWS.filter(function(x){return x[0]===v;})[0];
  $('#ttl').textContent = t?t[1]:'';
  $('#topstat').textContent = DATA.length+' leads · '+CALLS.length+' calls';
  VIEWS.forEach(function(x){ $('#v-'+x[0]).classList.toggle('hide', x[0]!==v); });
  if(v==='dash') paintDash();
  if(v==='leads') paintLeads();
  if(v==='board') paintBoard();
  if(v==='fu') paintFu();
  if(v==='act') paintAct();
  if(v==='set') paintSet();
  window.scrollTo(0,0);
}

/* ---------- helpers on data ---------- */
function contactedPhones(){ var s={}; CALLS.forEach(function(c){ s[dg(c.phone)]=1; }); return Object.keys(s); }
function fuDate(f){ return String(f.due_at||'').slice(0,10); }
function fuLead(f){ return LEADBYID[f.lead_id] || leadByPhone(dg(f.lead_phone)); }
function fuPhone(f){ var l=fuLead(f); return l?dg(l.p):dg(f.lead_phone); }
function fuName(f){ var l=fuLead(f); return l?l.n:(f.lead_phone||'Lead'); }
function fuBuckets(){
  var t=today(), over=[], due=[], later=[], done=[];
  FUS.forEach(function(f){
    if(f.status==='done'||f.status==='cancelled'){ done.push(f); return; }
    var d=fuDate(f);
    if(!d) return;
    if(d < t) over.push(f);
    else if(d === t) due.push(f);
    else later.push(f);
  });
  return {over:over,due:due,later:later,done:done};
}
function connectedOutcomes(){ return ['answered','interested','not_interested','callback']; }

/* ---------- dashboard ---------- */
function paintDash(){
  var b=fuBuckets(), c=contactedPhones();
  var connected=CALLS.filter(function(x){return connectedOutcomes().indexOf(x.outcome)>-1;}).length;
  var noAnswer=CALLS.filter(function(x){return x.outcome==='no_answer'||x.outcome==='busy';}).length;
  var interested=CALLS.filter(function(x){return x.outcome==='interested';}).length;
  var won=DATA.filter(function(l){return st(dg(l.p)).status==='closed_won';}).length;
  var conv = c.length ? Math.round(won/c.length*100) : 0;
  $('#v-dash').innerHTML =
    '<div class="tiles">'+
      tile('Total leads',DATA.length,'')+
      tile('Contacted',c.length,c.length?'good':'')+
      tile('Total calls',CALLS.length,'')+
      tile('Overdue',b.over.length,b.over.length?'warn':'')+
    '</div>'+
    '<div class="card"><h2>Needs you now</h2>'+fuRows(b.over.concat(b.due), true)+'</div>'+
    '<div class="card"><h2>Calls, last 14 days</h2>'+callChart()+'</div>'+
    '<div class="card"><h2>Call outcomes</h2>'+outcomeBars()+'</div>'+
    '<div class="card"><h2>Sales</h2><div class="hbars">'+
      hbar('Connected',connected,CALLS.length||1)+
      hbar('No answer',noAnswer,CALLS.length||1)+
      hbar('Interested',interested,CALLS.length||1)+
      hbar('Follow-ups done',b.done.length,(b.done.length+b.over.length+b.due.length+b.later.length)||1)+
      hbar('Closed won',won,DATA.length||1)+
    '</div><p class="note">Conversion '+conv+'% of contacted leads. Every number here is counted from the database, not sample data.</p></div>';
}
function tile(k,v,cls){return '<div class="tile '+cls+'"><span class="k">'+k+'</span><span class="v">'+v+'</span></div>';}
function callChart(){
  var days=[]; for(var i=13;i>=0;i--){var d=new Date();d.setDate(d.getDate()-i);days.push(d.toISOString().slice(0,10));}
  var counts=days.map(function(d){return CALLS.filter(function(c){return String(c.called_at||'').slice(0,10)===d;}).length;});
  var max=Math.max.apply(null,counts.concat([1]));
  return '<div class="bars">'+days.map(function(d,i){
    var h=Math.round(counts[i]/max*88)+3;
    return '<div class="bar" style="height:'+h+'px" title="'+counts[i]+'"><span>'+d.slice(8)+'</span></div>';
  }).join('')+'</div><p class="note">Each bar is one day. Zero is a real answer.</p>';
}
function outcomeBars(){
  if(!CALLS.length) return '<p class="empty">No calls yet. The chart fills in the moment you log one.</p>';
  var total=CALLS.length;
  return '<div class="hbars">'+OUTCOMES.map(function(o){
    var n=CALLS.filter(function(c){return c.outcome===o[0];}).length;
    return n? hbar(o[1],n,total) : '';
  }).join('')+'</div>';
}
function hbar(label,n,max){
  var pct=Math.round(n/max*100);
  return '<div class="hbar"><span>'+label+'</span><span class="tr"><i style="width:'+pct+'%"></i></span><b>'+n+'</b></div>';
}

/* ---------- follow ups ---------- */
function fuRows(list, compact){
  if(!list.length) return '<p class="empty">Nothing due. Schedule a follow-up and it appears here.</p>';
  var t=today();
  return list.slice(0, compact?6:80).map(function(f){
    var d=fuDate(f), late=d<t, l=fuLead(f), phone=fuPhone(f);
    var p=l?effPrio(l):'medium';
    return '<div class="fu'+(late?' late':'')+'">'+
      '<div class="who"><b>'+esc(fuName(f))+'</b><div class="due">'+esc(d||'no date')+' &middot; '+(f.notes?esc(f.notes):'no note')+'</div></div>'+
      '<span class="pill p-'+p+'">'+prioLabel(p)+'</span>'+
      '<a class="btn small call" data-call="'+phone+'" href="tel:+1'+phone+'">Call</a>'+
      (compact?'':'<input type="date" value="'+esc(d)+'" data-resched="'+esc(f.id)+'" aria-label="Reschedule"><button class="btn small" data-fu="'+esc(f.id)+'" data-date="1">Move</button>')+
      '<button class="btn small" data-open="'+phone+'" data-lead="'+phone+'">Open</button>'+
      '<button class="btn small primary" data-done="'+esc(f.id)+'">Done</button>'+
    '</div>';
  }).join('');
}
function paintFu(){
  var b=fuBuckets();
  var tabs=[['overdue','Overdue',b.over.length],['today','Today',b.due.length],['upcoming','Upcoming',b.later.length],['done','Completed',b.done.length]];
  var list = fuTab==='overdue'?b.over : fuTab==='today'?b.due : fuTab==='upcoming'?b.later : b.done;
  $('#v-fu').innerHTML =
    '<div class="chips">'+tabs.map(function(t){return '<button class="chip" data-futab="'+t[0]+'" aria-pressed="'+(fuTab===t[0])+'">'+t[1]+' '+t[2]+'</button>';}).join('')+'</div>'+
    '<div class="card">'+(fuTab==='done'
      ? (b.done.length? b.done.slice(0,60).map(function(f){return '<div class="fu"><div class="who"><b>'+esc(fuName(f))+'</b><div class="due">'+(f.status==='cancelled'?'Cancelled':'Completed')+' &middot; was due '+esc(fuDate(f))+'</div></div></div>';}).join('') : '<p class="empty">Nothing completed yet.</p>')
      : fuRows(list,false))+'</div>'+
    '<p class="note">A follow-up is only completed when you press Done. Opening a lead or tapping Call never marks it done.</p>';
}

/* ---------- leads ---------- */
function filtered(){
  return DATA.filter(function(l){
    var s=st(dg(l.p)), p=effPrio(l);
    if(fGroup!=='all' && l.g!==fGroup) return false;
    if(fStatus!=='all' && (s.status||'new')!==fStatus) return false;
    if(fPrio!=='all' && p!==fPrio) return false;
    if(fFu!=='all'){
      var d=s.next_action_date||'';
      if(fFu==='none' && d) return false;
      if(fFu==='overdue' && !(d && d<today())) return false;
      if(fFu==='today' && d!==today()) return false;
      if(fFu==='week' && !(d && d>=today() && d<=new Date(Date.now()+7*864e5).toISOString().slice(0,10))) return false;
    }
    if(fContact!=='all'){
      var lc=s.last_contact_date||'';
      if(fContact==='never' && lc) return false;
      if(fContact==='week' && !(lc && lc>=new Date(Date.now()-7*864e5).toISOString().slice(0,10))) return false;
      if(fContact==='month' && !(lc && lc>=new Date(Date.now()-30*864e5).toISOString().slice(0,10))) return false;
    }
    if(term){
      var hay=(l.n+' '+l.c+' '+l.p+' '+l.k+' '+(s.email||'')+' '+(s.contact_name||'')).toLowerCase();
      if(hay.indexOf(term)===-1) return false;
    }
    return true;
  });
}
function paintLeads(){
  var list=filtered();
  var groups=[['all','All'],['A_CALL_FIRST','No site'],['B_DEAD_SITE','Dead site'],['C_CHECK','Check'],['D_SKIP','Has site']];
  $('#v-leads').innerHTML =
    '<div class="searchrow"><input class="f" id="q" type="search" placeholder="Search name, company, phone or email" value="'+esc(term)+'" aria-label="Search leads"></div>'+
    '<div class="filters">'+
      sel('f-status','Status',[['all','Any status']].concat(STATUSES),fStatus)+
      sel('f-prio','Priority',[['all','Any priority'],['high','Hot'],['medium','Warm'],['low','Cold']],fPrio)+
      sel('f-fu','Follow-up',[['all','Any date'],['overdue','Overdue'],['today','Today'],['week','Next 7 days'],['none','None set']],fFu)+
      sel('f-contact','Last contact',[['all','Any time'],['never','Never'],['week','Last 7 days'],['month','Last 30 days']],fContact)+
    '</div>'+
    '<div class="chips">'+groups.map(function(g){return '<button class="chip" data-group="'+g[0]+'" aria-pressed="'+(fGroup===g[0])+'">'+g[1]+'</button>';}).join('')+'</div>'+
    '<p class="note">'+list.length+' shown of '+DATA.length+'</p>'+
    '<ul class="leads">'+list.map(function(l){
      var s=st(dg(l.p)), p=effPrio(l);
      return '<li>'+
        '<div class="who"><b>'+esc(l.n)+'</b><span class="m">'+esc(l.c)+' &middot; '+esc(l.k)+' &middot; '+esc(l.r)+' from '+esc(l.v)+(s.last_contact_date?' &middot; last contact '+esc(s.last_contact_date):'')+'</span></div>'+
        '<span class="pill p-'+p+'">'+prioLabel(p)+'</span>'+
        '<span class="pill st-'+esc(s.status||'new')+'">'+statusLabel(s.status||'new')+'</span>'+
        '<a class="btn small call" data-call="'+dg(l.p)+'" href="tel:+1'+dg(l.p)+'">Call</a>'+
        (l.d?'<a class="btn small" href="'+esc(l.d)+'" target="_blank" rel="noopener">Demo</a>':'')+
        '<button class="btn small primary" data-lead="'+dg(l.p)+'">Log</button>'+
      '</li>';
    }).join('')+'</ul>';
  var q=$('#q');
  q.addEventListener('input',function(){ term=q.value.trim().toLowerCase(); paintLeads(); var n=$('#q'); n.focus(); n.setSelectionRange(n.value.length,n.value.length); });
}
function sel(id,label,opts,cur){
  return '<select class="f" id="'+id+'" aria-label="'+label+'">'+opts.map(function(o){
    return '<option value="'+o[0]+'"'+(cur===o[0]?' selected':'')+'>'+o[1]+'</option>';
  }).join('')+'</select>';
}

/* ---------- board ---------- */
function paintBoard(){
  var by={}; STATUSES.forEach(function(s){by[s[0]]=[];});
  DATA.forEach(function(l){ var s=st(dg(l.p)); (by[s.status||'new']||by.new).push(l); });
  $('#v-board').innerHTML='<div class="board">'+STATUSES.map(function(s){
    return '<div class="col" data-status="'+s[0]+'"><h3><span>'+s[1]+'</span><span>'+by[s[0]].length+'</span></h3>'+
      by[s[0]].map(function(l){
        var p=effPrio(l);
        return '<div class="card-l" draggable="true" data-phone="'+dg(l.p)+'"><b>'+esc(l.n)+'</b><div class="m">'+esc(l.c)+'</div><div class="m">'+esc(l.p)+'</div><span class="pill p-'+p+'" style="margin-top:5px;display:inline-block">'+prioLabel(p)+'</span></div>';
      }).join('')+'</div>';
  }).join('')+'</div><p class="note">Drag a card to change status. On a phone, open the lead and use the status menu.</p>';
  document.querySelectorAll('.card-l').forEach(function(c){
    c.addEventListener('dragstart',function(e){ e.dataTransfer.setData('text/plain',c.getAttribute('data-phone')); });
  });
  document.querySelectorAll('.col').forEach(function(col){
    col.addEventListener('dragover',function(e){e.preventDefault();col.classList.add('over');});
    col.addEventListener('dragleave',function(){col.classList.remove('over');});
    col.addEventListener('drop',function(e){
      e.preventDefault(); col.classList.remove('over');
      var phone=e.dataTransfer.getData('text/plain'), stt=col.getAttribute('data-status'), s=LEADS[phone];
      if(!s||!s.id) return;
      s.status=stt;
      api({action:'saveLead',id:s.id,status:stt}).then(function(r){ if(r.ok){ ACTS.unshift({type:'status',detail:'to '+stt,lead_phone:phone,at:new Date().toISOString()}); paintBoard(); } });
    });
  });
}

/* ---------- activity ---------- */
function paintAct(){
  var items=[];
  CALLS.forEach(function(c){ items.push({at:c.called_at,type:'call',c:c}); });
  ACTS.forEach(function(a){ items.push({at:a.at,type:a.type,a:a}); });
  items.sort(function(x,y){ return String(y.at||'').localeCompare(String(x.at||'')); });
  $('#v-act').innerHTML='<div class="card"><h2>Everything, newest first</h2>'+
    (items.length? '<ul class="tl">'+items.slice(0,120).map(function(i){
      var d=new Date(i.at); var when=isNaN(d)?'':d.toLocaleDateString('en-US',{month:'short',day:'numeric'})+' '+d.toLocaleTimeString('en-US',{hour:'numeric',minute:'2-digit'});
      if(i.type==='call'){
        var c=i.c;
        return '<li><div class="t">'+esc(when)+' &middot; call</div><div class="d"><b>'+esc(c.lead_name)+'</b> &middot; '+esc(c.outcome)+(c.recording_url?'<span class="badge">audio</span>':'')+(c.transcript?'<span class="badge">transcript</span>':'')+(c.notes?'<br>'+esc(String(c.notes).slice(0,160)):'')+'</div></li>';
      }
      return '<li><div class="t">'+esc(when)+' &middot; '+esc(i.type)+'</div><div class="d"><b>'+esc(i.a.lead_name||'')+'</b> '+(i.a.detail?'&middot; '+esc(String(i.a.detail).slice(0,160)):'')+'</div></li>';
    }).join('')+'</ul>' : '<p class="empty">No activity yet.</p>')+'</div>';
}

/* ---------- settings ---------- */
function paintSet(){
  var recs=CALLS.filter(function(c){return c.recording_url;}).length;
  $('#v-set').innerHTML=
    '<div class="card"><h2>Data</h2><p style="margin:8px 0 0;font-size:14px">'+DATA.length+' leads in the sheet, '+Object.keys(LEADS).length+' lead records in the database, '+CALLS.length+' calls, '+ACTS.length+' activity entries, '+recs+' calls with audio.</p>'+
    '<p style="margin:10px 0 0"><a class="btn small" href="lead-sheet.csv" download>Download the lead sheet</a></p></div>'+
    '<div class="card"><h2>How this works</h2><p style="margin:8px 0 0;font-size:13.5px;color:var(--muted)">The lead list is baked in from the 1 December browser scrub. Everything you type is saved to the Base44 database through one backend function, so it survives a refresh and a new phone.</p></div>'+
    '<div class="card"><h2>Known limits</h2><ul style="margin:8px 0 0;padding-left:18px;font-size:13.5px;color:var(--muted);line-height:1.65">'+
      '<li>Google Voice has no public API. The green Call button uses a tel: link on a phone and opens the Google Voice web app with the number filled in on desktop. Neither can dial by itself, and neither marks a call done.</li>'+
      '<li>Recording uses the browser microphone, so it captures the room only. Put the call on speaker. Audio over about 500KB is not stored, it downloads instead.</li>'+
      '<li>Transcription is a paste field. No speech to text engine is wired in, so nothing is invented.</li>'+
      '<li>This page uses a shared key in the source, not a login. Do not store anything here you would not want a stranger with the link to read.</li>'+
    '</ul></div>';
}

/* ---------- sheet / timeline ---------- */
function timelineFor(phone){
  var items=[];
  CALLS.filter(function(c){return dg(c.phone)===phone;}).forEach(function(c){ items.push({at:c.called_at,kind:'call',c:c}); });
  ACTS.filter(function(a){return a.lead_phone===phone;}).forEach(function(a){ items.push({at:a.at,kind:a.type,a:a}); });
  items.sort(function(x,y){ return String(y.at||'').localeCompare(String(x.at||'')); });
  if(!items.length) return '<li><div class="d" style="color:var(--muted)">Nothing yet. Log the first call and this fills in.</div></li>';
  return items.slice(0,14).map(function(i){
    var d=new Date(i.at); var when=isNaN(d)?'':d.toLocaleDateString('en-US',{month:'short',day:'numeric'});
    if(i.kind==='call'){
      var c=i.c;
      return '<li><div class="t">'+esc(when)+' &middot; call &middot; '+esc(c.outcome)+(c.follow_up_date?' &middot; follow up '+esc(c.follow_up_date):'')+'</div>'+
        '<div class="d">'+(c.notes?esc(String(c.notes).slice(0,200)):'no note')+
        (c.recording_url?'<span class="badge">audio</span>':'')+(c.transcript?'<span class="badge">transcript</span>':'')+
        (c.ai_summary?'<br><span style="color:var(--muted)">'+esc(String(c.ai_summary).slice(0,180))+'</span>':'')+'</div></li>';
    }
    return '<li><div class="t">'+esc(when)+' &middot; '+esc(i.kind)+'</div><div class="d">'+esc(String(i.a.detail||'').slice(0,200))+'</div></li>';
  }).join('');
}
function openLead(phone){
  var l=leadByPhone(phone); if(!l) return;
  var s=st(phone);
  active=l; outcome=''; audioB64='';
  $('#s-name').textContent=l.n;
  $('#s-meta').textContent=l.p+' · '+l.c+' · '+l.k+' · '+l.e;
  $('#s-status').innerHTML=STATUSES.map(function(x){return '<option value="'+x[0]+'"'+((s.status||'new')===x[0]?' selected':'')+'>'+x[1]+'</option>';}).join('');
  $('#s-prio').innerHTML=PRIOS.map(function(x){return '<option value="'+x[0]+'"'+(effPrio(l)===x[0]?' selected':'')+'>'+x[1]+'</option>';}).join('');
  $('#s-tl').innerHTML=timelineFor(phone);
  $('#s-dur').value=''; $('#s-note').value=''; $('#s-next').value=''; $('#s-fu').value='';
  $('#s-transcript').value=''; $('#s-summary').value=''; $('#s-msg').textContent=''; $('#s-msg').className='msg';
  $('#consent').checked=false;
  $('#recaudio').classList.add('hide'); $('#recaudio').removeAttribute('src');
  $('#outcomes').innerHTML=OUTCOMES.map(function(o){return '<button type="button" data-outcome="'+o[0]+'" aria-pressed="false">'+o[1]+'</button>';}).join('');
  $('#s-call').setAttribute('href','tel:+1'+phone);
  $('#s-call').setAttribute('data-call',phone);
  $('#s-gv').setAttribute('href',gvUrl(l.p));
  $('#s-copy').onclick=function(){
    if(navigator.clipboard) navigator.clipboard.writeText(l.p);
    $('#s-msg').className='msg ok'; $('#s-msg').textContent='Number copied: '+l.p;
  };
  $('#sheet').setAttribute('data-open','1');
}
function closeSheet(){ stopRec(); $('#sheet').setAttribute('data-open','0'); }

/* ---------- quick actions ---------- */
function leadOptions(){ return DATA.slice(0,113).map(function(l){return '<option value="'+dg(l.p)+'">'+esc(l.n)+'</option>';}).join(''); }
function openQuick(mode){
  qMode=mode; $('#q-msg').textContent=''; $('#q-msg').className='msg';
  var body='';
  if(mode==='lead'){
    $('#q-title').textContent='Add lead';
    $('#q-sub').textContent='Duplicate phone numbers are refused.';
    body='<label class="f" for="qa-name">Business name</label><input class="f" id="qa-name" placeholder="Business name">'+
      '<div class="grid2"><div><label class="f" for="qa-phone">Phone</label><input class="f" id="qa-phone" inputmode="tel" placeholder="(561) 555-0100"></div>'+
      '<div><label class="f" for="qa-city">City</label><input class="f" id="qa-city" placeholder="West Palm Beach"></div></div>'+
      '<div class="grid2"><div><label class="f" for="qa-niche">Trade</label><input class="f" id="qa-niche" placeholder="hvac"></div>'+
      '<div><label class="f" for="qa-prio">Priority</label><select class="f" id="qa-prio"><option value="high">Hot</option><option value="medium" selected>Warm</option><option value="low">Cold</option></select></div></div>'+
      '<label class="f" for="qa-email">Email (optional)</label><input class="f" id="qa-email" inputmode="email" placeholder="owner@business.com">'+
      '<label class="f" for="qa-notes">Note (optional)</label><textarea class="f" id="qa-notes"></textarea>';
  } else if(mode==='call'){
    $('#q-title').textContent='Log a call'; $('#q-sub').textContent='Pick the business, then log the outcome.';
    body='<label class="f" for="qa-lead">Business</label><select class="f" id="qa-lead">'+leadOptions()+'</select>';
  } else if(mode==='note'){
    $('#q-title').textContent='Add a note'; $('#q-sub').textContent='Notes go on the timeline.';
    body='<label class="f" for="qa-lead">Business</label><select class="f" id="qa-lead">'+leadOptions()+'</select><label class="f" for="qa-note">Note</label><textarea class="f" id="qa-note"></textarea>';
  } else if(mode==='fu'){
    $('#q-title').textContent='Schedule a follow-up'; $('#q-sub').textContent='Sets the lead date and adds it to Follow-ups.';
    body='<label class="f" for="qa-lead">Business</label><select class="f" id="qa-lead">'+leadOptions()+'</select><label class="f" for="qa-date">Date</label><input class="f" id="qa-date" type="date" value="'+today()+'"><label class="f" for="qa-note">What is it for</label><input class="f" id="qa-note" placeholder="Call back about the quote">';
  } else {
    $('#q-title').textContent='Change status'; $('#q-sub').textContent='Recorded on the timeline.';
    body='<label class="f" for="qa-lead">Business</label><select class="f" id="qa-lead">'+leadOptions()+'</select><label class="f" for="qa-status">Status</label><select class="f" id="qa-status">'+STATUSES.map(function(s){return '<option value="'+s[0]+'">'+s[1]+'</option>';}).join('')+'</select>';
  }
  $('#q-body').innerHTML=body;
  $('#quick').setAttribute('data-open','1');
}
function saveQuick(){
  var msg=$('#q-msg'); msg.className='msg'; msg.textContent='Saving...';
  var p;
  if(qMode==='lead'){
    var name=$('#qa-name').value.trim(), phone=$('#qa-phone').value.trim();
    if(!name||!phone){ msg.className='msg err'; msg.textContent='Name and phone are required.'; return; }
    p=api({action:'createLead',business_name:name,phone:phone,city:$('#qa-city').value,niche:$('#qa-niche').value,email:$('#qa-email').value,priority:$('#qa-prio').value,notes:$('#qa-notes').value});
  } else if(qMode==='call'){
    var ph=$('#qa-lead').value; $('#quick').setAttribute('data-open','0'); openLead(ph); return;
  } else if(qMode==='note'){
    var ph2=$('#qa-lead').value, note=$('#qa-note').value.trim();
    if(!note){ msg.className='msg err'; msg.textContent='Write the note first.'; return; }
    var l2=leadByPhone(ph2);
    p=api({action:'addNote',phone:ph2,lead_name:l2?l2.n:'',note:note});
  } else if(qMode==='fu'){
    var ph3=$('#qa-lead').value, d=$('#qa-date').value;
    if(!d){ msg.className='msg err'; msg.textContent='Pick a date.'; return; }
    var l3=leadByPhone(ph3), s3=LEADS[ph3];
    if(!s3||!s3.id){ msg.className='msg err'; msg.textContent='That lead has no database record yet.'; return; }
    p=api({action:'createFollowUp',lead_id:s3.id,due_at:d+'T12:00:00-05:00',notes:$('#qa-note').value});
  } else {
    var ph4=$('#qa-lead').value, stt=$('#qa-status').value, s4=LEADS[ph4];
    if(!s4||!s4.id){ msg.className='msg err'; msg.textContent='That lead has no database record yet.'; return; }
    s4.status=stt;
    p=api({action:'saveLead',id:s4.id,status:stt});
  }
  p.then(function(r){
    if(!r.ok){ msg.className='msg err'; msg.textContent=r.error||'Did not save.'; return; }
    msg.className='msg ok'; msg.textContent='Saved.';
    load().then(function(){ setTimeout(function(){ $('#quick').setAttribute('data-open','0'); go(view); },500); });
  }).catch(function(){ msg.className='msg err'; msg.textContent='No connection. Try again.'; });
}

/* ---------- delegated clicks ---------- */
document.addEventListener('click',function(e){
  var ca=e.target.closest('[data-call]');
  if(ca){ if(handleCall(ca)) e.preventDefault(); return; }
  var o=e.target.closest('[data-lead]');
  if(o){ openLead(o.getAttribute('data-lead')); return; }
  var dv=e.target.closest('[data-view]');
  if(dv){ go(dv.getAttribute('data-view')); return; }
  var qb=e.target.closest('[data-quick]');
  if(qb){ $('#qmenu').setAttribute('data-open','0'); openQuick(qb.getAttribute('data-quick')); return; }
  var oc=e.target.closest('[data-outcome]');
  if(oc){ outcome=oc.getAttribute('data-outcome'); document.querySelectorAll('[data-outcome]').forEach(function(b){b.setAttribute('aria-pressed',b===oc?'true':'false');}); return; }
  var ft=e.target.closest('[data-futab]');
  if(ft){ fuTab=ft.getAttribute('data-futab'); paintFu(); return; }
  var gb=e.target.closest('[data-group]');
  if(gb){ fGroup=gb.getAttribute('data-group'); paintLeads(); return; }
  var dn=e.target.closest('[data-done]');
  if(dn){
    var id=dn.getAttribute('data-done'); dn.disabled=true; dn.textContent='Saving';
    api({action:'completeFollowUp',id:id}).then(function(r){
      if(r.ok){ refreshData().then(function(){ go(view); }); }
      else { dn.disabled=false; dn.textContent='Done'; }
    });
    return;
  }
  var mv=e.target.closest('[data-fu]');
  if(mv){
    var cid=mv.getAttribute('data-fu');
    var inp=document.querySelector('[data-resched="'+cid+'"]');
    if(!inp||!inp.value) return;
    mv.disabled=true;
    api({action:'rescheduleFollowUp',id:cid,due_at:inp.value+'T12:00:00-05:00'}).then(function(r){
      mv.disabled=false;
      if(r.ok){ refreshData().then(function(){ paintFu(); }); }
    });
    return;
  }
});
$('#fab').addEventListener('click',function(){ var m=$('#qmenu'); m.setAttribute('data-open', m.getAttribute('data-open')==='1'?'0':'1'); });
$('#pend-x').addEventListener('click',function(){ pendSet(null); });
$('#q-cancel').addEventListener('click',function(){ $('#quick').setAttribute('data-open','0'); });
$('#q-save').addEventListener('click',saveQuick);
$('#quick').addEventListener('click',function(e){ if(e.target===this) this.setAttribute('data-open','0'); });
$('#s-cancel').addEventListener('click',closeSheet);
$('#sheet').addEventListener('click',function(e){ if(e.target===this) closeSheet(); });

/* ---------- filters ---------- */
document.addEventListener('change',function(e){
  var t=e.target;
  if(t.id==='f-status'){ fStatus=t.value; paintLeads(); }
  if(t.id==='f-prio'){ fPrio=t.value; paintLeads(); }
  if(t.id==='f-fu'){ fFu=t.value; paintLeads(); }
  if(t.id==='f-contact'){ fContact=t.value; paintLeads(); }
  if(t.id==='s-status' && active){
    var ph=dg(active.p), s=LEADS[ph];
    if(s&&s.id){ s.status=t.value; api({action:'saveLead',id:s.id,status:t.value}); }
  }
  if(t.id==='s-prio' && active){
    var ph2=dg(active.p), s2=LEADS[ph2];
    if(s2&&s2.id){ s2.priority=t.value; s2.priority_locked=true; api({action:'saveLead',id:s2.id,priority:t.value,priority_locked:true}); }
  }
});

$('#draftbtn').addEventListener('click',function(){
  var note=$('#s-note').value.trim(), next=$('#s-next').value.trim();
  var oc=outcome?outcome.replace('_',' '):'call', parts=['Outcome: '+oc+'.'];
  if(note) parts.push('Said: '+note);
  if(next) parts.push('Next: '+next);
  $('#s-summary').value=parts.join(' ');
});

$('#s-save').addEventListener('click',function(){
  if(!active) return;
  if(!outcome){ $('#s-msg').className='msg err'; $('#s-msg').textContent='Pick an outcome first.'; return; }
  var btn=this; btn.disabled=true; $('#s-msg').className='msg'; $('#s-msg').textContent='Saving...';
  api({action:'logCall',lead_name:active.n,phone:active.p,outcome:outcome,
    talk_seconds:Number($('#s-dur').value)||0,notes:$('#s-note').value,
    next_action:$('#s-next').value,follow_up_date:$('#s-fu').value,
    lead_id:(st(dg(active.p))||{}).id||'',transcript:$('#s-transcript').value,
    ai_summary:$('#s-summary').value,consent_given:$('#consent').checked===true,
    recording_url:audioB64?'local-recording':''}).then(function(r){
    btn.disabled=false;
    if(!r.ok){ $('#s-msg').className='msg err'; $('#s-msg').textContent=r.error||'Did not save.'; return; }
    var call=r.call||{};
    if(audioB64){ api({action:'saveCall',id:call.id,recording_url:audioB64.slice(0,700000)}); }
    if(!r.duplicate) CALLS.unshift(call);
    var s=st(dg(active.p));
    s.status=({answered:'contacted',callback:'follow_up',interested:'interested',not_interested:'not_interested',voicemail:'attempted',no_answer:'attempted',busy:'attempted',wrong_number:'closed_lost'})[outcome]||'attempted';
    s.last_contact_date=today();
    pendSet(null);
    $('#s-msg').className='msg ok'; $('#s-msg').textContent=r.duplicate?'Already logged that one.':'Saved.';
    setTimeout(function(){ closeSheet(); refreshData().then(function(){ go(view); }); },700);
  }).catch(function(){ btn.disabled=false; $('#s-msg').className='msg err'; $('#s-msg').textContent='No connection. Try again.'; });
});

/* ---------- recorder ---------- */
function stopRec(){
  if(recorder && recorder.state!=='inactive'){ try{recorder.stop();}catch(e){} }
  if(recTimer){ clearInterval(recTimer); recTimer=null; }
  $('#recwrap').classList.remove('on'); $('#recbtn').textContent='Record';
}
$('#recbtn').addEventListener('click',function(){
  if(recorder && recorder.state==='recording'){ stopRec(); return; }
  if(!$('#consent').checked){ $('#recnote').textContent='Tick the consent box first. Recording someone without it is not a risk worth taking.'; return; }
  if(!navigator.mediaDevices||!window.MediaRecorder){ $('#recnote').textContent='This browser cannot record audio.'; return; }
  navigator.mediaDevices.getUserMedia({audio:true}).then(function(stream){
    chunks=[]; recSecs=0; recorder=new MediaRecorder(stream);
    recorder.ondataavailable=function(e){ if(e.data.size) chunks.push(e.data); };
    recorder.onstop=function(){
      stream.getTracks().forEach(function(t){t.stop();});
      var blob=new Blob(chunks,{type:'audio/webm'}), url=URL.createObjectURL(blob), a=$('#recaudio');
      a.src=url; a.classList.remove('hide');
      var fr=new FileReader();
      fr.onload=function(){
        audioB64=fr.result;
        var kb=Math.round(blob.size/1024);
        $('#recnote').textContent = kb>500 ? 'Recorded '+kb+'KB. Too big to store with the call, download it and keep the file.' : 'Recorded '+kb+'KB, stored with this call.';
        if(kb>500){ var dl=document.createElement('a'); dl.href=url; dl.download=(active?active.n:'call')+'-'+today()+'.webm'; dl.textContent='Download audio'; dl.className='btn small'; dl.style.marginTop='8px'; $('#recwrap').appendChild(dl); }
      };
      fr.readAsDataURL(blob);
    };
    recorder.start(); $('#recwrap').classList.add('on'); $('#recbtn').textContent='Stop';
    recTimer=setInterval(function(){
      recSecs++; $('#rectime').textContent=Math.floor(recSecs/60)+':'+String(recSecs%60).padStart(2,'0');
      if(recSecs>=180) stopRec();
    },1000);
  }).catch(function(){ $('#recnote').textContent='Microphone blocked. Allow it in the browser and try again.'; });
});

/* ---------- boot ---------- */
function applyData(r){
  if(!r||!r.ok) return;
  DATA=(r.leads||[]).map(function(l){ return {n:l.n,p:l.p,c:l.c,niche:l.niche,ev:l.ev,demo:l.demo,rating:l.rating,reviews:l.reviews,g:l.g}; });
  LEADS={}; LEADBYID={};
  (r.leads||[]).forEach(function(l){ LEADS[dg(l.p)]=l; LEADBYID[l.id]=l; });
  CALLS=r.calls||[]; ACTS=r.activities||[];
  $('#topstat').textContent=DATA.length+' leads · '+CALLS.length+' calls';
}
function refreshData(){
  return api({action:'list'}).then(applyData).then(function(){
    return api({action:'listFollowUps'});
  }).then(function(r2){ if(r2&&r2.ok) FUS=r2.followUps||[]; }).catch(function(){});
}
function load(){ return refreshData(); }
function showGate(){
  var side=document.querySelector('.side'); if(side) side.style.display='none';
  var mb=document.getElementById('mbar'); if(mb) mb.style.display='none';
  var ts=document.getElementById('topstat'); if(ts) ts.textContent='Locked';
  var v=document.getElementById('v-dash'); if(!v) return; v.className='view';
  v.innerHTML='<div class="card" style="max-width:420px;margin:36px auto;padding:20px">'
   +'<h2 style="margin-bottom:10px">Sign in</h2>'
   +'<p class="note" style="margin-bottom:12px">This CRM holds customer data. Enter your access code.</p>'
   +'<input id="pw" type="password" autocomplete="current-password" placeholder="Access code" style="width:100%;min-height:48px;padding:0 12px;border:1px solid #C9B6EC;border-radius:10px;font-size:16px">'
   +'<div class="msg" id="pwmsg" style="margin-top:8px;min-height:18px"></div>'
   +'<button class="btn primary" id="pwg" type="button" style="width:100%;margin-top:8px;min-height:48px">Unlock</button></div>';
  var submit=function(){
    var el=document.getElementById('pw'), m=document.getElementById('pwmsg');
    if(!el) return; m.textContent='Checking...';
    api({action:'login',passcode:el.value,label:(navigator.platform||'browser')}).then(function(r){
      if(r&&r.ok&&r.session){ try{localStorage.setItem('crm_session',r.session);}catch(e){} location.reload(); }
      else { m.textContent='Wrong code.'; }
    });
  };
  document.getElementById('pwg').onclick=submit;
  document.getElementById('pw').addEventListener('keydown',function(e){ if(e.key==='Enter') submit(); });
}
function boot(){ if(!SESSION){ return showGate(); } paintNav(); paintPend(); go('dash'); load().then(function(){ go(view); }); }
boot();
</script>
</body>
</html>
"""

open('index-new.html', 'w', encoding='utf-8').write(TEMPLATE)
print('wrote index-new.html', len(TEMPLATE), 'bytes | leads:', len(leads))
