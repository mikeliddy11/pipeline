import csv, json, html, re

rows = list(csv.DictReader(open('lead-sheet.csv', encoding='utf-8')))
leads = []
for r in rows:
    leads.append({
        'n': r['business_name'], 'p': r['phone'], 'c': r['city'], 'k': r['niche'],
        'e': r['evidence'], 's': r['site_found'] or '', 'r': r['google_rating'],
        'v': r['review_count'], 'd': r['demo_url'] or '', 'g': r['priority'],
    })
DATA = json.dumps(leads, ensure_ascii=False)

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pipeline CRM</title>
<meta name="description" content="Lead pipeline and call log for Palm Beach County trades.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%2313294B'/%3E%3Ctext x='16' y='22' font-family='Arial' font-size='16' fill='%23fff' text-anchor='middle'%3EP%3C/text%3E%3C/svg%3E">
<style>
:root{--paper:#F6F7F9;--card:#fff;--ink:#11161C;--muted:#5C6672;--navy:#13294B;--line:#E3E6EA;--blue:#1E5AA8;--red:#B3261E;--green:#1B6B3A;--amber:#8A5A00}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
a{color:inherit}
h1,h2,h3{margin:0;letter-spacing:-.02em}
button{font-family:inherit}
.top{background:var(--navy);color:#fff;position:sticky;top:0;z-index:40}
.top-in{max-width:1120px;margin:0 auto;padding:12px 16px;display:flex;align-items:center;justify-content:space-between;gap:12px}
.brand{font-weight:600;font-size:15px;letter-spacing:.02em}
.brand span{opacity:.65;font-weight:400}
.wrap{max-width:1120px;margin:0 auto;padding:0 16px 90px}
nav.tabs{display:none}
@media(min-width:760px){
  nav.tabs{display:flex;gap:2px;max-width:1120px;margin:0 auto;padding:0 16px;background:var(--navy)}
  nav.tabs button{background:transparent;border:0;color:#B9C4D4;padding:11px 14px;font-size:13.5px;cursor:pointer;border-bottom:2px solid transparent}
  nav.tabs button[aria-selected="true"]{color:#fff;border-bottom-color:#fff}
  .mobilebar{display:none!important}
}
.mobilebar{position:fixed;bottom:0;left:0;right:0;background:#fff;border-top:1px solid var(--line);display:grid;grid-template-columns:repeat(6,1fr);z-index:45;padding-bottom:env(safe-area-inset-bottom)}
.mobilebar button{background:none;border:0;padding:9px 2px 8px;font-size:10.5px;color:var(--muted);cursor:pointer;min-height:52px}
.mobilebar button[aria-selected="true"]{color:var(--navy);font-weight:600}
.tiles{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin:16px 0 4px}
@media(min-width:700px){.tiles{grid-template-columns:repeat(5,1fr);gap:10px}}
.tile{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:12px}
.tile .k{display:block;font-size:10.5px;letter-spacing:.07em;text-transform:uppercase;color:var(--muted)}
.tile .v{display:block;font-size:24px;font-weight:600;margin-top:2px}
.tile.warn .v{color:var(--red)}
.tile.good .v{color:var(--green)}
.panel{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:14px;margin-top:14px}
.panel h2{font-size:14px;text-transform:uppercase;letter-spacing:.07em;color:var(--muted);font-weight:600}
.bars{display:flex;align-items:flex-end;gap:6px;height:96px;margin-top:14px}
.bar{flex:1;background:var(--navy);border-radius:2px 2px 0 0;min-height:2px;position:relative}
.bar span{position:absolute;bottom:-18px;left:0;right:0;text-align:center;font-size:9.5px;color:var(--muted)}
.searchrow{display:flex;gap:8px;margin:14px 0 6px}
#q{flex:1;min-height:46px;padding:11px 13px;font:inherit;font-size:16px;border:1px solid var(--line);border-radius:6px;background:#fff}
#q:focus{outline:2px solid var(--blue);outline-offset:1px}
.chips{display:flex;gap:6px;overflow-x:auto;padding:6px 0 2px}
.chip{flex:0 0 auto;min-height:36px;padding:0 13px;border:1px solid var(--line);background:#fff;border-radius:999px;font-size:12.5px;color:var(--muted);cursor:pointer}
.chip[aria-pressed="true"]{background:var(--navy);border-color:var(--navy);color:#fff}
ul.leads{list-style:none;margin:10px 0 0;padding:0}
ul.leads li{display:flex;align-items:center;gap:10px;padding:11px 0;border-bottom:1px solid var(--line);flex-wrap:wrap}
ul.leads li .who{flex:1 1 210px;min-width:0}
ul.leads li .who b{display:block;font-size:15px;font-weight:600}
ul.leads li .who .m{display:block;font-size:12.5px;color:var(--muted);margin-top:2px}
.pill{font-size:10.5px;text-transform:uppercase;letter-spacing:.05em;padding:3px 8px;border-radius:999px;border:1px solid var(--line);color:var(--muted);white-space:nowrap}
.pill.st-new{background:#EEF2F8;color:#2A4C7D;border-color:#D6E0EE}
.pill.st-attempted,.pill.st-contacted{background:#FFF6E5;color:var(--amber);border-color:#F2E0BC}
.pill.st-interested,.pill.st-qualified{background:#E9F5EE;color:var(--green);border-color:#CBE6D6}
.pill.st-not_interested,.pill.st-closed_lost{background:#FDEDEC;color:var(--red);border-color:#F5CFCC}
.pill.st-closed_won{background:#E9F5EE;color:var(--green);border-color:#9BD0AE;font-weight:600}
.btn{min-height:44px;padding:0 16px;border-radius:6px;border:1px solid var(--line);background:#fff;font-size:14px;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:6px}
.btn.primary{background:var(--navy);color:#fff;border-color:var(--navy)}
.btn.ghost{background:transparent}
.btn.call{background:#1B6B3A;color:#fff;border-color:#1B6B3A;font-weight:600;text-decoration:none;gap:7px}
.btn.call:hover{background:#155630}
.btn.gvout{color:#1B6B3A;border-color:#BFD9C8;font-weight:600}
.pend{position:sticky;top:0;z-index:30;background:#E9F5EE;border-bottom:1px solid #BFD9C8;padding:9px 16px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;font-size:13.5px}
.pend .btn{min-height:36px;padding:0 12px;font-size:12.5px}
.btn.small{min-height:38px;padding:0 12px;font-size:12.5px}
.board{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(230px,1fr);gap:10px;overflow-x:auto;padding:14px 0 8px}
.col{background:#EEF1F5;border:1px solid var(--line);border-radius:8px;padding:10px;min-height:120px}
.col h3{font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin-bottom:8px;display:flex;justify-content:space-between}
.card{background:#fff;border:1px solid var(--line);border-radius:6px;padding:9px;margin-bottom:8px;cursor:grab;font-size:13px}
.card b{display:block;font-size:13.5px}
.card .m{color:var(--muted);font-size:11.5px}
.col.over{outline:2px dashed var(--blue);outline-offset:-3px}
.empty{color:var(--muted);font-size:13.5px;padding:18px 0}
.sheet{position:fixed;inset:0;background:rgba(12,20,32,.45);display:none;z-index:60;align-items:flex-end;justify-content:center}
.sheet[data-open="1"]{display:flex}
.sheet-in{background:#fff;width:100%;max-width:560px;max-height:92vh;overflow:auto;border-radius:12px 12px 0 0;padding:18px 18px calc(18px + env(safe-area-inset-bottom))}
@media(min-width:700px){.sheet{align-items:center}.sheet-in{border-radius:12px}}
.sheet h3{font-size:18px}
.sheet .sub{color:var(--muted);font-size:13px;margin:3px 0 14px}
.grid2{display:grid;gap:10px}
@media(min-width:560px){.grid2{grid-template-columns:1fr 1fr}}
label.f{display:block;font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin:12px 0 4px}
input.f,select.f,textarea.f{width:100%;min-height:44px;padding:10px 12px;font:inherit;font-size:15px;border:1px solid var(--line);border-radius:6px;background:#fff;color:var(--ink)}
textarea.f{min-height:74px;resize:vertical}
.outcomes{display:grid;grid-template-columns:repeat(2,1fr);gap:6px;margin-top:6px}
.outcomes button{min-height:44px;border:1px solid var(--line);background:#fff;border-radius:6px;font-size:13px;cursor:pointer}
.outcomes button[aria-pressed="true"]{background:var(--navy);color:#fff;border-color:var(--navy)}
.rec{display:flex;align-items:center;gap:10px;margin-top:8px;flex-wrap:wrap}
.rec .dot{width:10px;height:10px;border-radius:50%;background:#C9CFD8}
.rec.on .dot{background:#D93025;animation:pulse 1.2s infinite}
@keyframes pulse{50%{opacity:.35}}
.msg{font-size:13px;margin-top:10px;min-height:18px}
.msg.ok{color:var(--green)}.msg.err{color:var(--red)}
.hist{margin:12px 0 0;font-size:12.5px;color:var(--muted)}
.hist .h{padding:6px 0;border-top:1px solid var(--line)}
.hist b{color:var(--ink)}
.foot{display:flex;gap:8px;margin-top:16px}
.foot .btn{flex:1}
table.act{width:100%;border-collapse:collapse;font-size:13.5px;margin-top:10px}
table.act th{text-align:left;font-size:10.5px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);padding:6px 8px 6px 0;border-bottom:1px solid var(--line)}
table.act td{padding:8px 8px 8px 0;border-bottom:1px solid var(--line);vertical-align:top}
.fu{display:flex;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid var(--line);flex-wrap:wrap}
.fu .who{flex:1 1 200px}
.fu .due{font-size:12px;color:var(--muted)}
.fu.late .due{color:var(--red);font-weight:600}
.hide{display:none!important}
.note{font-size:12.5px;color:var(--muted);margin-top:8px}
</style>
</head>
<body>
<div class="top">
  <div class="top-in">
    <div class="brand">Pipeline <span>Palm Beach County</span></div>
    <div id="topstat" style="font-size:12.5px;opacity:.8"></div>
  </div>
  <nav class="tabs" role="tablist" id="tabs"></nav>
</div>
<div id="pend" class="pend hide"><span id="pend-txt"></span><button class="btn small primary" id="pend-log" type="button">Log it</button><button class="btn small ghost" id="pend-x" type="button">Not now</button></div>
<div class="wrap">
  <section id="v-dash" class="view"></section>
  <section id="v-leads" class="view hide"></section>
  <section id="v-board" class="view hide"></section>
  <section id="v-fu" class="view hide"></section>
  <section id="v-act" class="view hide"></section>
  <section id="v-set" class="view hide"></section>
</div>
<div class="mobilebar" id="mbar"></div>

<div class="sheet" id="sheet" data-open="0" role="dialog" aria-modal="true" aria-labelledby="s-name">
  <div class="sheet-in">
    <h3 id="s-name">Business</h3>
    <p class="sub" id="s-meta"></p>
    <div style="display:flex;gap:8px;margin:2px 0 6px;flex-wrap:wrap">
      <a class="btn call" id="s-call" href="#"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true" style="width:14px;height:14px"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.2a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>Call</a>
      <a class="btn gvout" id="s-gv" href="#" target="_blank" rel="noopener">Open in Google Voice</a>
      <button class="btn small ghost" type="button" id="s-copy">Copy number</button>
    </div>
    <div class="hist" id="s-hist"></div>

    <label class="f">Outcome</label>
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

<script>
var DATA = __DATA__;
var API = 'https://jarvis-3f05e00a.base44.app/functions/crm';
var TOKEN = 'mike-calls-7Qx4h2Vb9Lz';
var STATUSES = [['new','New'],['attempted','Attempted'],['contacted','Contacted'],['interested','Interested'],['follow_up','Follow-up'],['qualified','Qualified'],['not_interested','Not interested'],['closed_won','Won'],['closed_lost','Lost']];
var OUTCOMES = [['answered','Connected'],['voicemail','Voicemail'],['no_answer','No answer'],['busy','Busy'],['callback','Call back'],['wrong_number','Wrong number'],['interested','Interested'],['not_interested','Not interested']];
var VIEWS = [['dash','Dashboard'],['leads','Leads'],['board','Pipeline'],['fu','Follow-ups'],['act','Activity'],['set','Settings']];
var LEADS = {}, CALLS = [], view = 'dash', filter = 'all', term = '', active = null, outcome = '', recorder = null, chunks = [], recTimer = null, recSecs = 0, audioB64 = '';

function $(s){return document.querySelector(s);}
function dg(p){return String(p||'').replace(/\D/g,'').slice(-10);}
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function today(){var d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');}
function api(payload){
  payload.token = TOKEN;
  return fetch(API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)}).then(function(r){return r.json();});
}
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
function leadState(l){
  var s = LEADS[dg(l.p)] || {};
  return {status:s.status||'new', priority:s.priority||'medium', last:s.last_contact_date||'', next:s.next_action||'', nextDate:s.next_action_date||'', id:s.id||'', notes:s.notes||''};
}

/* ---------- nav ---------- */
function paintNav(){
  var t = VIEWS.map(function(v){return '<button role="tab" data-view="'+v[0]+'" aria-selected="'+(view===v[0])+'">'+v[1]+'</button>';}).join('');
  $('#tabs').innerHTML = t;
  $('#mbar').innerHTML = VIEWS.map(function(v){return '<button data-view="'+v[0]+'" aria-selected="'+(view===v[0])+'">'+v[1]+'</button>';}).join('');
}
function go(v){
  view = v; paintNav();
  var ts=document.getElementById('topstat'); if(ts) ts.textContent = DATA.length+' leads \u00b7 '+CALLS.length+' calls';
  VIEWS.forEach(function(x){ $('#v-'+x[0]).classList.toggle('hide', x[0]!==v); });
  if(v==='dash') paintDash();
  if(v==='leads') paintLeads();
  if(v==='board') paintBoard();
  if(v==='fu') paintFu();
  if(v==='act') paintAct();
  if(v==='set') paintSet();
  window.scrollTo(0,0);
}
document.addEventListener('click',function(e){
  var b = e.target.closest('[data-view]');
  if(b){ go(b.getAttribute('data-view')); }
});

/* ---------- dashboard ---------- */
function dueBuckets(){
  var t = today(), over = [], due = [], later = [];
  CALLS.forEach(function(c){
    if(!c.follow_up_date || c.follow_up_done) return;
    if(c.follow_up_date < t) over.push(c);
    else if(c.follow_up_date === t) due.push(c);
    else later.push(c);
  });
  return {over:over, due:due, later:later};
}
function paintDash(){
  var b = dueBuckets();
  var called = {};
  CALLS.forEach(function(c){ called[dg(c.phone)] = 1; });
  var touched = Object.keys(called).length;
  var interested = CALLS.filter(function(c){return c.outcome==='interested';}).length;
  $('#v-dash').innerHTML =
    '<div class="tiles">'+
      tile('Leads', DATA.length, '')+
      tile('Call first', DATA.filter(function(l){return l.g==='A_CALL_FIRST';}).length, '')+
      tile('Called', touched, touched?'good':'')+
      tile('Overdue', b.over.length, b.over.length?'warn':'')+
      tile('Due today', b.due.length, b.due.length?'warn':'')+
    '</div>'+
    '<div class="panel"><h2>Calls logged</h2>'+ chart() +'</div>'+
    '<div class="panel"><h2>Needs you now</h2>'+ fuList(b.over.concat(b.due)) +'</div>'+
    '<div class="panel"><h2>Interest</h2><p style="margin:8px 0 0;font-size:14px">'+interested+' said they were interested. '+CALLS.length+' calls logged, '+touched+' of '+DATA.length+' leads touched.</p></div>';
}
function tile(k,v,cls){return '<div class="tile '+cls+'"><span class="k">'+k+'</span><span class="v">'+v+'</span></div>';}
function chart(){
  var days = [];
  for(var i=6;i>=0;i--){var d=new Date();d.setDate(d.getDate()-i);days.push(d.toISOString().slice(0,10));}
  var counts = days.map(function(d){return CALLS.filter(function(c){return String(c.called_at||'').slice(0,10)===d;}).length;});
  var max = Math.max.apply(null,counts.concat([1]));
  return '<div class="bars">'+days.map(function(d,i){
    var h = Math.round(counts[i]/max*80)+2;
    return '<div class="bar" style="height:'+h+'px" title="'+counts[i]+' calls"><span>'+d.slice(5).replace('-','/')+'</span></div>';
  }).join('')+'</div>';
}
function fuList(list){
  if(!list.length) return '<p class="empty">Nothing due. Log a call and set a follow-up date.</p>';
  var t = today();
  return list.slice(0,12).map(function(c){
    var late = c.follow_up_date < t;
    return '<div class="fu'+(late?' late':'')+'">'+
      '<div class="who"><b>'+esc(c.lead_name)+'</b><div class="due">'+(late?'Overdue ':'Due ')+esc(c.follow_up_date)+' &middot; '+esc(c.outcome)+'</div></div>'+
      '<a class="btn small call" data-call="'+dg(c.phone)+'" href="tel:+1'+dg(c.phone)+'">Call</a>'+
      '<button class="btn small" data-lead="'+esc(dg(c.phone))+'">Open</button>'+
      '<button class="btn small" data-done="'+esc(c.id)+'">Done</button>'+
    '</div>';
  }).join('');
}

/* ---------- leads ---------- */
function paintLeads(){
  var groups = [['all','All'],['A_CALL_FIRST','Call first'],['B_DEAD_SITE','Dead site'],['C_CHECK','Check'],['D_SKIP','Has site']];
  var list = DATA.filter(function(l){
    if(filter!=='all' && l.g!==filter) return false;
    if(!term) return true;
    var hay = (l.n+' '+l.c+' '+l.p+' '+l.k).toLowerCase();
    return hay.indexOf(term)>-1;
  });
  $('#v-leads').innerHTML =
    '<div class="searchrow"><input id="q" type="search" placeholder="Search name, city or number" value="'+esc(term)+'" aria-label="Search leads"></div>'+
    '<div class="chips">'+groups.map(function(g){return '<button class="chip" data-filter="'+g[0]+'" aria-pressed="'+(filter===g[0])+'">'+g[1]+'</button>';}).join('')+'</div>'+
    '<p class="note">'+list.length+' shown</p>'+
    '<ul class="leads">'+list.map(function(l){
      var s = leadState(l);
      return '<li>'+
        '<div class="who"><b>'+esc(l.n)+'</b><span class="m">'+esc(l.c)+' &middot; '+esc(l.k)+' &middot; '+esc(l.r)+' from '+esc(l.v)+' &middot; '+esc(l.e)+'</span></div>'+
        '<span class="pill st-'+esc(s.status)+'">'+statusLabel(s.status)+'</span>'+
        '<a class="btn small call" data-call="'+dg(l.p)+'" href="tel:+1'+dg(l.p)+'">Call</a>'+
        (l.d?'<a class="btn small" href="'+esc(l.d)+'" target="_blank" rel="noopener">Demo</a>':'')+
        '<button class="btn small primary" data-lead="'+dg(l.p)+'">Log</button>'+
      '</li>';
    }).join('')+'</ul>';
  var q = $('#q');
  q.addEventListener('input', function(){ term = q.value.trim().toLowerCase(); paintLeads(); var n=$('#q'); n.focus(); n.setSelectionRange(n.value.length,n.value.length); });
}
function statusLabel(k){ for(var i=0;i<STATUSES.length;i++){ if(STATUSES[i][0]===k) return STATUSES[i][1]; } return 'New'; }

/* ---------- board ---------- */
function paintBoard(){
  var byStatus = {};
  STATUSES.forEach(function(s){ byStatus[s[0]] = []; });
  DATA.forEach(function(l){
    var s = leadState(l);
    (byStatus[s.status] || byStatus.new).push(l);
  });
  $('#v-board').innerHTML = '<div class="board">'+STATUSES.map(function(s){
    var cards = byStatus[s[0]].slice(0,300);
    return '<div class="col" data-status="'+s[0]+'"><h3><span>'+s[1]+'</span><span>'+byStatus[s[0]].length+'</span></h3>'+
      cards.map(function(l){
        return '<div class="card" draggable="true" data-phone="'+dg(l.p)+'"><b>'+esc(l.n)+'</b><div class="m">'+esc(l.c)+'</div><div class="m">'+esc(l.p)+'</div></div>';
      }).join('')+'</div>';
  }).join('')+'</div><p class="note">Drag a card to change its status. On a phone, tap a lead in Leads and save a call instead.</p>';
  bindDrag();
}
function bindDrag(){
  document.querySelectorAll('.card').forEach(function(c){
    c.addEventListener('dragstart', function(e){ e.dataTransfer.setData('text/plain', c.getAttribute('data-phone')); });
  });
  document.querySelectorAll('.col').forEach(function(col){
    col.addEventListener('dragover', function(e){ e.preventDefault(); col.classList.add('over'); });
    col.addEventListener('dragleave', function(){ col.classList.remove('over'); });
    col.addEventListener('drop', function(e){
      e.preventDefault(); col.classList.remove('over');
      var phone = e.dataTransfer.getData('text/plain'); var st = col.getAttribute('data-status');
      var s = LEADS[phone]; if(!s || !s.id) return;
      s.status = st;
      api({action:'saveLead', id:s.id, status:st}).then(function(r){ if(r.ok) paintBoard(); });
    });
  });
}

/* ---------- follow ups ---------- */
function paintFu(){
  var b = dueBuckets();
  var rows = b.over.concat(b.due, b.later).slice(0,80);
  $('#v-fu').innerHTML =
    '<div class="panel"><h2>Overdue '+b.over.length+' &middot; today '+b.due.length+' &middot; later '+b.later.length+'</h2>'+
    (rows.length? rows.map(function(c){
      var late = c.follow_up_date < today();
      return '<div class="fu'+(late?' late':'')+'">'+
        '<div class="who"><b>'+esc(c.lead_name)+'</b><div class="due">'+esc(c.follow_up_date)+' &middot; '+(c.next_action?esc(c.next_action):'no next action')+'</div></div>'+
        '<a class="btn small call" data-call="'+dg(c.phone)+'" href="tel:+1'+dg(c.phone)+'">Call</a>'+
        '<button class="btn small" data-lead="'+esc(dg(c.phone))+'">Open</button>'+
        '<button class="btn small" data-done="'+esc(c.id)+'">Done</button>'+
      '</div>';
    }).join('') : '<p class="empty">No open follow-ups. Every logged call with a date shows up here.</p>')+
    '</div>';
}

/* ---------- activity ---------- */
function paintAct(){
  var rows = CALLS.slice(0,120);
  $('#v-act').innerHTML = '<div class="panel"><h2>All activity</h2>'+
    (rows.length? '<table class="act"><thead><tr><th>When</th><th>Business</th><th>Outcome</th><th>Note</th></tr></thead><tbody>'+
      rows.map(function(c){
        var d = new Date(c.called_at);
        var when = isNaN(d)?'':d.toLocaleDateString('en-US',{month:'short',day:'numeric'})+' '+d.toLocaleTimeString('en-US',{hour:'numeric',minute:'2-digit'});
        return '<tr><td>'+esc(when)+'</td><td>'+esc(c.lead_name)+'<div class="m" style="color:var(--muted);font-size:11.5px">'+esc(c.phone)+'</div></td><td>'+esc(c.outcome)+'</td><td>'+esc((c.notes||'').slice(0,120))+'</td></tr>';
      }).join('')+'</tbody></table>'
    : '<p class="empty">No calls logged yet.</p>')+'</div>';
}

/* ---------- settings ---------- */
function paintSet(){
  var called = {}; CALLS.forEach(function(c){ called[dg(c.phone)] = 1; });
  var recs = CALLS.filter(function(c){return c.recording_url;}).length;
  $('#v-set').innerHTML =
    '<div class="panel"><h2>Data</h2><p style="margin:8px 0 0;font-size:14px">'+DATA.length+' leads in the sheet, '+Object.keys(LEADS).length+' lead records in the database, '+CALLS.length+' calls logged, '+recs+' with audio attached.</p>'+
    '<p style="margin:10px 0 0"><a class="btn small" href="lead-sheet.csv" download>Download the lead sheet</a></p></div>'+
    '<div class="panel"><h2>How this works</h2><p style="margin:8px 0 0;font-size:13.5px;color:var(--muted)">The lead list is baked into this page from the 1 December browser scrub. Everything you type goes to the Base44 database through one backend function, so your call log survives a refresh and a new phone.</p></div>'+
    '<div class="panel"><h2>Known limits</h2><ul style="margin:8px 0 0;padding-left:18px;font-size:13.5px;color:var(--muted);line-height:1.6">'+
      '<li>Recording uses the browser microphone, so it only captures the room. Put the call on speaker, and nothing records until you press Record and confirm consent.</li>'+
      '<li>Audio over about 500KB is not stored with the call. Download it and keep the file.</li>'+
      '<li>Google Voice has no public API. The green Call button uses a tel: link on a phone and opens the Google Voice web app with the number filled in on desktop. Neither can dial by itself, and neither marks a call done.</li>'+'<li>Transcription is a paste field. There is no speech to text engine wired in yet, so nothing is invented for you.</li>'+
      '<li>This page uses a shared key in the source, not real login. Do not put anything in it you would not want a stranger with the link to read.</li>'+
    '</ul></div>';
}

/* ---------- modal ---------- */
function openLead(phone){
  var l = DATA.filter(function(x){return dg(x.p)===phone;})[0];
  var s = LEADS[phone] || {};
  if(!l) return;
  active = l; outcome = ''; audioB64 = '';
  $('#s-name').textContent = l.n;
  $('#s-meta').textContent = l.p+' · '+l.c+' · '+l.k+' · '+l.e;
  $('#s-dur').value=''; $('#s-note').value=''; $('#s-next').value=''; $('#s-fu').value='';
  $('#s-transcript').value=''; $('#s-summary').value=''; $('#s-msg').textContent=''; $('#s-msg').className='msg';
  $('#consent').checked=false;
  $('#recaudio').classList.add('hide'); $('#recaudio').removeAttribute('src');
  $('#outcomes').innerHTML = OUTCOMES.map(function(o){return '<button type="button" data-outcome="'+o[0]+'" aria-pressed="false">'+o[1]+'</button>';}).join('');
  var mine = CALLS.filter(function(c){return dg(c.phone)===phone;}).slice(0,5);
  $('#s-hist').innerHTML = mine.length? '<b>History</b>'+mine.map(function(c){
    var d=new Date(c.called_at);
    var when=isNaN(d)?'':d.toLocaleDateString('en-US',{month:'short',day:'numeric'});
    return '<div class="h">'+when+' &middot; '+esc(c.outcome)+(c.notes?' &middot; '+esc(String(c.notes).slice(0,90)):'')+'</div>';
  }).join('') : '';
  $('#s-call').setAttribute('href','tel:+1'+phone);
  $('#s-call').setAttribute('data-call',phone);
  $('#s-gv').setAttribute('href',gvUrl(l.p));
  $('#s-copy').onclick = function(){
    var txt = l.p;
    if(navigator.clipboard){ navigator.clipboard.writeText(txt); }
    $('#s-msg').className='msg ok'; $('#s-msg').textContent = 'Number copied: '+txt;
  };
  $('#sheet').setAttribute('data-open','1');
}
function closeSheet(){ stopRec(); $('#sheet').setAttribute('data-open','0'); }

function handleCall(el){
  var phone = el.getAttribute('data-call');
  var l = DATA.filter(function(x){ return dg(x.p)===phone; })[0];
  pendSet({phone:phone, name:(l?l.n:'this lead')});
  if(!isTouch){ window.open(gvUrl(phone),'_blank','noopener'); return true; }
  return false;
}
document.addEventListener('click',function(e){
  var ca = e.target.closest('[data-call]');
  if(ca){ if(handleCall(ca)) e.preventDefault(); return; }
  var o = e.target.closest('[data-lead]');
  if(o){ openLead(o.getAttribute('data-lead')); return; }
  var d = e.target.closest('[data-done]');
  if(d){
    var id = d.getAttribute('data-done');
    d.disabled = true; d.textContent = 'Saving';
    api({action:'followup', id:id, done:true}).then(function(r){
      if(r.ok){ var c = CALLS.filter(function(x){return x.id===id;})[0]; if(c) c.follow_up_done = true; go(view); }
      else { d.disabled=false; d.textContent='Done'; }
    });
    return;
  }
  var oc = e.target.closest('[data-outcome]');
  if(oc){
    outcome = oc.getAttribute('data-outcome');
    document.querySelectorAll('[data-outcome]').forEach(function(b){ b.setAttribute('aria-pressed', b===oc?'true':'false'); });
  }
  var f = e.target.closest('[data-filter]');
  if(f){ filter = f.getAttribute('data-filter'); paintLeads(); }
});

$('#pend-x').addEventListener('click', function(){ pendSet(null); });
$('#s-cancel').addEventListener('click', closeSheet);
$('#sheet').addEventListener('click', function(e){ if(e.target === this) closeSheet(); });

$('#draftbtn').addEventListener('click', function(){
  var note = $('#s-note').value.trim(), next = $('#s-next').value.trim();
  var oc = outcome? outcome.replace('_',' ') : 'call';
  var parts = [];
  parts.push('Outcome: '+oc+'.');
  if(note) parts.push('Said: '+note);
  if(next) parts.push('Next: '+next);
  parts.push('Status will move to '+(oc==='interested'?'interested':(oc==='not interested'?'not interested':(oc==='connected'?'contacted':'attempted')))+'.');
  $('#s-summary').value = parts.join(' ');
});

$('#s-save').addEventListener('click', function(){
  if(!active) return;
  if(!outcome){ $('#s-msg').className='msg err'; $('#s-msg').textContent='Pick an outcome first.'; return; }
  var btn = this; btn.disabled = true; $('#s-msg').className='msg'; $('#s-msg').textContent='Saving...';
  var payload = {
    action:'logCall', lead_name:active.n, phone:active.p, outcome:outcome,
    talk_seconds:Number($('#s-dur').value)||0, notes:$('#s-note').value,
    next_action:$('#s-next').value, follow_up_date:$('#s-fu').value,
    lead_id:(LEADS[dg(active.p)]||{}).id||'',
    transcript:$('#s-transcript').value, ai_summary:$('#s-summary').value,
    consent_given:$('#consent').checked === true,
    recording_url: audioB64 ? 'local-recording' : ''
  };
  api(payload).then(function(r){
    btn.disabled = false;
    if(!r.ok){ $('#s-msg').className='msg err'; $('#s-msg').textContent = r.error || 'Did not save.'; return; }
    var call = r.call || {};
    if(audioB64){ api({action:'saveCall', id:call.id, recording_url:audioB64.slice(0,700000)}); }
    if(!r.duplicate) CALLS.unshift(call);
    var s = LEADS[dg(active.p)] || (LEADS[dg(active.p)] = {});
    s.status = ({answered:'contacted',callback:'follow_up',interested:'interested',not_interested:'not_interested',voicemail:'attempted',no_answer:'attempted',busy:'attempted',wrong_number:'closed_lost'})[outcome] || 'attempted';
    s.last_contact_date = today();
    pendSet(null);
    $('#s-msg').className='msg ok'; $('#s-msg').textContent = r.duplicate ? 'Already logged that one.' : 'Saved.';
    setTimeout(function(){ closeSheet(); go(view); }, 700);
  }).catch(function(){
    btn.disabled = false; $('#s-msg').className='msg err'; $('#s-msg').textContent='No connection. Try again.';
  });
});

/* ---------- recorder ---------- */
function stopRec(){
  if(recorder && recorder.state !== 'inactive'){ try{ recorder.stop(); }catch(e){} }
  if(recTimer){ clearInterval(recTimer); recTimer = null; }
  $('#recwrap').classList.remove('on');
  $('#recbtn').textContent = 'Record';
}
$('#recbtn').addEventListener('click', function(){
  if(recorder && recorder.state === 'recording'){ stopRec(); return; }
  if(!$('#consent').checked){
    $('#recnote').textContent = 'Tick the consent box first. Recording someone without it is not a risk worth taking.';
    return;
  }
  if(!navigator.mediaDevices || !window.MediaRecorder){
    $('#recnote').textContent = 'This browser cannot record audio.';
    return;
  }
  navigator.mediaDevices.getUserMedia({audio:true}).then(function(stream){
    chunks = []; recSecs = 0;
    recorder = new MediaRecorder(stream);
    recorder.ondataavailable = function(e){ if(e.data.size) chunks.push(e.data); };
    recorder.onstop = function(){
      stream.getTracks().forEach(function(t){ t.stop(); });
      var blob = new Blob(chunks, {type:'audio/webm'});
      var url = URL.createObjectURL(blob);
      var a = $('#recaudio'); a.src = url; a.classList.remove('hide');
      var fr = new FileReader();
      fr.onload = function(){
        audioB64 = fr.result;
        var kb = Math.round(blob.size/1024);
        $('#recnote').textContent = kb > 500
          ? 'Recorded '+kb+'KB. Too big to store with the call, so download it and keep the file.'
          : 'Recorded '+kb+'KB and it will be stored with this call.';
        if(kb > 500){ var dl=document.createElement('a'); dl.href=url; dl.download=(active?active.n:'call')+'-'+today()+'.webm'; dl.textContent='Download audio'; dl.className='btn small'; dl.style.marginTop='8px'; $('#recwrap').appendChild(dl); }
      };
      fr.readAsDataURL(blob);
    };
    recorder.start();
    $('#recwrap').classList.add('on');
    $('#recbtn').textContent = 'Stop';
    recTimer = setInterval(function(){
      recSecs++;
      $('#rectime').textContent = Math.floor(recSecs/60)+':'+String(recSecs%60).padStart(2,'0');
      if(recSecs >= 180){ stopRec(); }
    }, 1000);
  }).catch(function(){
    $('#recnote').textContent = 'Microphone blocked. Allow it in the browser and try again.';
  });
});

/* ---------- boot ---------- */
function boot(){
  paintNav(); paintPend(); go('dash');
  api({action:'list'}).then(function(r){
    if(!r || !r.ok) return;
    (r.leads||[]).forEach(function(l){ LEADS[dg(l.phone)] = l; });
    CALLS = r.calls || [];
    $('#topstat').textContent = DATA.length+' leads · '+CALLS.length+' calls';
    go(view);
  }).catch(function(){});
}
boot();
</script>
</body>
</html>
"""

html = TEMPLATE.replace('__DATA__', DATA)
open('index-new.html', 'w', encoding='utf-8').write(html)
print('wrote index-new.html', len(html), 'bytes | leads:', len(leads))
