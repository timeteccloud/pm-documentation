"""
Otus, the docs assistant: the Ask button and the panel it opens, shared by
the docs hub (toolkit/hub/build_hub.py) and the user guides
(toolkit/user-guide/build_guides.py).

The panel is the interface only for now: a greeting, suggested questions and
a question box. It is not connected to the Otus agent yet, so a question gets
a note saying so. The agent itself (a Mastra server) lives outside this repo.

A product turns it on with `user_guide_header: ask: otus` in product.yml and
lists its suggested questions under `otus_suggestions:`.
"""
import html
from pathlib import Path

MARK = (Path(__file__).resolve().parent / 'otus-mark.svg').read_text(encoding='utf-8').strip()

SPARKLE = ('<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 2c.6 3.9 2.1 5.4 6 6-3.9.6-5.4 2.1-6 6'
           '-.6-3.9-2.1-5.4-6-6 3.9-.6 5.4-2.1 6-6z" fill="currentColor"/></svg>')


def ask_button():
    """The Ask button beside the top bar's search."""
    return (f'<button type="button" class="btn ask" id="otus-open" aria-controls="otus" aria-expanded="false">'
            f'{SPARKLE}Ask</button>')


def suggestions(product):
    """The product's suggested questions: the `- ` lines under otus_suggestions:."""
    return [line.strip()[2:].strip().strip('"\'') for line in product.block('otus_suggestions')
            if line.strip().startswith('- ')]


def panel(questions):
    """The panel, its look and its script, placed just before </body>."""
    chips = ''.join(f'<button type="button" class="otus-q">{html.escape(q)}</button>' for q in questions)
    return f'''<aside class="otus" id="otus" aria-label="Otus, the docs assistant" hidden>
<div class="otus-head"><span class="otus-av">{MARK}<i class="otus-dot" aria-hidden="true"></i></span>
<div class="otus-title"><b>Otus <span class="otus-beta">Beta</span></b><small>AI Assistant</small></div>
<div class="otus-tools">
<button type="button" class="otus-x" id="otus-history" aria-label="History" title="History" aria-expanded="false"><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="7" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M10 6v4.2l2.6 1.6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
<button type="button" class="otus-x" id="otus-close" aria-label="Close panel" title="Close panel (Esc)"><svg viewBox="0 0 20 20" aria-hidden="true"><rect x="3" y="4" width="14" height="12" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M12.5 4v12" stroke="currentColor" stroke-width="1.7"/><path d="m7 8.2 1.8 1.8L7 11.8" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
<button type="button" class="otus-x" id="otus-new" aria-label="New chat" title="New chat"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4.5 10a5.5 5.5 0 1 0 1.7-4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/><path d="M4 3.5V7h3.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
</div>
<div class="otus-pop" id="otus-pop" hidden><p>Past chats appear here.</p></div></div>
<div class="otus-body" id="otus-body">
<div class="otus-hello"><span class="otus-big">{MARK}</span><p class="otus-hi" id="otus-hi">Hello</p><p>I'm Otus. I can help you find your way around these docs.</p></div>
<div class="otus-qs">{chips}</div>
</div>
<form class="otus-ask" id="otus-form"><textarea id="otus-input" rows="2" placeholder="Ask, search, or explain…" aria-label="Ask Otus"></textarea>
<div class="otus-foot"><span><kbd>Ctrl</kbd><kbd>I</kbd> to open or close</span><button type="submit" class="otus-send" aria-label="Send"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 16V4M5 9l5-5 5 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div></form>
</aside>
<style>{CSS}</style>
<script>{JS}</script>'''


CSS = """
.otus{position:fixed;top:0;right:0;bottom:0;z-index:60;width:420px;max-width:100vw;display:flex;flex-direction:column;
background:var(--bg,#fff);border-left:1px solid var(--line,#e6e8ec);box-shadow:-12px 0 32px -18px rgba(16,24,40,.25);font-size:14px;color:var(--ink,#1d2330)}
.otus[hidden]{display:none}
body.otus-open{margin-right:420px}
.otus-head{position:relative;flex:none;display:flex;align-items:center;gap:12px;height:76px;padding:0 14px 0 18px;background:var(--soft,#f6f7f9);border-bottom:1px solid var(--line,#e6e8ec)}
.otus-av{position:relative;flex:none;display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:#e9eaf1}
.otus-av svg{display:block;width:38px;height:auto;transform:translate(2px,1px)}
.otus-dot{position:absolute;right:-1px;bottom:1px;width:12px;height:12px;border-radius:50%;background:#16a34a;border:2px solid var(--soft,#f6f7f9)}
.otus-title{flex:1;min-width:0;display:flex;flex-direction:column;line-height:1.25}
.otus-title b{display:flex;align-items:center;gap:8px;font-size:16px;font-weight:600}
.otus-title small{font-size:13px;color:var(--muted,#5d6472)}
.otus-beta{padding:1px 6px;border:1px solid var(--line-strong,#d5d8de);border-radius:5px;background:var(--bg,#fff);font-size:10.5px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--ink,#1d2330)}
.otus-tools{display:flex;gap:4px}
.otus-x{width:34px;height:34px;border:0;border-radius:8px;background:none;color:var(--ink,#1d2330);cursor:pointer;display:grid;place-items:center}
.otus-x:hover,.otus-x[aria-expanded="true"]{background:#e9eaf1}
.otus-x svg{width:19px;height:19px}
.otus-pop{position:absolute;top:66px;right:14px;z-index:2;width:240px;padding:14px 16px;background:var(--bg,#fff);border:1px solid var(--line,#e6e8ec);border-radius:10px;box-shadow:0 12px 32px rgba(16,24,40,.14);font-size:13px;color:var(--muted,#5d6472)}
.otus-pop[hidden]{display:none}
.otus-pop p{margin:0}
.otus-body{flex:1;min-height:0;overflow-y:auto;display:flex;flex-direction:column;padding:24px 20px 12px}
.otus-hello{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:6px;color:var(--muted,#5d6472)}
.otus-hello p{margin:0}
.otus-big{display:grid;place-items:center;width:120px;height:120px;border-radius:50%;background:var(--brand-soft,#f1f1f6);margin-bottom:14px}
.otus-big svg{width:84px;height:auto}
.otus-hi{font-size:20px;font-weight:600;color:var(--ink,#1d2330)}
.otus-qs{display:flex;flex-direction:column;align-items:flex-start;gap:8px;margin-top:20px}
.otus-q{max-width:100%;text-align:left;padding:10px 14px;border:0;border-radius:12px;background:var(--brand-soft,#f1f1f6);color:var(--ink,#1d2330);font:inherit;font-size:13.5px;line-height:1.45;cursor:pointer}
.otus-q:hover{filter:brightness(.97)}
.otus-msg{max-width:88%;margin:0 0 10px;padding:10px 14px;border-radius:12px;line-height:1.5}
.otus-msg.me{align-self:flex-end;background:var(--link,#524aa5);color:#fff}
.otus-msg.it{align-self:flex-start;background:var(--soft,#f6f7f9);color:var(--muted,#5d6472)}
.otus-ask{flex:none;margin:8px 16px 16px;padding:12px 12px 8px 14px;border:1px solid var(--line,#e6e8ec);border-radius:12px;background:var(--bg,#fff)}
.otus-ask:focus-within{border-color:var(--brand,#616794);box-shadow:0 0 0 3px var(--brand-soft,#f1f1f6)}
.otus-ask textarea{display:block;width:100%;box-sizing:border-box;border:0;outline:0;resize:none;background:none;font:inherit;font-size:14px;color:var(--ink,#1d2330)}
.otus-ask textarea::placeholder{color:#9aa0ab}
.otus-foot{display:flex;align-items:center;justify-content:space-between;margin-top:6px;font-size:12px;color:#9aa0ab}
.otus-foot kbd{font:11px/1 ui-monospace,Consolas,monospace;padding:3px 5px;margin-right:3px;border:1px solid var(--line,#e6e8ec);border-radius:5px;background:var(--soft,#f6f7f9);color:var(--muted,#5d6472)}
.otus-send{width:32px;height:32px;border:0;border-radius:50%;background:var(--link,#524aa5);color:#fff;cursor:pointer;display:grid;place-items:center}
.otus-send svg{width:16px;height:16px}
.btn.ask[aria-expanded="true"]{background:var(--brand-soft,#f1f1f6)}
@media (max-width:900px){body.otus-open{margin-right:0}.otus{box-shadow:-12px 0 40px rgba(16,24,40,.25)}}
@media print{.otus{display:none}body.otus-open{margin-right:0}}
"""

JS = """
(function(){
  var panel=document.getElementById('otus'),btn=document.getElementById('otus-open');
  if(!panel||!btn)return;
  var body=document.getElementById('otus-body'),form=document.getElementById('otus-form'),input=document.getElementById('otus-input');
  var h=new Date().getHours();
  document.getElementById('otus-hi').textContent=h<12?'Good morning':h<18?'Good afternoon':'Good evening';
  function set(open){
    panel.hidden=!open;document.body.classList.toggle('otus-open',open);
    btn.setAttribute('aria-expanded',String(open));
    if(open)input.focus();
  }
  btn.addEventListener('click',function(){set(panel.hidden);});
  var start=body.innerHTML,pop=document.getElementById('otus-pop'),hist=document.getElementById('otus-history');
  hist.addEventListener('click',function(){pop.hidden=!pop.hidden;hist.setAttribute('aria-expanded',String(!pop.hidden));});
  document.getElementById('otus-new').addEventListener('click',function(){
    body.innerHTML=start;pop.hidden=true;hist.setAttribute('aria-expanded','false');input.value='';input.focus();
  });
  document.getElementById('otus-close').addEventListener('click',function(){set(false);btn.focus();});
  document.addEventListener('keydown',function(e){
    if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='i'){e.preventDefault();set(panel.hidden);}
    else if(e.key==='Escape'&&!panel.hidden){set(false);btn.focus();}
  });
  function say(text,who){
    var p=document.createElement('p');p.className='otus-msg '+who;p.textContent=text;body.appendChild(p);
    body.scrollTop=body.scrollHeight;
  }
  function ask(q){
    q=q.trim();if(!q)return;
    var hello=body.querySelector('.otus-hello'),qs=body.querySelector('.otus-qs');
    if(hello)hello.remove();if(qs)qs.remove();
    say(q,'me');
    // Interface only: not connected to the Otus agent yet.
    say('Otus is not connected to these docs yet, so I cannot answer this one.','it');
  }
  body.addEventListener('click',function(e){var b=e.target.closest('.otus-q');if(b)ask(b.textContent);});
  form.addEventListener('submit',function(e){e.preventDefault();ask(input.value);input.value='';});
  input.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();form.requestSubmit();}});
})();
"""
