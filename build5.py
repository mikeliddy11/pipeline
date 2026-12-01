import re

PAGE = 'index.html'
doc = open(PAGE, encoding='utf-8').read()
if 'id="dash"' in doc:
    raise SystemExit('already patched')

CSS = """
/* ---- phase 1: dashboard, search, activity ---- */
.dash{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;padding:16px 0 4px}
@media(min-width:640px){.dash{grid-template-columns:repeat(5,1fr);gap:10px}}
.tile{border:1px solid var(--line);border-radius:3px;padding:10px 11px;background:#fff}
.tile .k{display:block;font-size:10.5px;letter-spacing:.07em;text-transform:uppercase;color:var(--muted);line-height:1.3}
.tile .v{display:block;font-size:22px;font-weight:600;line-height:1.15;margin-top:3px;color:var(--ink)}
.tile.alert .v{color:#B3261E}
.tile.good .v{color:#1B6B3A}
.controls{position:sticky;top:0;z-index:20;background:var(--paper);padding:10px 0 8px;border-bottom:1px solid var(--line)}
#q{width:100%;min-height:46px;padding:11px 13px;font:inherit;font-size:16px;border:1px solid var(--line);border-radius:3px;background:#fff;color:var(--ink)}
#q:focus{outline:2px solid var(--navy);outline-offset:1px;border-color:var(--navy)}
.chips{display:flex;gap:6px;overflow-x:auto;padding:8px 0 2px;-webkit-overflow-scrolling:touch}
.chip{flex:0 0 auto;min-height:38px;padding:0 13px;border:1px solid var(--line);background:#fff;border-radius:999px;font:500 12.5px/1 inherit;color:var(--muted);cursor:pointer;white-space:nowrap}
.chip[aria-pressed="true"]{background:var(--navy);border-color:var(--navy);color:#fff}
.hist{margin:0 0 12px;font-size:12.5px;color:var(--muted);line-height:1.45}
.hist b{color:var(--ink);font-weight:600}
.hist .h{padding:4px 0;border-bottom:1px solid var(--line)}
.hist .h:last-child{border-bottom:0}
.empty{padding:22px 0;color:var(--muted);font-size:14px}
"""

doc = doc.replace('</style>', CSS + '</style>', 1)

DASH = """</header>
<div class="dash" id="dash">
  <div class="tile"><span class="k">Leads</span><span class="v" id="d-total">113</span></div>
  <div class="tile"><span class="k">Call first</span><span class="v" id="d-first">47</span></div>
  <div class="tile"><span class="k">Calls logged</span><span class="v" id="d-calls">0</span></div>
  <div class="tile alert"><span class="k">Overdue</span><span class="v" id="d-over">0</span></div>
  <div class="tile"><span class="k">Due today</span><span class="v" id="d-today">0</span></div>
</div>
<div class="controls">
  <input id="q" type="search" placeholder="Search name, city or number" autocomplete="off" aria-label="Search leads">
  <div class="chips" id="chips">
    <button class="chip" type="button" data-group="all" aria-pressed="true">All</button>
    <button class="chip" type="button" data-group="A_CALL_FIRST" aria-pressed="false">Call first</button>
    <button class="chip" type="button" data-group="B_DEAD_SITE" aria-pressed="false">Dead site</button>
    <button class="chip" type="button" data-group="C_CHECK" aria-pressed="false">Check</button>
    <button class="chip" type="button" data-group="D_SKIP" aria-pressed="false">Has site</button>
  </div>
</div>"""
doc = doc.replace('</header>', DASH, 1)

doc = doc.replace('<p class="p" id="s-phone"></p>',
                  '<p class="p" id="s-phone"></p>\n    <div class="hist" id="s-hist"></div>', 1)

JS = """
<script>
(function(){
  var API='https://jarvis-3f05e00a.base44.app/functions/callLog';
  var TOKEN='mike-calls-7Qx4h2Vb9Lz';
  var LABEL={answered:'Answered',voicemail:'Voicemail',no_answer:'No answer',busy:'Busy',callback:'Call back',wrong_number:'Wrong number'};
  var rows=[].slice.call(document.querySelectorAll('li[data-phone]'));
  var q=document.getElementById('q'), chips=document.getElementById('chips');
  var calls=[], latest={};

  function digits(p){return String(p||'').replace(/\\D/g,'').slice(-10);}

  // tag every row with the group it sits in
  rows.forEach(function(li){
    var sec=li.closest('section'); var h=sec?sec.querySelector('h2'):null;
    var t=h?h.textContent.toUpperCase():'';
    li.dataset.group = t.indexOf('CALL FIRST')>-1?'A_CALL_FIRST'
      : t.indexOf('DEAD SITE')>-1?'B_DEAD_SITE'
      : t.indexOf('CHECK')>-1?'C_CHECK'
      : t.indexOf('WORKING SITE')>-1?'D_SKIP':'A_CALL_FIRST';
    li.dataset.search=li.textContent.toLowerCase();
  });

  function apply(){
    var term=(q.value||'').trim().toLowerCase();
    var active=chips.querySelector('[aria-pressed="true"]').dataset.group;
    var shown=0;
    rows.forEach(function(li){
      var ok=(active==='all'||li.dataset.group===active) && (!term||li.dataset.search.indexOf(term)>-1);
      li.style.display=ok?'':'none'; if(ok)shown++;
    });
    // hide sections that end up empty
    document.querySelectorAll('.wrap > section').forEach(function(s){
      var any=[].slice.call(s.querySelectorAll('li[data-phone]')).some(function(li){return li.style.display!=='none';});
      if(s.querySelector('li[data-phone]')) s.style.display=any?'':'none';
    });
    document.getElementById('d-total').textContent=shown;
  }
  q.addEventListener('input',apply);
  chips.addEventListener('click',function(e){
    var b=e.target.closest('.chip'); if(!b)return;
    [].slice.call(chips.querySelectorAll('.chip')).forEach(function(c){c.setAttribute('aria-pressed', c===b?'true':'false');});
    apply();
  });

  function paintDash(){
    var today=new Date(); today.setHours(0,0,0,0);
    var over=0, due=0, n=0;
    for(var k in latest){ if(!latest.hasOwnProperty(k))continue;
      var f=latest[k].follow_up_date; if(!f)continue;
      var d=new Date(f+'T00:00:00'); if(isNaN(d))continue;
      if(d.getTime()<today.getTime()) over++; else if(d.getTime()===today.getTime()) due++;
    }
    n=calls.length;
    document.getElementById('d-calls').textContent=n;
    document.getElementById('d-over').textContent=over;
    document.getElementById('d-today').textContent=due;
  }

  function load(){
    fetch(API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({action:'list'})})
      .then(function(r){return r.json();})
      .then(function(r){ if(!r||!r.ok)return; calls=r.calls||[]; latest=r.latest||{}; paintDash(); })
      .catch(function(){});
  }

  document.addEventListener('click',function(e){
    var b=e.target.closest('.log'); if(!b)return;
    var phone=digits(b.getAttribute('data-phone'));
    var box=document.getElementById('s-hist'); if(!box)return;
    var mine=(calls||[]).filter(function(c){return digits(c.phone)===phone;}).slice(0,4);
    if(!mine.length){ box.innerHTML=''; return; }
    box.innerHTML='<b>Previous calls</b>'+mine.map(function(c){
      var d=new Date(c.called_at);
      var when=isNaN(d)?'':d.toLocaleDateString('en-US',{month:'short',day:'numeric'});
      return '<div class="h">'+when+' &middot; '+(LABEL[c.outcome]||c.outcome)+(c.notes?' &middot; '+String(c.notes).slice(0,90):'')+'</div>';
    }).join('');
  });

  load(); apply();
})();
</script>
"""
doc = doc.replace('</body>', JS + '</body>', 1)
open(PAGE, 'w', encoding='utf-8').write(doc)
print('patched. bytes:', len(doc))
print('dash:', doc.count('id="dash"'), '| search:', doc.count('id="q"'), '| hist:', doc.count('id="s-hist"'))
