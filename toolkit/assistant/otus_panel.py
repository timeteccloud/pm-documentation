"""
Otus, the docs assistant: the Ask button and the panel it opens, shared by
the docs hub (toolkit/hub/build_hub.py) and the user guides
(toolkit/user-guide/build_guides.py).

The panel is the interface only for now: suggested questions and a
question box. It is not connected to the Otus agent yet, so a question gets
a note saying so. The agent itself (a Mastra server) lives outside this repo.

A product turns it on with `user_guide_header: ask: otus` in product.yml and
lists its suggested questions under `otus_suggestions:`.
"""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lucide import brand, icon  # noqa: E402

MARK = (Path(__file__).resolve().parent / 'otus-mark.svg').read_text(encoding='utf-8').strip()
# Cropped to the owl itself (the file leaves room on the right for its
# thinking dots), so it sits in the middle of a round avatar.
MARK = MARK.replace('viewBox="5.5 8 318 224.5"', 'viewBox="16 42 208 178"', 1)

SPARKLE = icon('sparkle')


def ask_button(markdown=''):
    """The Ask button beside the top bar's search, and its menu for the page:
    copy it or view it as Markdown, open it in ChatGPT or Claude, export it as
    PDF. The Markdown is the page's source when it has one (markdown: a path
    from the page), else it is made from the page (or the document open in it)."""
    ask = (f'<button type="button" class="btn ask" id="otus-open" aria-controls="otus" aria-expanded="false">'
           f'{SPARKLE}Ask</button>')
    ext = f'<span class="am-ext">{icon("arrow-up-right")}</span>'

    def item(act, ic, name, sub, out=''):
        mark = brand(ic[6:]) if ic.startswith('brand:') else icon(ic)
        return (f'<button type="button" role="menuitem" data-act="{act}">{mark}'
                f'<span><b>{name}{out}</b><small>{sub}</small></span></button>')
    menu = (f'<div class="ask-menu" id="ask-menu" role="menu" data-md="{html.escape(markdown)}" hidden>'
            + item('copy', 'copy', 'Copy page', 'Copy page as Markdown for LLMs')
            + item('view', 'file-text', 'View as Markdown', 'View this page as plain text', ext)
            + '<hr>'
            + item('chatgpt', 'brand:openai', 'Open in ChatGPT', 'Ask ChatGPT about this page', ext)
            + item('claude', 'brand:claude', 'Open in Claude', 'Ask Claude about this page', ext)
            + '<hr>'
            + item('pdf', 'file-down', 'Export as PDF', 'Save or print this page')
            + '</div>')
    return (f'<div class="ask-split">{ask}<button type="button" class="btn ask-more" id="ask-more" '
            f'aria-label="More ways to use this page" aria-haspopup="menu" aria-expanded="false" '
            f'aria-controls="ask-menu">{icon("chevron-down")}</button>{menu}</div>')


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
<button type="button" class="otus-x" id="otus-history" aria-label="History" title="History" aria-expanded="false">{icon('clock')}</button>
<button type="button" class="otus-x" id="otus-close" aria-label="Close panel" title="Close panel (Esc)">{icon('panel-right-close')}</button>
<button type="button" class="otus-x" id="otus-new" aria-label="New chat" title="New chat">{icon('rotate-ccw')}</button>
</div>
<div class="otus-pop" id="otus-pop" hidden><p>Past chats appear here.</p></div></div>
<div class="otus-body" id="otus-body">
<div class="otus-qs">{chips}</div>
</div>
<form class="otus-ask" id="otus-form"><textarea id="otus-input" rows="2" placeholder="Ask, search, or explain…" aria-label="Ask Otus"></textarea>
<div class="otus-foot"><span><kbd>Ctrl</kbd><kbd>I</kbd> to open or close</span><button type="submit" class="otus-send" aria-label="Send">{icon('arrow-up')}</button></div></form>
</aside>
<style>{CSS}</style>
<script>{JS}</script>'''


CSS = """
.otus{position:fixed;top:0;right:0;bottom:0;z-index:60;width:420px;max-width:100vw;display:flex;flex-direction:column;
background:var(--bg,#fff);border-left:1px solid var(--line,#e6e8ec);font-size:14px;color:var(--ink,#1d2330)}
.otus[hidden]{display:none}
body.otus-open{margin-right:420px}
.otus-head{position:relative;flex:none;display:flex;align-items:center;gap:10px;height:64px;padding:0 14px 0 16px;background:var(--soft,#f6f7f9);border-bottom:1px solid var(--line,#e6e8ec)}
.otus-av{position:relative;flex:none;display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:#e9eaf1}
.otus-av svg{display:block;width:28px;height:auto}
.otus-dot{position:absolute;right:-1px;bottom:0;width:11px;height:11px;border-radius:50%;background:#16a34a;border:2px solid var(--soft,#f6f7f9)}
.otus-title{flex:1;min-width:0;display:flex;flex-direction:column;line-height:1.25}
.otus-title b{display:flex;align-items:center;gap:8px;font-size:15px;font-weight:600}
.otus-title small{font-size:12.5px;color:var(--muted,#5d6472)}
.otus-beta{padding:1px 6px;border:1px solid var(--line-strong,#d5d8de);border-radius:5px;background:var(--bg,#fff);font-size:10.5px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--ink,#1d2330)}
.otus-tools{display:flex;gap:4px}
.otus-x{width:34px;height:34px;border:0;border-radius:8px;background:none;color:var(--ink,#1d2330);cursor:pointer;display:grid;place-items:center}
.otus-x:hover,.otus-x[aria-expanded="true"]{background:#e9eaf1}
.otus-x svg{width:19px;height:19px}
.otus-pop{position:absolute;top:58px;right:14px;z-index:2;width:240px;padding:14px 16px;background:var(--bg,#fff);border:1px solid var(--line,#e6e8ec);border-radius:10px;box-shadow:0 12px 32px rgba(16,24,40,.14);font-size:13px;color:var(--muted,#5d6472)}
.otus-pop[hidden]{display:none}
.otus-pop p{margin:0}
.otus-body{flex:1;min-height:0;overflow-y:auto;display:flex;flex-direction:column;padding:24px 20px 12px}
.otus-qs{display:flex;flex-direction:column;align-items:flex-start;gap:8px;margin-top:auto}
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
.ask-split{position:relative;display:inline-flex;flex:none}
.ask-split .btn.ask{border-top-right-radius:0;border-bottom-right-radius:0}
.ask-split .btn.ask-more{margin-left:-1px;width:32px;height:36px;padding:0;justify-content:center;border-top-left-radius:0;border-bottom-left-radius:0;cursor:pointer}
.ask-split .btn.ask-more svg{width:15px;height:15px}
.ask-split .btn.ask-more[aria-expanded="true"]{background:var(--brand-soft,#f1f1f6)}
.ask-menu{position:absolute;top:42px;right:0;z-index:40;width:300px;padding:6px;background:var(--bg,#fff);border:1px solid var(--line,#e6e8ec);border-radius:12px;box-shadow:0 14px 36px rgba(16,24,40,.14)}
.ask-menu[hidden]{display:none}
.ask-menu hr{margin:6px 4px;border:0;border-top:1px solid var(--line,#e6e8ec)}
.ask-menu button{display:flex;align-items:flex-start;gap:12px;width:100%;padding:9px 10px;border:0;border-radius:8px;background:none;color:var(--ink,#1d2330);font:inherit;text-align:left;cursor:pointer}
.ask-menu button:hover,.ask-menu button:focus-visible{background:var(--soft,#f6f7f9);outline:none}
.ask-menu button>svg{flex:none;width:18px;height:18px;margin-top:2px;color:var(--muted,#5d6472)}
.ask-menu b{display:flex;align-items:center;gap:4px;font-size:14px;font-weight:500}
.ask-menu small{display:block;margin-top:1px;font-size:12.5px;color:var(--muted,#5d6472)}
.ask-menu .am-ext svg{width:13px;height:13px;color:var(--muted,#5d6472)}
@media (max-width:900px){body.otus-open{margin-right:0}.otus{box-shadow:-12px 0 40px rgba(16,24,40,.25)}}
@media print{.otus{display:none}body.otus-open{margin-right:0}}
"""

JS = r"""
(function(){
  var panel=document.getElementById('otus'),btn=document.getElementById('otus-open');
  if(!panel||!btn)return;
  var body=document.getElementById('otus-body'),form=document.getElementById('otus-form'),input=document.getElementById('otus-input');
  function set(open){
    panel.hidden=!open;document.body.classList.toggle('otus-open',open);
    btn.setAttribute('aria-expanded',String(open));
    if(open)input.focus();
  }
  btn.addEventListener('click',function(){set(panel.hidden);});
  // The Ask menu: this page as Markdown, in an LLM, or as a PDF.
  var more=document.getElementById('ask-more'),menu=document.getElementById('ask-menu');
  if(more&&menu){
    function show(open){menu.hidden=!open;more.setAttribute('aria-expanded',String(open));}
    more.addEventListener('click',function(e){e.stopPropagation();show(menu.hidden);});
    document.addEventListener('click',function(e){if(!menu.hidden&&!menu.contains(e.target))show(false);});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!menu.hidden){show(false);more.focus();}});
    // The document on the page: the one open in the hub's preview, or the one shown
    // in a page's frame (a mailer, a notification page), else the page itself.
    function frameDoc(sel){
      var f=document.querySelector(sel);
      try{if(f&&f.contentDocument&&f.contentDocument.body)return f.contentDocument;}catch(e){}
      return null;
    }
    // An element as Markdown: headings, paragraphs, lists, tables, links, bold and code.
    function toMd(el,base){
      var SKIP=/^(script|style|svg|noscript|template|button|nav|form|iframe|select|input|textarea)$/i;
      var BLOCK=/^(P|DIV|H[1-6]|UL|OL|TABLE|SECTION|ARTICLE|MAIN|HEADER|FOOTER|ASIDE|PRE|BLOCKQUOTE|DETAILS|SUMMARY|FIGURE|DL|CENTER)$/;
      var win=el.ownerDocument.defaultView,out=[];
      // Hidden things, and an SRS's revision history (its appendix and removed-text marks), stay out.
      function gone(n){try{return n.hidden||n.id==='changelog'||n.id==='revPanel'||(n.matches&&n.matches('del.chg-del'))||win.getComputedStyle(n).display==='none';}catch(e){return false;}}
      function inl(n){
        if(n.nodeType===3)return n.nodeValue.replace(/\s+/g,' ');
        if(n.nodeType!==1||SKIP.test(n.tagName)||gone(n))return '';
        var t=[].map.call(n.childNodes,inl).join(''),tag=n.tagName.toLowerCase();
        try{var d=win.getComputedStyle(n).display;if(d&&d!=='inline')t=' '+t+' ';}catch(e){}
        if(tag==='strong'||tag==='b')return t.trim()?'**'+t.trim()+'** ':'';
        if(tag==='code')return '`'+t+'`';
        if(tag==='br')return '\n';
        if(tag==='img')return n.alt?'['+n.alt+'] ':'';
        if(tag==='a'&&n.getAttribute('href')&&t.trim()){var h=n.getAttribute('href');try{h=new URL(h,base).href;}catch(e){}return '['+t.trim()+']('+h+')';}
        return t;
      }
      function blk(n){
        if(n.nodeType!==1||SKIP.test(n.tagName)||gone(n))return;
        var tag=n.tagName.toLowerCase();
        if(/^h[1-6]$/.test(tag)){var h=inl(n).trim();if(h)out.push('#'.repeat(+tag[1])+' '+h);return;}
        if(tag==='ul'||tag==='ol'){[].forEach.call(n.children,function(li,i){if(li.tagName==='LI')out.push((tag==='ol'?(i+1)+'. ':'- ')+inl(li).trim().replace(/\s*\n\s*/g,' '));});return;}
        if(tag==='table'){
          var rows=[].map.call(n.querySelectorAll('tr'),function(r){return [].map.call(r.children,function(c){return inl(c).trim().replace(/\|/g,'\\|').replace(/\s*\n\s*/g,' ');});}).filter(function(r){return r.length;});
          if(rows.length){out.push('| '+rows[0].join(' | ')+' |\n|'+rows[0].map(function(){return ' --- ';}).join('|')+'|'+rows.slice(1).map(function(r){return '\n| '+r.join(' | ')+' |';}).join(''));}
          return;
        }
        if(tag==='pre'){out.push('```\n'+n.textContent.trim()+'\n```');return;}
        if(tag!=='p'&&[].some.call(n.children,function(c){return BLOCK.test(c.tagName)||c.tagName==='TABLE';})){[].forEach.call(n.children,blk);return;}
        var t=inl(n).trim();if(t)out.push(t);
      }
      blk(el);
      return out.join('\n\n').replace(/[ \t]+\n/g,'\n').replace(/ {2,}/g,' ').replace(/\n{3,}/g,'\n\n');
    }
    function fromPage(){
      var parts=[],inner=frameDoc('.mail-frame iframe'),preview=frameDoc('.preview iframe'),main=document.querySelector('main')||document.body;
      if(inner){
        var h1=main.querySelector('h1'),sum=main.querySelector('.summary');
        if(h1)parts.push('# '+h1.textContent.trim());if(sum)parts.push(sum.textContent.trim());
        parts.push(toMd(inner.body,inner.baseURI));
      }
      else if(preview)parts.push(toMd(preview.body,preview.baseURI));
      else parts.push(toMd(main,location.href));
      return Promise.resolve(parts.filter(Boolean).join('\n\n').trim()+'\n');
    }
    // The page's Markdown source: its front matter becomes its title, its paths full addresses.
    function markdown(){
      if(!menu.dataset.md)return fromPage();
      return fetch(menu.dataset.md).then(function(r){if(!r.ok)throw r;return r.text();}).then(function(t){
        t=t.replace(/\r\n/g,'\n');var title='',m=t.match(/^---\n([\s\S]*?)\n---\n/);
        if(m){var tm=m[1].match(/^title:\s*(.+)$/m);title=tm?tm[1].trim():'';t=t.slice(m[0].length);}
        t=t.replace(/(\]\()([^)\s]+)/g,function(a,p,u){return p+(/^([a-z]+:|#)/i.test(u)?u:new URL(u,location.href).href);});
        return (title?'# '+title+'\n\n':'')+t.trim()+'\n';
      });
    }
    function prompt(){return 'Read '+location.href+' and answer questions about the content.';}
    menu.addEventListener('click',function(e){
      var b=e.target.closest('button[data-act]');if(!b)return;var act=b.dataset.act,small=b.querySelector('small');
      if(act==='copy'){
        var was=small.textContent;
        markdown().then(function(t){return navigator.clipboard.writeText(t);}).then(function(){
          small.textContent='Copied';setTimeout(function(){small.textContent=was;},1600);
        }).catch(function(){small.textContent='Could not copy this page';setTimeout(function(){small.textContent=was;},2400);});
        return;
      }
      show(false);
      if(act==='view'){
        var w=window.open('','_blank');
        markdown().then(function(t){w.location=URL.createObjectURL(new Blob([t],{type:'text/plain;charset=utf-8'}));}).catch(function(){w.close();});
      }
      else if(act==='chatgpt')window.open('https://chatgpt.com/?q='+encodeURIComponent(prompt()),'_blank','noopener');
      else if(act==='claude')window.open('https://claude.ai/new?q='+encodeURIComponent(prompt()),'_blank','noopener');
      else if(act==='pdf'){
        // In the hub, the document open in it; elsewhere the page (its print layout).
        var f=document.querySelector('.preview iframe');
        try{if(f&&f.contentWindow){f.contentWindow.focus();f.contentWindow.print();return;}}catch(e){}
        window.print();
      }
    });
  }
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
    var qs=body.querySelector('.otus-qs');
    if(qs)qs.remove();
    say(q,'me');
    // Interface only: not connected to the Otus agent yet.
    say('Otus is not connected to these docs yet, so I cannot answer this one.','it');
  }
  body.addEventListener('click',function(e){var b=e.target.closest('.otus-q');if(b)ask(b.textContent);});
  form.addEventListener('submit',function(e){e.preventDefault();ask(input.value);input.value='';});
  input.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();form.requestSubmit();}});
})();
"""
