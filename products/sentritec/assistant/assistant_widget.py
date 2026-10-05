# =====================================================================
# Otus — the in-document AI assistant. A dummy, scripted helper bubble.
# (Otus is the genus of scops owls; Greek "otos", eared owl — the ear
#  tufts on the mark are the namesake.)
#
# Shared by every SRS generator: each one imports ASSISTANT and splices
# it into SHELL_TAIL just before </body>. Nothing here is generated per
# document, so a change lands in all of them on the next run.
#
# It answers from a fixed keyword script — no model, no network call —
# so the same question always gives the same answer in a demo. Every
#
# To swap in a real model: replace answerFor() with a call to your
# endpoint (the typing delay and transcript already assume an async
# reply) and drop the one line in renderBot() that emits the marker.
# =====================================================================

ASSISTANT = r'''
<button class="ai-fab" id="ai-fab" type="button" aria-label="Ask Otus" title="Ask Otus — drag to move, double-click to reset">
  <svg class="ai-ico-open" viewBox="5.5 36.5 236 190" fill="none" aria-hidden="true">
    <g transform="translate(12.0000 38.4975) scale(0.294416)">
      <g class="ai-owl-head" transform="translate(29.3200 0) scale(0.920 1)">
        <g class="ai-owl-tufts" fill="var(--ai-owl-ink,#363B57)"><path d="M 114.0,120.0 L 159.2,58.1 Q 168.0,46.0 176.8,58.1 L 222.0,120.0 Z"/><path d="M 619,120.0 L 573.8,58.1 Q 565,46.0 556.2,58.1 L 511,120.0 Z"/></g>
      <path class="ai-owl-body" fill="var(--ai-owl-ink,#363B57)" d="M 196,94 L 536,94 A 190 168 0 0 1 726,262 L 726,358 A 190 168 0 0 1 536,526 L 330,526 L 212,597 Q 197,606 197,588 L 197,527 L 196,526 A 190 168 0 0 1 6,358 L 6,262 A 190 168 0 0 1 196,94 Z"/>
      
      <g class="ai-owl-centerfix" transform="translate(2 0)"><path class="ai-owl-face" fill="#fff" d="M 364,276 C 336,212 282,194 214,194 C 118,194 54,248 54,318 L 54,346 C 54,418 112,456 186,456 L 542,456 C 616,456 674,418 674,346 L 674,318 C 674,248 610,194 514,194 C 446,194 392,212 364,276 Z"/>
      <path class="ai-owl-beak" fill="var(--ai-owl-ink,#363B57)" d="M 332,350 L 396,350 Q 406,350 400,358 L 373,395 Q 364,405 355,395 L 328,358 Q 322,350 332,350 Z"/>
      <g class="ai-owl-eyes" fill="var(--ai-owl-ink,#363B57)"><circle cx="203" cy="326" r="46"/><circle cx="187" cy="310" r="13" fill="#fff" opacity=".9"/><circle cx="526" cy="326" r="46"/><circle cx="542" cy="310" r="13" fill="#fff" opacity=".9"/></g></g>
      </g>
    </g>
  </svg>
  <svg class="ai-ico-close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>
</button>

<div class="ai-panel" id="ai-panel" hidden>
  <div class="ai-head">
    <span class="ai-avatar" aria-hidden="true"><svg viewBox="5.5 36.5 236 190" fill="none" aria-hidden="true"> <g transform="translate(12.0000 38.4975) scale(0.294416)"> <g transform="translate(29.3200 0) scale(0.920 1)"> <g fill="currentColor"><g><path d="M 114.0,120.0 L 159.2,58.1 Q 168.0,46.0 176.8,58.1 L 222.0,120.0 Z"/></g><g><path d="M 619,120.0 L 573.8,58.1 Q 565,46.0 556.2,58.1 L 511,120.0 Z"/></g></g> <path fill="currentColor" d="M 196,94 L 536,94 A 190 168 0 0 1 726,262 L 726,358 A 190 168 0 0 1 536,526 L 330,526 L 212,597 Q 197,606 197,588 L 197,527 L 196,526 A 190 168 0 0 1 6,358 L 6,262 A 190 168 0 0 1 196,94 Z"/> <g transform="translate(2 0)"><path fill="#fff" d="M 364,276 C 336,212 282,194 214,194 C 118,194 54,248 54,318 L 54,346 C 54,418 112,456 186,456 L 542,456 C 616,456 674,418 674,346 L 674,318 C 674,248 610,194 514,194 C 446,194 392,212 364,276 Z"/> <path fill="currentColor" d="M 332,350 L 396,350 Q 406,350 400,358 L 373,395 Q 364,405 355,395 L 328,358 Q 322,350 332,350 Z"/> <g fill="currentColor"><circle cx="203" cy="326" r="46"/><circle cx="187" cy="310" r="13" fill="#fff" opacity=".9"/><circle cx="526" cy="326" r="46"/><circle cx="542" cy="310" r="13" fill="#fff" opacity=".9"/></g></g> </g> </g> </svg></span>
    <span class="ai-who"><b>Sentritec Otus<span class="ai-tag">UI only</span></b><i><span class="ai-dot"></span>Knowledge Assistant</i></span>
    <button class="ai-max" id="ai-max" type="button" title="Dock to right panel" aria-label="Dock to right panel"><svg class="ai-ico-max" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M15 3v18"/></svg><svg class="ai-ico-min" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M15 3v18"/><path d="m10 9-3 3 3 3"/></svg></button>
    <button class="ai-reset" id="ai-reset" type="button" title="New chat" aria-label="New chat"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/></svg></button>
  </div>
  <div class="ai-log" id="ai-log" aria-live="polite"></div>
  <form class="ai-composer" id="ai-composer">
    <textarea id="ai-input" rows="1" placeholder="Ask me anything&hellip;" autocomplete="off"></textarea>
    <button class="ai-send" id="ai-send" type="submit" title="Send" aria-label="Send"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/></svg></button>
  </form>
</div>

<style>
/* The bubble reads as both Sentritec and AI: the shell's indigo chrome
   (#454B6B) carried toward a brighter violet, which is the colour the product
   already uses for intelligent/assistive surfaces. --ai-owl-ink tints the
   owl's own markings to match. */
/* No circle — the owl stands on its own, so it carries the colour itself:
   violet body, white face mask. --ai-owl-ink is that violet. */
.ai-fab{--ai-violet:#363B57;--ai-owl-ink:#363B57;
  position:fixed;bottom:64px;right:18px;z-index:70;width:60px;height:60px;border:0;cursor:pointer;
  border-radius:50%;background:radial-gradient(120% 120% at 30% 20%,#FFFFFF 0%,#FDFDFE 65%,#F6F7FA 100%);
  border:1px solid rgba(54,59,87,.09);
  padding:0;color:#363B57;display:flex;align-items:center;justify-content:center;overflow:visible;
  box-shadow:0 2px 6px rgba(69,75,107,.18),0 10px 26px -8px rgba(97,103,148,.5);
  transition:transform .16s ease,filter .16s ease}
.ai-fab .ai-ico-open{width:44px;height:44px;overflow:visible}
.ai-fab .ai-ico-close{width:24px;height:24px;color:#363B57}

/* A slow halo, so the bubble reads as "live" without nagging. Paused on hover
   and while dragging so it never competes with a deliberate interaction. */
/* Idle: the owl breathes, and blinks every few seconds. */
/* The idle owl is still. Only a rare blink moves; everything else
   waits for hover, so motion reads as a response, not noise. */
.ai-fab .ai-ico-open{transform-origin:50% 60%}
/* Idle: the owl is still except for one rare blink. Everything else
   waits for hover, so motion reads as a response rather than noise. */
.ai-fab .ai-owl-eyes{animation:aiOwlBlink 7s ease-in-out 2s infinite;transform-origin:366px 326px;transform-box:view-box}
@keyframes aiOwlBlink{0%,90%{transform:scaleY(1)}93%,95%{transform:scaleY(.08)}98%,100%{transform:scaleY(1)}}
/* The tassel swings on its own beat — the small detail that sells it. */

/* Hover: lift, and the owl gives a knowing head-tilt. */
.ai-fab:hover{transform:translateY(-3px);box-shadow:0 5px 12px rgba(69,75,107,.24),0 18px 38px -10px rgba(97,103,148,.62)}
.ai-fab:hover .ai-ico-open{animation:aiOwlTilt .5s cubic-bezier(.3,.8,.3,1) forwards}
@keyframes aiOwlTilt{0%{transform:rotate(0) scale(1)}60%{transform:rotate(-8deg) scale(1.1)}100%{transform:rotate(-5deg) scale(1.07)}}

/* Respect a reduced-motion preference — keep the icon, drop the movement. */
@media (prefers-reduced-motion:reduce){
  .ai-typing-on::after{animation:none}
    .ai-fab .ai-ico-open,.ai-fab .ai-owl-eyes,
  .ai-fab:hover .ai-ico-open{animation:none}
}
.ai-fab{touch-action:none}
.ai-fab.ai-dragging{cursor:grabbing;transition:none;transform:none;box-shadow:0 8px 18px rgba(25,25,25,.22),0 20px 44px -10px rgba(69,75,107,.6)}
.ai-fab.ai-dragging:hover{transform:none}
body.ai-dragging{user-select:none;-webkit-user-select:none;cursor:grabbing}
/* A dragged bubble is pinned by top/left, so the default bottom/right
   anchors must be cleared or they fight the inline position. */
.ai-fab.ai-placed{bottom:auto;right:auto}
.ai-panel.ai-placed{bottom:auto;right:auto}
.ai-fab .ai-ico-close{display:none}
body.ai-open .ai-fab .ai-ico-open{display:none}
body.ai-open .ai-fab .ai-ico-close{display:block}
/* Cool-tone palette, scoped to the assistant. The host page keeps its
   warm beige; only this panel and its header are re-tinted. */
.ai-panel,.ai-head,.ai-landing{
  --surface-sunk:#F4F5F9; --rule:#E4E6EF; --rule-strong:#D3D6E3;
  --muted:#6B7088; --ink-soft:#3C4055;
}
.ai-panel{position:fixed;bottom:134px;right:18px;z-index:70;width:min(396px,calc(100vw - 36px));height:min(548px,calc(100vh - 206px));display:flex;flex-direction:column;overflow:hidden;background:var(--surface);border:1px solid var(--rule-strong);border-radius:14px;box-shadow:0 2px 6px rgba(25,25,25,.06),0 20px 50px -16px rgba(25,25,25,.45);animation:aiIn .18s cubic-bezier(.2,.7,.3,1) both}
.ai-panel[hidden]{display:none}
@keyframes aiIn{from{opacity:0;transform:translateY(8px) scale(.985)}to{opacity:1;transform:none}}

.ai-head{display:flex;align-items:center;gap:10px;padding:11px 13px;border-bottom:1px solid var(--rule);background:var(--surface-sunk,#F4F5F9);flex:none}
.ai-avatar{flex:none;width:34px;height:34px;border-radius:50%;background:#ECEDF2;color:#363B57;display:flex;align-items:center;justify-content:center}
.ai-avatar svg{width:30px;height:30px}
.ai-who{flex:1;min-width:0;display:flex;flex-direction:column}
.ai-who b{font-size:13.5px;font-weight:600;color:var(--ink);line-height:1.35;display:flex;align-items:center;gap:7px}
.ai-tag{font-size:9.5px;font-weight:600;letter-spacing:.07em;text-transform:uppercase;
  color:var(--muted);background:var(--surface-sunk,#F4F5F9);border:1px solid var(--rule);
  border-radius:4px;padding:1px 5px;line-height:1.5}
.ai-who i{font-style:normal;font-size:11px;color:var(--muted);display:flex;align-items:center;gap:5px;line-height:1.3}
.ai-dot{width:6px;height:6px;border-radius:50%;background:#10B981;flex:none}
.ai-max{flex:none;border:0;background:none;color:var(--muted);width:28px;height:28px;border-radius:50%;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0;transition:color .14s ease,background .14s ease,transform .18s ease}
.ai-max:hover{color:var(--ink);background:rgba(54,59,87,.08)}
.ai-max svg{width:14px;height:14px}
.ai-max .ai-ico-min{display:none}
body.ai-docked .ai-max .ai-ico-max{display:none}
body.ai-docked .ai-max .ai-ico-min{display:block}

/* Docked: a full-height rail on the right. The document is pushed left by the
   same width so the two never overlap, and the FAB hides — the rail is already
   open, so a floating button over it would have nothing to toggle back to. */
body.ai-docked .ai-panel,body.ai-docked .ai-panel.ai-placed{top:0;bottom:0;right:0;left:auto;width:var(--ai-rail,400px);max-width:100vw;height:auto;border-radius:0;border-top:0;border-right:0;border-bottom:0;animation:aiDockIn .2s cubic-bezier(.2,.7,.3,1) both}
@keyframes aiDockIn{from{opacity:0;transform:translateX(16px)}to{opacity:1;transform:none}}
body.ai-docked .ai-fab{display:none}
/* Shift the page, the sticky contents bar and the glossary/zoom controls clear
   of the rail. Everything fixed-position needs the same nudge. */
body.ai-docked{margin-right:var(--ai-rail,400px)}
body.ai-docked .toc-bar{right:var(--ai-rail,400px)}
body.ai-docked .gloss-fab{right:calc(var(--ai-rail,400px) + 18px)}
body.ai-docked .zoom-ctl{right:calc(var(--ai-rail,400px) + 18px)}
body.ai-docked .lightbox{right:var(--ai-rail,400px)}
@media (max-width:900px){
  /* Too narrow to show document and rail side by side — the rail covers. */
  body.ai-docked{margin-right:0}
  body.ai-docked .ai-panel{width:min(400px,100vw)}
  body.ai-docked .toc-bar,body.ai-docked .lightbox{right:0}
}
.ai-reset{flex:none;border:0;background:none;color:var(--muted);width:28px;height:28px;border-radius:50%;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0;transition:color .14s ease,background .14s ease,transform .18s ease}
.ai-reset:hover{color:var(--ink);background:rgba(54,59,87,.08)}
.ai-reset svg{width:14px;height:14px}

/* Landing screen — centred intro shown before the first question. */
.ai-landing{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;
  text-align:center;padding:14px 22px 26px;gap:0;animation:aiLandIn .32s cubic-bezier(.2,.7,.3,1) both}
@keyframes aiLandIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.ai-land-avatar{position:relative;overflow:visible;flex:none;margin-bottom:16px;
  color:var(--ai-owl-ink,#363B57);display:flex;align-items:center;justify-content:center;
  filter:drop-shadow(0 4px 10px rgba(54,59,87,.18))}
.ai-land-avatar > svg{width:96px;height:96px}
.ai-land-avatar .ai-land-avatar .ai-land-title{margin:0 0 3px;font-size:20px;font-weight:650;letter-spacing:-.015em;
  color:var(--ink);line-height:1.3}
.ai-land-copy{margin:0;font-size:13px;line-height:1.7;color:var(--muted);max-width:32ch}
.ai-land-copy b{color:var(--ink);font-weight:600}
.ai-land-role{font-size:10.5px;margin:0 0 18px;letter-spacing:.09em;text-transform:uppercase;
  font-weight:600;color:var(--chrome-soft,#8389B5)}
/* Blinking caret, shown only on the line currently being typed. */
.ai-land-copy{min-height:1.65em}
.ai-typing-on::after{content:'';display:inline-block;width:2px;height:1em;
  margin-left:2px;vertical-align:-.14em;background:var(--ai-owl-ink,#363B57);
  animation:aiCaret .75s step-end infinite}
@keyframes aiCaret{0%,100%{opacity:1}50%{opacity:0}}
/* Header controls animate on hover so the bare icons still feel live. */
.ai-max svg,.ai-reset svg{transition:transform .22s cubic-bezier(.3,.8,.3,1)}
.ai-max:hover{transform:translateY(-1px)}
.ai-max:hover svg{transform:scale(1.1)}
.ai-max:active svg{transform:scale(.94)}
.ai-reset:hover{transform:translateY(-1px)}
.ai-reset:hover svg{transform:rotate(-90deg)}
.ai-reset:active svg{transform:rotate(-90deg) scale(.94)}
@media (prefers-reduced-motion:reduce){
  .ai-max svg,.ai-reset svg,.ai-max:hover,.ai-reset:hover{transition:none;transform:none}
}
.ai-log{flex:1;min-height:0;overflow-y:auto;padding:15px 13px 8px;display:flex;flex-direction:column;gap:12px;scrollbar-width:thin}
.ai-log::-webkit-scrollbar{width:6px}
.ai-log::-webkit-scrollbar-thumb{background:rgba(0,0,0,.17);border-radius:3px}
.ai-turn{display:flex;max-width:88%;align-self:flex-start}
.ai-turn.me{align-self:flex-end;flex-direction:row-reverse}
.ai-bubble{border-radius:14px;padding:9px 13px;font-size:13px;line-height:1.58;color:var(--ink-soft)}
.ai-turn.bot .ai-bubble{background:var(--surface-sunk,#F4F5F9);border:1px solid var(--rule);border-top-left-radius:4px}
.ai-turn.me .ai-bubble{background:var(--chrome);color:#fff;border-top-right-radius:4px}
.ai-bubble p{margin:0 0 7px}
.ai-bubble p:last-child{margin-bottom:0}
.ai-bubble ul{margin:0 0 7px;padding-left:17px}
.ai-bubble li{margin:2px 0}
.ai-bubble strong{font-weight:600;color:var(--ink)}
.ai-turn.me .ai-bubble strong{color:#fff}

.ai-cites{display:flex;flex-wrap:wrap;gap:5px;margin-top:9px}
.ai-cite{display:inline-flex;align-items:center;gap:4px;font-size:10.5px;font-weight:500;font-family:"IBM Plex Mono",monospace;color:var(--chrome);background:#fff;border:1px solid var(--rule-strong);border-radius:999px;padding:2px 8px;cursor:pointer;text-decoration:none}
.ai-cite:hover{background:#EEEFF5;border-color:var(--chrome-soft,#8389B5)}
.ai-cite svg{width:10px;height:10px;flex:none}

.ai-typing{display:flex;gap:4px;padding:4px 1px}
.ai-typing i{width:5px;height:5px;border-radius:50%;background:#A9A9B6;animation:aiBlink 1.25s infinite ease-in-out}
.ai-typing i:nth-child(2){animation-delay:.18s}
.ai-typing i:nth-child(3){animation-delay:.36s}
@keyframes aiBlink{0%,70%,100%{opacity:.28;transform:translateY(0)}35%{opacity:1;transform:translateY(-2px)}}


.ai-composer{display:flex;align-items:flex-end;gap:8px;padding:12px 13px 14px;flex:none}
.ai-composer textarea{flex:1;resize:none;font:inherit;font-size:13px;color:var(--ink);background:#fff;border:1px solid var(--rule-strong);border-radius:18px;padding:9px 15px;line-height:1.5;max-height:92px;font-family:inherit;overflow-y:hidden;scrollbar-width:thin}
.ai-composer textarea.is-full{overflow-y:auto}
.ai-composer textarea:focus{outline:none;border-color:var(--chrome-soft,#8389B5);box-shadow:0 0 0 3px rgba(97,103,148,.12)}
.ai-send{flex:none;width:34px;height:34px;border-radius:50%;border:0;background:#191919;color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer}
.ai-send:hover{background:#000}
.ai-send:disabled{background:#D6D6DE;cursor:default}
.ai-send svg{width:16px;height:16px;position:relative;left:-1.2px;top:1.2px}

@media (max-width:620px){
  .ai-fab{bottom:58px;right:14px;width:54px;height:54px}
  .ai-panel{bottom:124px;right:14px;height:min(500px,calc(100vh - 182px))}
}
@media print{.ai-fab,.ai-panel{display:none}body.ai-docked{margin-right:0}}
</style>

<script>
(function(){
  // ---------------- the whole "intelligence" of this mockup ----------------
  // keys: lowercase substrings — most hits wins, earlier entry breaks a tie.
  var SCRIPT = [
    {keys:['door state','door status','enabled','disabled','expired','states'],
     html:'<p>A door carries one of three access states:</p><ul>'
        + '<li><strong>Enabled</strong> &mdash; the door honours access levels normally.</li>'
        + '<li><strong>Disabled</strong> &mdash; nobody gets through, whatever their access level.</li>'
        + '<li><strong>Expired</strong> &mdash; the door&rsquo;s own validity period has passed, so it stops honouring access levels until you extend it.</li></ul>'
        + '<p>Door state is separate from a device being online, and separate from whether a user&rsquo;s app access is active.</p>',
     cites:['Access Control Structure &sect;4']},

    {keys:['access level','get access','how access works','grant access','chain','schedule','assign access','access to a door'],
     html:'<p>Access is a chain, and every link has to hold:</p><ul>'
        + '<li>A <strong>user</strong> (or a user group they belong to)</li>'
        + '<li>is assigned an <strong>access level</strong>,</li>'
        + '<li>which lists <strong>doors</strong> plus a <strong>schedule</strong>,</li>'
        + '<li>and the door itself must be <strong>Enabled</strong>.</li></ul>'
        + '<p>Granting access to a group is the usual route &mdash; it keeps one change from turning into forty.</p>',
     cites:['Access Control Structure &sect;2']},

    {keys:['credential','card','qr','pin','face','mobile pass','badge'],
     html:'<p>Phase 1 supports three device types, so three credential shapes:</p><ul>'
        + '<li><strong>Card</strong> &mdash; on a card reader.</li>'
        + '<li><strong>QR + PIN</strong> &mdash; the QR comes from Sentritec Pass or a temporary-key email; the PIN is the backup.</li>'
        + '<li><strong>QR + PIN + Face</strong> &mdash; same, with face recognition enrolled on the device.</li></ul>'
        + '<p>A user can hold more than one. Revoking a credential doesn&rsquo;t remove their access level &mdash; it just takes away that way in.</p>',
     cites:['Users SRS FR-05']},

    {keys:['add user','import','csv','invite','onboard','new user','bulk'],
     html:'<p>Three routes, depending on volume:</p><ul>'
        + '<li><strong>Add user</strong> &mdash; one person, filled in by hand.</li>'
        + '<li><strong>Import users</strong> &mdash; CSV upload, validated row by row before anything is written.</li>'
        + '<li><strong>SCIM groups</strong> &mdash; pulled from your directory and kept in step automatically.</li></ul>'
        + '<p>You can add people before any access level exists; they just won&rsquo;t open anything until one is assigned.</p>',
     cites:['Users SRS FR-02','Users SRS FR-03']},

    {keys:['denied','cannot open',"can't unlock",'cant unlock','rejected','troubleshoot','not working','refused'],
     html:'<p>Work down the chain &mdash; the first broken link is the answer:</p><ul>'
        + '<li>Is the user&rsquo;s <strong>status</strong> active, and their validity period current?</li>'
        + '<li>Do they hold an <strong>access level</strong> covering that door?</li>'
        + '<li>Does the level&rsquo;s <strong>schedule</strong> cover the time they tried?</li>'
        + '<li>Is the door <strong>Enabled</strong> rather than Disabled or Expired?</li>'
        + '<li>Is the <strong>device</strong> online, and the credential still valid?</li></ul>'
        + '<p>The activity log records which check failed on each attempt.</p>',
     cites:['Access Control Structure &sect;3']},

    {keys:['device','reader','offline','firmware','heartbeat','hardware'],
     html:'<p>Phase 1 ships three device types: <strong>Card Reader</strong>, <strong>QR&nbsp;+&nbsp;PIN</strong>, and <strong>QR&nbsp;+&nbsp;PIN&nbsp;+&nbsp;Face Recognition</strong>.</p>'
        + '<p>Each is attached to a door; the dashboard shows online or offline from its last heartbeat. A device going offline doesn&rsquo;t change the door&rsquo;s access state &mdash; the door stays Enabled, there&rsquo;s simply nothing reading credentials at it.</p>',
     cites:['Dashboard SRS FR-02']},

    {keys:['visitor','temporary','guest','contractor','one-off','temp key','short term'],
     html:'<p>Issue a <strong>temporary key</strong>. It emails a QR plus a six-digit backup PIN, scoped to the doors you pick and a fixed window.</p>'
        + '<p>The email is the credential &mdash; the visitor needs no app and no account, and the key stops working when the window closes. Nothing to revoke afterwards.</p>',
     cites:['Temporary Key mailer']},

    {keys:['report','export','audit','activity log','attendance','history'],
     html:'<p>The <strong>Activity Log</strong> holds every access attempt &mdash; who, which door, when, and whether it was granted or denied, with the reason.</p>'
        + '<p>Filter by site, door, user or date range, then export the filtered view to CSV. The export carries the filters, not the whole log.</p>',
     cites:['Activity Log module']},

    {keys:['admin','role','permission','who can','rights'],
     html:'<p>Portal admins are separate from door users &mdash; an admin manages the portal, a user walks through doors. Someone can be both, as two records.</p>'
        + '<p>What an admin may do comes from their <strong>role</strong>: a named set of permissions you write once and assign. Changing the role changes every admin holding it.</p>',
     cites:['Admins, Roles &amp; Permissions SRS']},

    {keys:['lockdown','emergency','evacuate','release','panic'],
     html:'<p>A <strong>lockdown</strong> overrides access levels for the doors in its scope &mdash; while it&rsquo;s active nobody passes, regardless of level or schedule.</p>'
        + '<p>It&rsquo;s the one create action the portal paints red. Releasing it returns each door to the state it held before.</p>',
     cites:['Lockdowns module']},

    {keys:['=hi','=hello','=hey','=yo','good morning','good afternoon','good evening','greetings'],
     html:'<p>Hi there! What would you like to know about this documentation?</p>'},
    {keys:['thank','=thx','appreciate','cheers','=ta'],
     html:'<p>Happy to help! Ask me anything else whenever you need it.</p>'},
    {keys:['who are you','who r u','what are you','your name','about you','introduce',
           'what can you do','what do you do','help me','how can you help'],
     html:'<p>I&rsquo;m <strong>Otus</strong>, the Sentritec knowledge assistant. '
        + 'I answer questions about this documentation &mdash; the access chain, door '
        + 'states, credentials, users, devices and the rest.</p>'
        + '<p>Ask in your own words and I&rsquo;ll point you to the right part of the spec.</p>'},
    {keys:['this document','this srs','what is this','about this','summar','overview','section','contents'],
     html:'<p>This is a Software Requirements Specification. Section&nbsp;1 sets purpose and scope, section&nbsp;2 covers roles and constraints, and section&nbsp;3 carries the module spec &mdash; one sheet per functional requirement, each with a flow diagram, a field table and screenshots.</p>'
        + '<p>Use the Contents bar at the top to jump to an FR.</p>'},
  ];


  var MISS_OPENERS = [
    'Sorry, that&rsquo;s outside what I know &mdash; but I&rsquo;m happy to help with anything else!',
    'Afraid I don&rsquo;t know that one! Feel free to ask me something else.',
    'That&rsquo;s a bit beyond me, sorry! Happy to help with anything else though.'
  ];
  var missN = 0;
  function missReply(){
    var opener = MISS_OPENERS[missN % MISS_OPENERS.length];
    missN++;
    return {html:'<p>' + opener + '</p>', plain:true};
  }
  var MISS = {html:'<p>Sorry, that&rsquo;s outside what I know &mdash; but I&rsquo;m happy to help with anything else!</p>', plain:true};


  function answerFor(text){
    // Fold curly apostrophes so "can’t" matches the "can't" key.
    var q = text.toLowerCase().replace(/[‘’]/g, "'");
    var best = null, bestHits = 0;
    for (var i = 0; i < SCRIPT.length; i++){
      var hits = 0, k = SCRIPT[i].keys;
      for (var j = 0; j < k.length; j++){
        var key = k[j];
        if (key.charAt(0) === '='){
          // whole-word only — 'hi' must not match inside 'this'
          if (new RegExp('\\b' + key.slice(1) + '\\b').test(q)) hits++;
        } else if (q.indexOf(key) !== -1) hits++;
      }
      if (hits > bestHits){ best = SCRIPT[i]; bestHits = hits; }
    }
    return best || missReply();
  }

  // ---------------- render ----------------
  var fab = document.getElementById('ai-fab'), panel = document.getElementById('ai-panel');
  var log = document.getElementById('ai-log');
  var form = document.getElementById('ai-composer'), input = document.getElementById('ai-input');
  var send = document.getElementById('ai-send');
  if (!fab || !panel) return;
  // Inside the docs hub the shell shows its own assistant, so a second bubble
  // in the framed document would double up. Hide this one when embedded.
  try {
    if (window.self !== window.top) {
      fab.style.display = 'none';
      panel.parentNode && panel.parentNode.removeChild(panel);
      return;
    }
  } catch (e) { /* cross-origin frame — leave the widget as-is */ }

  var CITE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a2.5 2.5 0 0 1 0-5H20"/></svg>';

  function down(){ log.scrollTop = log.scrollHeight; }

  // On the first question the splash gives way to the transcript, which
  // opens with Otus's own greeting bubble so he is still speaking.
  function clearLanding(){
    var l = log.querySelector('.ai-landing');
    if (!l) return;
    l.parentNode.removeChild(l);
    bot({html:'<p>Hi, I&rsquo;m <strong>Otus</strong>, your knowledge assistant. '
            + 'I&rsquo;m here to help answer your questions and guide you through '
            + 'the system.</p>', plain:true});
  }

  function me(text){
    clearLanding();
    var t = document.createElement('div');
    t.className = 'ai-turn me';
    var safe = text.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
    t.innerHTML = '<div class="ai-bubble">' + safe + '</div>';
    log.appendChild(t); down();
  }

  function bot(entry){
    var t = document.createElement('div');
    t.className = 'ai-turn bot';
    var body = entry.html;
    if (entry.cites){
      body += '<div class="ai-cites">';
      for (var i = 0; i < entry.cites.length; i++)
        body += '<span class="ai-cite">' + CITE + entry.cites[i] + '</span>';
      body += '</div>';
    }
    // Mockup marker — delete this block once answers are real.
    t.innerHTML = '<div class="ai-bubble">' + body + '</div>';
    log.appendChild(t); down();
  }

  function typing(){
    var t = document.createElement('div');
    t.className = 'ai-turn bot';
    t.innerHTML = ''
      + '<div class="ai-bubble"><div class="ai-typing"><i></i><i></i><i></i></div></div>';
    log.appendChild(t); down();
    return t;
  }


  var busy = false;

  function ask(text){
    var q = (text || '').trim();
    if (!q || busy) return;
    busy = true; send.disabled = true;
    me(q);
    input.value = ''; input.style.height = 'auto';
    var entry = answerFor(q), ghost = typing();
    // Pause scaled to answer length, so longer replies feel considered.
    setTimeout(function(){
      ghost.parentNode && ghost.parentNode.removeChild(ghost);
      bot(entry);
      busy = false; send.disabled = false; input.focus();
    }, Math.min(1400, 400 + entry.html.length * 1.5));
  }

  // A centred landing screen rather than a first chat bubble: avatar,
  // title, then a short first-person line. It is replaced by the
  // transcript as soon as the first question is asked.
  function landing(){
    var w = document.createElement('div');
    w.className = 'ai-landing';
    w.innerHTML =
      '<span class="ai-land-avatar">'
      + '<svg viewBox="5.5 36.5 236 190" fill="none" aria-hidden="true"> <g transform="translate(12.0000 38.4975) scale(0.294416)"> <g transform="translate(29.3200 0) scale(0.920 1)"> <g fill="currentColor"><path d="M 114.0,120.0 L 159.2,58.1 Q 168.0,46.0 176.8,58.1 L 222.0,120.0 Z"/><path d="M 619,120.0 L 573.8,58.1 Q 565,46.0 556.2,58.1 L 511,120.0 Z"/></g></g> <path fill="currentColor" d="M 196,94 L 536,94 A 190 168 0 0 1 726,262 L 726,358 A 190 168 0 0 1 536,526 L 330,526 L 212,597 Q 197,606 197,588 L 197,527 L 196,526 A 190 168 0 0 1 6,358 L 6,262 A 190 168 0 0 1 196,94 Z"/> <g transform="translate(2 0)"><path fill="#fff" d="M 364,276 C 336,212 282,194 214,194 C 118,194 54,248 54,318 L 54,346 C 54,418 112,456 186,456 L 542,456 C 616,456 674,418 674,346 L 674,318 C 674,248 610,194 514,194 C 446,194 392,212 364,276 Z"/> <path fill="currentColor" d="M 332,350 L 396,350 Q 406,350 400,358 L 373,395 Q 364,405 355,395 L 328,358 Q 322,350 332,350 Z"/> <g fill="currentColor"><circle cx="203" cy="326" r="46"/><circle cx="187" cy="310" r="13" fill="#fff" opacity=".9"/><circle cx="526" cy="326" r="46"/><circle cx="542" cy="310" r="13" fill="#fff" opacity=".9"/></g></g> </g> </g> </svg></span>'
      + '<h2 class="ai-land-title">Hi, I&rsquo;m Otus</h2>'
      + '<p class="ai-land-copy ai-land-role" id="ai-type-1"></p>'
      + '<p class="ai-land-copy" id="ai-type-2"></p>'
;
    log.appendChild(w);
    typeGreeting(w);
  }

  // Types the greeting out as if Otus were speaking. Each line fills
  // character by character behind a blinking caret, then the caret moves
  // to the next line. Cancelled if the panel is reset mid-type.
  var typeTimer = null;
  function typeGreeting(root){
    var LINES = [
      {el: root.querySelector('#ai-type-1'),
       html: 'Your knowledge base assistant.'},
      {el: root.querySelector('#ai-type-2'),
       html: 'I’m here to help answer your questions and guide you '
           + 'through the system.'}
    ];
    // Walk the markup so tags are emitted whole and never half-typed.
    function tokens(html){
      var out = [], i = 0;
      while (i < html.length){
        if (html[i] === '<'){ var j = html.indexOf('>', i); out.push(html.slice(i, j + 1)); i = j + 1; }
        else { out.push(html[i]); i++; }
      }
      return out;
    }
    var li = 0;
    function runLine(){
      if (li >= LINES.length) return;
      var line = LINES[li], toks = tokens(line.html), k = 0, acc = '';
      line.el.classList.add('ai-typing-on');
      (function step(){
        if (k >= toks.length){
          line.el.classList.remove('ai-typing-on');
          li++; typeTimer = setTimeout(runLine, 260); return;
        }
        acc += toks[k++];
        line.el.innerHTML = acc;
        // punctuation gets a beat, so it reads like speech not a printer
        var last = acc[acc.length - 1];
        var d = (last === '.' || last === '!') ? 180 : (last === ',' ? 90 : 18);
        typeTimer = setTimeout(step, d);
      })();
    }
    typeTimer = setTimeout(runLine, 420);
  }

  function reset(){
    if (typeTimer) { clearTimeout(typeTimer); typeTimer = null; }
    log.innerHTML = ''; landing();
    input.value = ''; input.style.height = 'auto';
    busy = false; send.disabled = false;
  }

  // Maximize — dock the panel as a full-height right rail, document shifted left.
  // ------------------------------------------------------------------
  // Drag the bubble anywhere. Pointer events cover mouse, pen and touch in
  // one path. The position is kept as top/left and clamped to the viewport
  // so the bubble can never be dragged out of reach.
  // ------------------------------------------------------------------
  var MARGIN = 8;                 // keep this much clear of every edge
  var DRAG_SLOP = 4;              // px of movement before it counts as a drag
  var pos = null;                 // {left, top} once the bubble has been moved
  var drag = null;                // live gesture state
  var moved = false;              // consumed by the click handler

  function clamp(left, top){
    var w = fab.offsetWidth || 60, h = fab.offsetHeight || 60;
    return {
      left: Math.max(MARGIN, Math.min(window.innerWidth - w - MARGIN, left)),
      top:  Math.max(MARGIN, Math.min(window.innerHeight - h - MARGIN, top))
    };
  }

  // Place the panel next to the bubble, flipping to whichever side has room.
  function placePanel(){
    if (!pos || document.body.classList.contains('ai-docked')){
      panel.classList.remove('ai-placed');
      panel.style.left = panel.style.top = '';
      return;
    }
    panel.classList.add('ai-placed');
    var pw = panel.offsetWidth || 396, ph = panel.offsetHeight || 548;
    var fw = fab.offsetWidth || 60,  fh = fab.offsetHeight || 60;
    // Prefer above the bubble; drop below when the top edge is too close.
    var top = pos.top - ph - 10;
    if (top < MARGIN) top = Math.min(pos.top + fh + 10, window.innerHeight - ph - MARGIN);
    // Right-align the panel with the bubble, then pull it back inside.
    var left = pos.left + fw - pw;
    left = Math.max(MARGIN, Math.min(window.innerWidth - pw - MARGIN, left));
    panel.style.left = left + 'px';
    panel.style.top  = Math.max(MARGIN, top) + 'px';
  }

  function applyPos(){
    if (!pos) return;
    fab.classList.add('ai-placed');
    fab.style.left = pos.left + 'px';
    fab.style.top  = pos.top + 'px';
    placePanel();
  }

  function savePos(){
    try {
      localStorage.setItem('srs.ai.pos', pos ? JSON.stringify(pos) : '');
    } catch (e) {}
  }

  fab.addEventListener('pointerdown', function(e){
    if (e.button != null && e.button !== 0) return;   // left button / touch only
    var r = fab.getBoundingClientRect();
    drag = {dx: e.clientX - r.left, dy: e.clientY - r.top, x0: e.clientX, y0: e.clientY};
    moved = false;
    try { fab.setPointerCapture(e.pointerId); } catch (err) {}
  });

  fab.addEventListener('pointermove', function(e){
    if (!drag) return;
    if (!moved){
      // Ignore tiny jitters so a plain click still opens the panel.
      if (Math.abs(e.clientX - drag.x0) < DRAG_SLOP &&
          Math.abs(e.clientY - drag.y0) < DRAG_SLOP) return;
      moved = true;
      fab.classList.add('ai-dragging');
      document.body.classList.add('ai-dragging');
    }
    e.preventDefault();
    pos = clamp(e.clientX - drag.dx, e.clientY - drag.dy);
    applyPos();
  });

  function endDrag(e){
    if (!drag) return;
    drag = null;
    try { fab.releasePointerCapture(e.pointerId); } catch (err) {}
    fab.classList.remove('ai-dragging');
    document.body.classList.remove('ai-dragging');
    if (moved) savePos();
  }
  fab.addEventListener('pointerup', endDrag);
  fab.addEventListener('pointercancel', endDrag);

  // Keep the bubble on screen when the window is resized.
  window.addEventListener('resize', function(){
    if (!pos) return;
    pos = clamp(pos.left, pos.top);
    applyPos();
  });

  // Double-click returns the bubble to its default corner.
  fab.addEventListener('dblclick', function(){
    pos = null;
    fab.classList.remove('ai-placed');
    fab.style.left = fab.style.top = '';
    panel.classList.remove('ai-placed');
    panel.style.left = panel.style.top = '';
    savePos();
  });

  // Restore a position saved in an earlier visit.
  try {
    var raw = localStorage.getItem('srs.ai.pos');
    if (raw){
      var p = JSON.parse(raw);
      if (p && typeof p.left === 'number' && typeof p.top === 'number'){
        pos = clamp(p.left, p.top);
        applyPos();
      }
    }
  } catch (e) {}

  var maxBtn = document.getElementById('ai-max');
  function setDocked(on){
    document.body.classList.toggle('ai-docked', on);
    maxBtn.title = on ? 'Restore to bubble' : 'Dock to right panel';
    maxBtn.setAttribute('aria-label', maxBtn.title);
    try { localStorage.setItem('srs.ai.docked', on ? '1' : '0'); } catch (e) {}
    placePanel();          // rail ignores the dragged spot; bubble mode honours it
    down();
  }
  maxBtn.addEventListener('click', function(){
    setDocked(!document.body.classList.contains('ai-docked'));
  });

  function close(){
    panel.hidden = true;
    document.body.classList.remove('ai-open');
    document.body.classList.remove('ai-docked');   // never leave the page shifted
  }

  fab.addEventListener('click', function(){
    if (moved){ moved = false; return; }   // that gesture was a drag, not a click
    if (!panel.hidden){ close(); return; }
    panel.hidden = false;
    document.body.classList.add('ai-open');
    // Reopen in whichever mode was last used.
    var wasDocked = false;
    try { wasDocked = localStorage.getItem('srs.ai.docked') === '1'; } catch (e) {}
    setDocked(wasDocked);
    if (!log.children.length) reset();
    placePanel();          // sit next to wherever the bubble was dragged
    input.focus();
  });

  document.getElementById('ai-reset').addEventListener('click', reset);
  form.addEventListener('submit', function(e){ e.preventDefault(); ask(input.value); });
  input.addEventListener('keydown', function(e){
    if (e.key === 'Enter' && !e.shiftKey){ e.preventDefault(); ask(input.value); }
  });
  input.addEventListener('input', function(){
    input.style.height = 'auto';
    var h = Math.min(input.scrollHeight, 92);
    input.style.height = h + 'px';
    // Only scroll once the box has stopped growing — otherwise the
    // browser shows a scrollbar on a single-line field.
    input.classList.toggle('is-full', input.scrollHeight > 92);
  });
  // Esc closes the panel, matching the glossary and lightbox.
  document.addEventListener('keydown', function(e){
    if (e.key === 'Escape' && !panel.hidden){ close(); }
  });

  // Clicking away closes the panel. Mousedown rather than click, so the panel
  // goes as soon as the press lands. Two things must NOT close it:
  //   - a press on the bubble, which runs its own toggle and would otherwise
  //     close here and reopen there;
  //   - a press that began inside the panel and drifted out (selecting text),
  //     which arrives as a press on the panel itself.
  // The docked rail is left alone: it is a deliberate side-by-side reading
  // mode, so clicking into the document should not dismiss it.
  function closeOnOutside(target){
    if (panel.hidden) return;
    if (document.body.classList.contains('ai-docked')) return;
    if (target && (panel.contains(target) || fab.contains(target))) return;
    close();
  }

  document.addEventListener('mousedown', function(e){ closeOnOutside(e.target); });

  // A click inside an <iframe> never reaches this document, so the two cases
  // below cover a page that frames its content (the docs hub):
  //   - blur fires when focus moves into the frame;
  //   - same-origin frames get the listener attached directly, which also
  //     catches a second click once the frame already has focus.
  window.addEventListener('blur', function(){
    if (document.activeElement && document.activeElement.tagName === 'IFRAME'){
      closeOnOutside(null);
    }
  });

  function watchFrames(){
    var frames = document.getElementsByTagName('iframe');
    for (var i = 0; i < frames.length; i++){
      var f = frames[i];
      if (f.__aiWatched) continue;
      try {
        var d = f.contentDocument;
        if (!d) continue;                       // not loaded, or cross-origin
        d.addEventListener('mousedown', function(){ closeOnOutside(null); });
        f.__aiWatched = true;
      } catch (err) { /* cross-origin — blur above still covers it */ }
    }
  }
  // Frames are swapped in as the user browses, so re-scan after each load.
  document.addEventListener('load', watchFrames, true);
  watchFrames();
})();
</script>
'''
