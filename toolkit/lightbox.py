"""Click a picture in a document to see it big: the SRS's lightbox, shared by
every page the docs hub opens (guides, SRSs, mailer, notification, handbook and
other pages). Put LIGHTBOX at the end of the page's body.

What opens big:
- a screenshot or picture in a figure (figure img, or figure a img in an SRS);
  pictures in one carousel (.car-track) step with the arrows and the arrow keys
- a drawn figure (an SRS's figure.fig .canvas, a guide's figure.concept svg)
- any img inside a.zoom
Escape or a click anywhere closes it.
"""

LIGHTBOX = r'''
<div class="lightbox" id="lightbox" hidden><img alt=""></div>
<style>
.lightbox{position:fixed;inset:0;z-index:2000;background:rgba(20,19,17,.85);display:flex;align-items:center;justify-content:center;padding:28px;cursor:zoom-out}
.lightbox[hidden]{display:none}
.lightbox img{max-width:96%;max-height:96%;border-radius:6px;box-shadow:0 12px 48px rgba(0,0,0,.5);background:#fff}
figure img,figure a:has(img),a.zoom,figure.fig .canvas,figure.concept svg{cursor:zoom-in}
a.zoom{display:block}figcaption a{cursor:pointer}
.lightbox .lb-svg{width:min(96vw,1500px);height:auto;max-height:94vh;background:#fff;border-radius:6px;box-shadow:0 12px 48px rgba(0,0,0,.5);padding:18px;box-sizing:border-box}
.lightbox .lb-nav{position:fixed;top:50%;transform:translateY(-50%);width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.35);background:rgba(0,0,0,.45);color:#fff;font-size:26px;line-height:1;cursor:pointer;display:flex;align-items:center;justify-content:center;z-index:2001;padding:0}
.lightbox .lb-prev{left:22px}.lightbox .lb-next{right:22px}
.lightbox .lb-nav:hover:not(:disabled){background:rgba(255,255,255,.22);border-color:rgba(255,255,255,.6)}
.lightbox .lb-nav:disabled{opacity:.3;cursor:default}
@media print{.lightbox{display:none}}
</style>
<script>
(function(){var lb=document.getElementById('lightbox'),im=lb.querySelector('img');
var gal=null,gi=0;
var prev=document.createElement('button');prev.type='button';prev.className='lb-nav lb-prev';prev.setAttribute('aria-label','Previous picture');prev.innerHTML='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg>';
var next=document.createElement('button');next.type='button';next.className='lb-nav lb-next';next.setAttribute('aria-label','Next picture');next.innerHTML='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>';
lb.appendChild(prev);lb.appendChild(next);
function sync(){var has=!!(gal&&gal.length>1);prev.style.display=has?'':'none';next.style.display=has?'':'none';
if(has){prev.disabled=gi===0;next.disabled=gi===gal.length-1}}
function openAt(n){gi=Math.max(0,Math.min(gal.length-1,n));var g=gal[gi];im.src=g.src;im.alt=g.alt||'';sync()}
function show(){lb.hidden=false;document.body.style.overflow='hidden';try{parent.postMessage({sentritecLightbox:true},'*')}catch(err){}}
function showSvg(svg){var cl=svg.cloneNode(true);cl.setAttribute('class','lb-svg');cl.removeAttribute('style');im.style.display='none';gal=null;sync();lb.appendChild(cl);show()}
document.addEventListener('click',function(e){
if(e.target.closest('.lightbox'))return;
var img=e.target.closest('figure img, a.zoom img');
if(img){var a=img.closest('a');if(a)e.preventDefault();
var track=img.closest('.car-track');
if(track){gal=Array.prototype.slice.call(track.querySelectorAll('figure img'));gi=gal.indexOf(img)}else{gal=null}
im.src=img.currentSrc||img.src;im.alt=img.alt||'';im.style.display='';sync();show();return}
var cv=e.target.closest('figure.fig .canvas');
if(cv){var s=cv.querySelector('svg');if(s)showSvg(s);return}
var c=e.target.closest('figure.concept svg');
if(c)showSvg(c);
});
prev.addEventListener('click',function(e){e.stopPropagation();if(gal)openAt(gi-1)});
next.addEventListener('click',function(e){e.stopPropagation();if(gal)openAt(gi+1)});
function close(){lb.hidden=true;im.removeAttribute('src');im.style.display='';gal=null;var cl=lb.querySelector('.lb-svg');if(cl)cl.remove();document.body.style.overflow='';try{parent.postMessage({sentritecLightbox:false},'*')}catch(err){}}
lb.addEventListener('click',close);
document.addEventListener('keydown',function(e){
if(lb.hidden)return;
if(e.key==='Escape')close();
if(gal&&e.key==='ArrowRight')openAt(gi+1);
if(gal&&e.key==='ArrowLeft')openAt(gi-1);
});
})();
</script>
'''
