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
<div class="ai-greet" id="ai-greet" role="status" aria-live="polite">
  <p>Hi there! I&rsquo;m Otus, your TimeTec AI assistant. Tell me what you&rsquo;d like to know, and I&rsquo;ll do my best to guide you.</p>
  <button class="ai-greet-x" id="ai-greet-x" type="button" aria-label="Dismiss greeting" title="Dismiss">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>
  </button>
</div>
<button class="ai-fab" id="ai-fab" type="button" aria-label="Ask Otus">
  <span class="ai-ico-wrap"><svg class="ai-ico-open" viewBox="5.5 8 318 224.5" fill="none" aria-hidden="true">
    <g transform="translate(12.0000 38.4975) scale(0.294416)">
      <g class="ai-owl-head" transform="translate(29.3200 0) scale(0.920 1)">
        <g class="ai-owl-tufts" fill="var(--ai-owl-ink,#1059DA)"><g class="ai-owl-ear ai-owl-ear-l"><path d="M 193.5,148.4 L 107.7,139.6 C 99.3,114.5 99.3,88.1 106.4,67 C 111.6,51.1 125.7,38.8 137.2,33.5 Q 140.7,32.6 142.4,35.7 L 221.1,96.4 Z"/></g><g class="ai-owl-ear ai-owl-ear-r"><path d="M 538.5,148.4 L 624.3,139.6 C 632.7,114.5 632.7,88.1 625.6,67 C 620.4,51.1 606.3,38.8 594.8,33.5 Q 591.3,32.6 589.6,35.7 L 510.9,96.4 Z"/></g></g>
      <path class="ai-owl-body" fill="var(--ai-owl-ink,#1059DA)" d="M 196,94 L 536,94 A 190 168 0 0 1 726,262 L 726,358 A 190 168 0 0 1 536,526 L 345,526 C 300,528 258,562 222,593 C 205,608 193,603 195,584 L 197,527 L 196,526 A 190 168 0 0 1 6,358 L 6,262 A 190 168 0 0 1 196,94 Z"/>
      
      <g class="ai-owl-centerfix" transform="translate(2 0)"><path class="ai-owl-face" fill="#fff" d="M 364,237.5 A 156 148 0 0 0 228,162 A 156 148 0 0 0 72,310 A 156 148 0 0 0 228,458 L 500,458 A 156 148 0 0 0 656,310 A 156 148 0 0 0 500,162 A 156 148 0 0 0 364,237.5 Z"/>
      <path class="ai-owl-beak" fill="#1A1A1A" d="M 332,350 L 396,350 Q 406,350 400,358 L 373,395 Q 364,405 355,395 L 328,358 Q 322,350 332,350 Z"/>
      <g class="ai-owl-eyes"><g class="ai-owl-eye"><circle cx="208" cy="310" r="72" fill="#2C7BEA"/><circle class="ai-owl-pupil" cx="212" cy="314" r="44" fill="#0A2C82"/><circle class="ai-owl-glint" cx="190" cy="292" r="16" fill="#fff"/></g><g class="ai-owl-eye"><circle cx="520" cy="310" r="72" fill="#2C7BEA"/><circle class="ai-owl-pupil" cx="524" cy="314" r="44" fill="#0A2C82"/><circle class="ai-owl-glint" cx="502" cy="292" r="16" fill="#fff"/></g></g>
      </g></g>
      <!-- Thinking: three dots rising away from the right tuft. -->
      <g class="ai-owl-think" fill="#3B82F6">
        <circle cx="754" cy="46" r="28"/>
        <circle cx="838" cy="46" r="28"/>
        <circle cx="922" cy="46" r="28"/>
      </g>
      <!-- Puzzled: a question mark above the right tuft. -->
      <g class="ai-owl-ask" fill="none" stroke="#3B82F6" stroke-width="40"
         stroke-linecap="round" stroke-linejoin="round">
        <path d="M 712,22 q 0,-46 46,-46 q 44,0 44,42 q 0,31 -42,48 q -17,7 -17,27"/>
        <path d="M 743,156 l 0,2"/>
      </g>
      </g>
    </g>
  </svg></span>
  <svg class="ai-ico-close" viewBox="0 0 48 48" fill="none" aria-hidden="true">
    <circle cx="24" cy="24" r="23" fill="#F2F6FB"/>
    <path d="M17.5 17.5 30.5 30.5M30.5 17.5 17.5 30.5" stroke="#0050B5" stroke-width="1.9" stroke-linecap="round"/>
  </svg>
</button>

<div class="ai-panel" id="ai-panel" hidden>
  <div class="ai-head">
    <span class="ai-avatar"><svg viewBox="5.5 8 318 224.5" fill="none" aria-hidden="true">
    <g transform="translate(12.0000 38.4975) scale(0.294416)">
      <g class="ai-owl-head" transform="translate(29.3200 0) scale(0.920 1)">
        <g class="ai-owl-tufts" fill="#1059DA"><g class="ai-owl-ear ai-owl-ear-l"><path d="M 193.5,148.4 L 107.7,139.6 C 99.3,114.5 99.3,88.1 106.4,67 C 111.6,51.1 125.7,38.8 137.2,33.5 Q 140.7,32.6 142.4,35.7 L 221.1,96.4 Z"/></g><g class="ai-owl-ear ai-owl-ear-r"><path d="M 538.5,148.4 L 624.3,139.6 C 632.7,114.5 632.7,88.1 625.6,67 C 620.4,51.1 606.3,38.8 594.8,33.5 Q 591.3,32.6 589.6,35.7 L 510.9,96.4 Z"/></g></g>
      <path class="ai-owl-body" fill="#1059DA" d="M 196,94 L 536,94 A 190 168 0 0 1 726,262 L 726,358 A 190 168 0 0 1 536,526 L 345,526 C 300,528 258,562 222,593 C 205,608 193,603 195,584 L 197,527 L 196,526 A 190 168 0 0 1 6,358 L 6,262 A 190 168 0 0 1 196,94 Z"/>
      
      <g class="ai-owl-centerfix" transform="translate(2 0)"><path class="ai-owl-face" fill="#fff" d="M 364,237.5 A 156 148 0 0 0 228,162 A 156 148 0 0 0 72,310 A 156 148 0 0 0 228,458 L 500,458 A 156 148 0 0 0 656,310 A 156 148 0 0 0 500,162 A 156 148 0 0 0 364,237.5 Z"/>
      <path class="ai-owl-beak" fill="#1A1A1A" d="M 332,350 L 396,350 Q 406,350 400,358 L 373,395 Q 364,405 355,395 L 328,358 Q 322,350 332,350 Z"/>
      <g class="ai-owl-eyes"><g class="ai-owl-eye"><circle cx="208" cy="310" r="72" fill="#2C7BEA"/><circle class="ai-owl-pupil" cx="212" cy="314" r="44" fill="#0A2C82"/><circle class="ai-owl-glint" cx="190" cy="292" r="16" fill="#fff"/></g><g class="ai-owl-eye"><circle cx="520" cy="310" r="72" fill="#2C7BEA"/><circle class="ai-owl-pupil" cx="524" cy="314" r="44" fill="#0A2C82"/><circle class="ai-owl-glint" cx="502" cy="292" r="16" fill="#fff"/></g></g>
      <!-- Thinking: three dots rising away from the right tuft. -->
      
      <!-- Puzzled: a question mark above the right tuft. -->
      
      <g class="ai-owl-think" fill="#3B82F6">
        <circle cx="754" cy="46" r="28"/><circle cx="838" cy="46" r="28"/>
        <circle cx="922" cy="46" r="28"/>
      </g>
      <g class="ai-owl-ask" fill="none" stroke="#3B82F6" stroke-width="40"
         stroke-linecap="round" stroke-linejoin="round">
        <path d="M 712,22 q 0,-46 46,-46 q 44,0 44,42 q 0,31 -42,48 q -17,7 -17,27"/>
        <path d="M 743,156 l 0,2"/>
      </g>
      </g>
    </g>
  </svg><span class="ai-dot" role="img" aria-label="Online" title="Online"></span></span>
    <span class="ai-who"><b>Otus<span class="ai-tag">Beta</span></b><i>AI Assistant</i></span>
    <button class="ai-ticket" id="ai-ticket" type="button" title="Raise a ticket" aria-label="Raise a ticket"><svg viewBox="-1.4 0 26.8 24" fill="none" stroke="currentColor" stroke-width="2.25" stroke-linecap="round" stroke-linejoin="round"><path d="M-0.38 5.25a2.25 2.25 0 0 1 2.25-2.25h20.25a2.25 2.25 0 0 1 2.25 2.25v3.38a2.81 2.81 0 0 0 0 5.62v3.38a2.25 2.25 0 0 1-2.25 2.25H1.88 a2.25 2.25 0 0 1-2.25-2.25v-3.38a2.81 2.81 0 0 0 0-5.62Z"/><path d="M15.38 3v2.25"/><path d="M15.38 10.88v2.25"/><path d="M15.38 18.75v2.25"/></svg></button>
    <button class="ai-max" id="ai-max" type="button" title="Dock to right panel" aria-label="Dock to right panel"><svg class="ai-ico-max" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M15 3v18"/></svg><svg class="ai-ico-min" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M15 3v18"/><path d="m10 9-3 3 3 3"/></svg></button>
    <button class="ai-reset" id="ai-reset" type="button" title="New chat" aria-label="New chat"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/></svg></button>
  </div>
  <div class="ai-log" id="ai-log" aria-live="polite"></div>
  <form class="ai-composer" id="ai-composer">
    <textarea id="ai-input" rows="1" placeholder="Ask me anything&hellip;" autocomplete="off"></textarea>
    <button class="ai-send" id="ai-send" type="submit" title="Send" aria-label="Send"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/></svg></button>
  </form>
  <p class="ai-madeby">Powered by <b>TimeTec</b></p>
</div>

<style>
/* The owl itself is royal blue #1059DA; the chrome keeps TimeTec Primary
   Blue #0050B5. */
/* Recoloured to the TimeTec corporate identity: Primary Blue #0050B5
   carries the owl and the chrome, Secondary Blue #4C9FC8 the borders and
   focus rings. --ai-owl-ink tints the owl's own markings to match. */
/* No circle — the owl stands on its own, so it carries the colour itself:
   blue body, white face mask. --ai-owl-ink is that blue. */
.ai-fab{--ai-brand:#0050B5;--ai-owl-ink:#1059DA;
  position:fixed;bottom:64px;right:18px;z-index:72;width:90px;height:90px;border:0;cursor:pointer;
  background:none;padding:0;color:#0050B5;display:flex;align-items:center;justify-content:center;overflow:visible;
  transition:transform .16s ease}
/* The owl casts no shadow of its own — it sits on a soft ellipse instead, so
   it reads as standing on the page rather than floating above it. The ellipse
   is ::before so it stays behind the owl and never tints the mark.
   One flat colour, not a gradient and not a true blur: a solid pale blue
   ellipse with a hair of blur to soften the edge, so it reads as a drawn
   part of the mark rather than a cast shadow: a crisp edge, no blur. It is
   narrower than the owl,
   and the -5px nudge centres it under the owl rather than under the button:
   the icon's viewBox carries spare width on the right for the thinking
   dots and question mark, which puts the owl itself left of the button's
   centre. */
.ai-fab::before{content:'';position:absolute;left:50%;bottom:5px;z-index:-1;
  width:30px;height:7px;transform:translateX(calc(-50% - 10.7px));
  background:#DEE7F3;border-radius:50%;
  transition:width .3s ease,height .3s ease,opacity .3s ease}
.ai-fab .ai-ico-open{width:94px;height:94px;overflow:visible}

/* Greeting — a speech bubble above the owl, shown until it is dismissed or
   the panel is opened. It is anchored to the same corner as the bubble, so
   the two stay together. */
.ai-greet{position:fixed;z-index:69;bottom:162px;right:18px;
  max-width:310px;width:max-content;padding:13px 34px 13px 16px;
  background:#FFFFFF;border:1px solid #E3E8F1;color:#1B2559;border-radius:18px;
  font-family:"IBM Plex Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
  font-size:14.5px;line-height:1.5;
  box-shadow:0 1px 3px rgba(0,48,105,.06),0 6px 16px -10px rgba(0,48,105,.18);
  animation:aiGreetIn .46s cubic-bezier(.16,.72,.28,1) both;
  transform-origin:88% 100%;will-change:transform,opacity}
.ai-greet p{margin:0}
.ai-greet-x{position:absolute;top:6px;right:6px;width:19px;height:19px;padding:0;border:0;
  background:none;color:#1B2559;opacity:.35;cursor:pointer;border-radius:50%;
  display:flex;align-items:center;justify-content:center;transition:opacity .14s ease,background .14s ease}
.ai-greet-x svg{width:11px;height:11px}
.ai-greet-x:hover{opacity:.85;background:rgba(27,37,89,.1)}
@keyframes aiGreetIn{
  0%  {opacity:0;   transform:translateY(9px) scale(.9)}
  32% {opacity:.7;  transform:translateY(4px) scale(.975)}
  58% {opacity:.95; transform:translateY(0)   scale(1.02)}
  80% {opacity:1;   transform:translateY(0)   scale(.998)}
  100%{opacity:1;   transform:none}}
/* Dismissed, panel open or docked — the greeting is out of the way. */
.ai-greet.ai-gone{display:none}
body.ai-open .ai-greet,body.ai-docked .ai-greet{display:none}
@media print{.ai-greet{display:none}}
.ai-fab .ai-ico-close{width:56px;height:56px;
  filter:drop-shadow(0 2px 5px rgba(0,48,105,.18)) drop-shadow(0 8px 18px rgba(0,48,105,.16))}

/* The idle owl is still apart from a blink and an ear twitch. Everything
   larger waits for hover, so motion reads as a response, not noise. */
.ai-fab .ai-ico-open{transform-origin:50% 60%}
/* Idle: the owl is still except for one rare blink. Everything else
   waits for hover, so motion reads as a response rather than noise. */
/* 1. Entrance — a soft pop-in: Otus rises a little as he grows, overshoots
      gently to 103% and eases back. Slower and rounder than a snap, with the
      fade leading the scale, which is what reads as soft rather than sharp. */
.ai-fab.ai-pre{opacity:0}
.ai-fab.ai-enter{animation:aiFabIn .58s cubic-bezier(.16,.72,.28,1) both;
  will-change:transform,opacity}
@keyframes aiFabIn{
  0%  {opacity:0;   transform:translateY(8px) scale(.86)}
  30% {opacity:.72; transform:translateY(3px) scale(.97)}
  55% {opacity:.94; transform:translateY(0)   scale(1.03)}
  78% {opacity:1;   transform:translateY(0)   scale(.998)}
  100%{opacity:1;   transform:translateY(0)   scale(1)}}

/* 2. Greeting: Otus peeks up, and the bubble arrives behind him. */
.ai-fab.ai-peek .ai-ico-open{animation:aiOwlPeek .54s cubic-bezier(.3,1.1,.4,1) both}
@keyframes aiOwlPeek{0%{transform:translateY(0)}38%{transform:translateY(-9px) scale(1.04)}
  70%{transform:translateY(2px) scale(.99)}100%{transform:translateY(0) scale(1)}}

/* 3. Idle: every 5s the left ear twitches twice, then the right ear twice,
      then a double blink. All three start together when the idle class
      lands, so the order holds. The eyes close to a line about the eye row,
      as a real blink does. */
.ai-fab .ai-owl-eyes{transform-origin:366px 310px;transform-box:view-box}
.ai-fab.ai-idle .ai-owl-eyes{animation:aiOwlBlink 5s ease-in-out 1.1s infinite}
/* A double blink: shut, open, shut again, open, each step about 0.13s,
   with no hold while shut. */
@keyframes aiOwlBlink{0%,88%,100%{transform:scaleY(1)}90%{transform:scaleY(.06)}
  92.5%{transform:scaleY(1)}95%{transform:scaleY(.06)}97.5%{transform:scaleY(1)}}
/* Each tuft pivots on the point where its inner edge meets the head top,
   in the head's own units, so that join never lifts off the head however
   far the tip swings; the rest of the base moves inside the head. */
.ai-owl-ear{transform-box:view-box;transform-origin:219px 96px;
  transition:transform .3s cubic-bezier(.3,1.4,.5,1)}
.ai-owl-ear-r{transform-origin:513px 96px}
.ai-fab.ai-idle .ai-owl-ear-r{animation:aiEarTwitchR 5s ease-in-out 1.1s infinite}
.ai-fab.ai-idle .ai-owl-ear-l{animation:aiEarTwitchL 5s ease-in-out 1.1s infinite}
/* Left ear twitches twice, then the right ear twice, then the double blink
   (at 88%, below) - one after another, never together. */
@keyframes aiEarTwitchL{0%,22%{transform:rotate(0)}25%{transform:rotate(-16deg)}
  28%{transform:rotate(-2deg)}31%{transform:rotate(-12deg)}34%,100%{transform:rotate(0)}}
@keyframes aiEarTwitchR{0%,44%{transform:rotate(0)}47%{transform:rotate(16deg)}
  50%{transform:rotate(2deg)}53%{transform:rotate(12deg)}56%,100%{transform:rotate(0)}}
.ai-ico-wrap{display:inline-flex;transform-origin:50% 85%}
/* Hover: Otus grows, cocks his head, perks both ears and blinks at you. The
   eyes stay round - the hover is curiosity, not a smile. */
.ai-fab:hover{transform:translateY(-3px)}
.ai-fab:hover::before{width:22px;height:5px;opacity:.6}
/* Two more states for the bubble. Each shows its own accent beside the owl:
   thinking while an answer is being composed, asking when none was found.
   Both are hidden until the matching class is set on the button. */
.ai-fab .ai-owl-think,.ai-fab .ai-owl-ask,
.ai-avatar .ai-owl-ask,.ai-avatar .ai-owl-think{opacity:0}
/* The header owl waits with a question mark, and drops it the moment an
   answer is being composed. */
.ai-avatar .ai-owl-ask{transform-origin:758px 70px;transform-box:view-box}
body.ai-open:not(.ai-thinking) .ai-avatar .ai-owl-ask,
.ai-demo-open:not(.ai-demo-think) .ai-avatar .ai-owl-ask{opacity:1;
  animation:aiAskPop .4s cubic-bezier(.3,1.5,.5,1) both,
            aiAskBob 2.6s ease-in-out .4s infinite}
@keyframes aiAskBob{0%,100%{transform:translateY(0) rotate(0)}
  30%{transform:translateY(-9px) rotate(-5deg)}
  60%{transform:translateY(0) rotate(3deg)}}
/* No tilt here - the avatar animates instead. A slow breath while Otus
   waits, and a livelier bob while he is composing a reply. */
.ai-avatar svg{transform-origin:50% 70%}
body.ai-open:not(.ai-thinking) .ai-avatar svg,
.ai-demo-open:not(.ai-demo-think) .ai-avatar svg{
  animation:aiAvatarBreathe 3.6s ease-in-out infinite}
@keyframes aiAvatarBreathe{0%,100%{transform:translate(5px,-1.3px) scale(1)}
  50%{transform:translate(5px,-2.6px) scale(1.035)}}
body.ai-thinking .ai-avatar svg,
.ai-demo-think .ai-avatar svg{animation:aiAvatarNod 1.1s ease-in-out infinite}
@keyframes aiAvatarNod{0%,100%{transform:translate(5px,-1.3px) scale(1)}
  45%{transform:translate(5px,-3.4px) scale(1.05)}}

/* The thinking dots, same size as the bubble's, pulsing in turn. */
body.ai-thinking .ai-avatar .ai-owl-think,
.ai-demo-think .ai-avatar .ai-owl-think{opacity:1}
body.ai-thinking .ai-avatar .ai-owl-think circle,
.ai-demo-think .ai-avatar .ai-owl-think circle{animation:aiThinkDot 1.25s ease-in-out infinite}
body.ai-thinking .ai-avatar .ai-owl-think circle:nth-child(2),
.ai-demo-think .ai-avatar .ai-owl-think circle:nth-child(2){animation-delay:.16s}
body.ai-thinking .ai-avatar .ai-owl-think circle:nth-child(3),
.ai-demo-think .ai-avatar .ai-owl-think circle:nth-child(3){animation-delay:.32s}
/* The head leans toward the accent while a state is active. */
.ai-ico-open .ai-owl-head{transform-origin:366px 500px;transform-box:view-box;
  transition:transform .34s cubic-bezier(.3,.9,.3,1)}
.ai-fab.ai-thinking .ai-owl-head,.ai-fab.ai-asking .ai-owl-head{
  transform:translate(29.32px,0) scale(.92,1) rotate(-7deg)}
.ai-fab.ai-thinking .ai-owl-think{opacity:1}
.ai-fab.ai-asking .ai-owl-ask{opacity:1;animation:aiAskPop .4s cubic-bezier(.3,1.5,.5,1) both}
/* The dots rise in turn, so the group reads as a thought forming. */
.ai-fab.ai-thinking .ai-owl-think circle{animation:aiThinkDot 1.25s ease-in-out infinite}
.ai-fab.ai-thinking .ai-owl-think circle:nth-child(2){animation-delay:.16s}
.ai-fab.ai-thinking .ai-owl-think circle:nth-child(3){animation-delay:.32s}
@keyframes aiThinkDot{0%,70%,100%{opacity:.35}35%{opacity:1}}
@keyframes aiAskPop{0%{opacity:0;transform:scale(.4)}60%{opacity:1;transform:scale(1.1)}100%{opacity:1;transform:scale(1)}}
.ai-owl-ask{transform-origin:758px 70px;transform-box:view-box}
/* Hover replaces any state accent: it is the more direct response. */
.ai-fab:hover .ai-owl-think,.ai-fab:hover .ai-owl-ask,
.ai-fab.ai-demo-hover .ai-owl-think,.ai-fab.ai-demo-hover .ai-owl-ask{opacity:0;animation:none}
.ai-fab:hover .ai-ico-open,
.ai-fab.ai-demo-hover .ai-ico-open{animation:aiOwlLift .42s cubic-bezier(.3,.9,.3,1) forwards}
@keyframes aiOwlLift{0%{transform:scale(1)}60%{transform:scale(1.13)}100%{transform:scale(1.1)}}
/* The head cocks, then sways a little while the pointer stays. The base
   transform repeats the group's own translate and scale, since a CSS
   transform replaces the attribute rather than adding to it. */
.ai-fab:hover .ai-ico-open .ai-owl-head,
.ai-fab.ai-demo-hover .ai-ico-open .ai-owl-head{
  animation:aiHeadSway 3.6s cubic-bezier(.37,0,.63,1) infinite}
@keyframes aiHeadSway{
  0%,100%{transform:translate(29.32px,0) scale(.92,1) rotate(-6deg)}
  50%    {transform:translate(29.32px,0) scale(.92,1) rotate(-3deg)}}
/* Both tufts swing out and back together without stopping, as mirror
   images: one even swing every 1.2s on a sine-shaped ease, so the motion
   slows into each end but never pauses or flicks twice. */
.ai-fab:hover .ai-owl-ear-l,.ai-fab.ai-demo-hover .ai-owl-ear-l{
  animation:aiEarPerkL 1.2s cubic-bezier(.37,0,.63,1) infinite}
.ai-fab:hover .ai-owl-ear-r,.ai-fab.ai-demo-hover .ai-owl-ear-r{
  animation:aiEarPerkR 1.2s cubic-bezier(.37,0,.63,1) infinite}
@keyframes aiEarPerkL{0%,100%{transform:translateY(-2px) rotate(4deg)}
  50%{transform:translateY(-2px) rotate(-14deg)}}
@keyframes aiEarPerkR{0%,100%{transform:translateY(-2px) rotate(-4deg)}
  50%{transform:translateY(-2px) rotate(14deg)}}
/* Blinks come more often, so he looks at you rather than past you. Each
   close and open takes the same time as the idle blink (about 0.1-0.13s);
   only the gap between blinks is shorter. */
.ai-fab:hover .ai-owl-eyes,.ai-fab.ai-demo-hover .ai-owl-eyes{
  animation:aiOwlBlinkHover 2.4s ease-in-out .5s infinite}
@keyframes aiOwlBlinkHover{0%,77.6%,100%{transform:scaleY(1)}81.8%{transform:scaleY(.06)}
  87%{transform:scaleY(1)}92.2%{transform:scaleY(.06)}97.4%{transform:scaleY(1)}}
/* The pupils grow a little and glance left, then right, then back. The
   glints take the same path so they stay on the pupils. */
.ai-owl-pupil{transform-box:fill-box;transform-origin:50% 50%}
.ai-fab:hover .ai-owl-pupil,.ai-fab.ai-demo-hover .ai-owl-pupil{
  animation:aiPupilGlance 2.4s ease-in-out infinite}
.ai-fab:hover .ai-owl-glint,.ai-fab.ai-demo-hover .ai-owl-glint{
  animation:aiGlintGlance 2.4s ease-in-out infinite}
@keyframes aiPupilGlance{0%,100%{transform:translate(0,0) scale(1.08)}
  18%{transform:translate(-12px,2px) scale(1.08)}44%{transform:translate(12px,-4px) scale(1.08)}
  68%{transform:translate(0,0) scale(1.08)}}
@keyframes aiGlintGlance{0%,100%{transform:translate(0,0)}
  18%{transform:translate(-12px,2px)}44%{transform:translate(12px,-4px)}
  68%{transform:translate(0,0)}}

/* Respect a reduced-motion preference — keep the icon, drop the movement. */
@media (prefers-reduced-motion:reduce){
  .ai-fab.ai-enter,.ai-fab.ai-peek .ai-ico-open,
  .ai-fab .ai-owl-eyes,.ai-fab .ai-owl-ear,
  .ai-fab:hover .ai-ico-open,.ai-fab:hover .ai-owl-eyes,
  .ai-fab:hover .ai-owl-ear,.ai-fab:hover .ai-ico-open .ai-owl-head,
  .ai-fab:hover .ai-owl-pupil,.ai-fab:hover .ai-owl-glint{animation:none}
  .ai-fab.ai-thinking .ai-owl-think circle,
  .ai-fab.ai-asking .ai-owl-ask{animation:none}
  .ai-greet{animation:none}
}
.ai-fab .ai-ico-close{display:none}
body.ai-open .ai-fab .ai-ico-open,
.ai-demo-open .ai-fab .ai-ico-open{display:none}
body.ai-open .ai-fab .ai-ico-close,
.ai-demo-open .ai-fab .ai-ico-close{display:block}
body.ai-open .ai-fab::before,
.ai-demo-open .ai-fab::before{display:none}
/* Cool-tone palette, scoped to the assistant. The host page keeps its
   warm beige; only this panel and its header are re-tinted. */
.ai-panel,.ai-head{
  --surface-sunk:#F2F6FB; --rule:#DEE8F2; --rule-strong:#C8D7E6;
  --muted:#5F6B7A; --ink-soft:#334150;
}
.ai-panel{font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;position:fixed;bottom:160px;right:18px;z-index:70;width:min(440px,calc(100vw - 36px));height:min(820px,calc(100vh - 170px));display:flex;flex-direction:column;overflow:hidden;background:var(--surface);border:1px solid var(--rule-strong);border-radius:14px;box-shadow:0 2px 6px rgba(25,25,25,.06),0 20px 50px -16px rgba(25,25,25,.45);animation:aiIn .18s cubic-bezier(.2,.7,.3,1) both}
.ai-panel[hidden]{display:none}
@keyframes aiIn{from{opacity:0;transform:translateY(8px) scale(.985)}to{opacity:1;transform:none}}

.ai-head{display:flex;align-items:center;gap:11px;padding:16px 15px;border-bottom:1px solid #DEE8F2;background:#F2F6FB;flex:none}
.ai-avatar{position:relative;flex:none;width:44px;height:44px;color:#fff;background:#DDE8F5;border-radius:50%;display:flex;align-items:center;justify-content:center}
.ai-avatar svg{width:47px;height:47px;transform:translate(5px,-1.3px)}
/* Online indicator — 7px is 17.5% of the 40px icon, with a 2px white
   border, sat bottom-right so it overlaps the mark slightly. */
.ai-dot{position:absolute;right:2px;bottom:2px;flex:none;width:9px;height:9px;
  min-width:9px;min-height:9px;box-sizing:border-box;border-radius:50%;
  background:#22C55E;box-shadow:0 0 0 2px #fff}
.ai-who{flex:1;min-width:0;display:flex;flex-direction:column}
.ai-who b{font-size:15.5px;font-weight:600;color:#10243D;line-height:1.35;display:flex;align-items:center;gap:7px;margin-bottom:3px}
.ai-tag{font-size:10px;font-weight:600;letter-spacing:.07em;text-transform:uppercase;
  color:rgba(16,36,61,.9);background:rgba(255,255,255,.3);
  border:1px solid rgba(16,36,61,.22);
  border-radius:4px;padding:1px 5px;line-height:1.5}
.ai-who i{font-style:normal;font-weight:400;font-size:12.5px;color:rgba(16,36,61,.78);display:flex;align-items:center;gap:5px;line-height:1.3}

.ai-max{flex:none;border:0;background:none;color:rgba(16,36,61,.72);width:31px;height:31px;border-radius:50%;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0;transition:color .14s ease,background .14s ease,transform .18s ease}
.ai-max:hover{color:#10243D;background:rgba(255,255,255,.34)}
.ai-max svg{width:16px;height:16px}
.ai-max .ai-ico-min{display:none}
body.ai-docked .ai-max .ai-ico-max{display:none}
body.ai-docked .ai-max .ai-ico-min{display:block}

/* Docked: a full-height rail on the right. The document is pushed left by the
   same width so the two never overlap, and the FAB hides — the rail is already
   open, so a floating button over it would have nothing to toggle back to. */
body.ai-docked .ai-panel{top:0;bottom:0;right:0;left:auto;width:var(--ai-rail,440px);max-width:100vw;height:auto;border-radius:0;border-top:0;border-right:0;border-bottom:0;animation:aiDockIn .2s cubic-bezier(.2,.7,.3,1) both}
@keyframes aiDockIn{from{opacity:0;transform:translateX(16px)}to{opacity:1;transform:none}}
body.ai-docked .ai-fab{display:none}
/* Shift the page, the sticky contents bar and the glossary/zoom controls clear
   of the rail. Everything fixed-position needs the same nudge. */
body.ai-docked{margin-right:var(--ai-rail,440px)}
body.ai-docked .toc-bar{right:var(--ai-rail,440px)}
body.ai-docked .gloss-fab{right:calc(var(--ai-rail,440px) + 18px)}
body.ai-docked .zoom-ctl{right:calc(var(--ai-rail,440px) + 18px)}
body.ai-docked .lightbox{right:var(--ai-rail,440px)}
@media (max-width:900px){
  /* Too narrow to show document and rail side by side — the rail covers. */
  body.ai-docked{margin-right:0}
  body.ai-docked .ai-panel{width:min(440px,100vw)}
  body.ai-docked .toc-bar,body.ai-docked .lightbox{right:0}
}
.ai-ticket+.ai-max,.ai-max+.ai-reset{margin-left:-5px}
/* The last control's icon sits inside a larger hit area, so without this
   its ink would read further from the edge than the avatar does. */
.ai-reset{margin-right:-7px}
.ai-ticket{flex:none;border:0;background:none;color:rgba(16,36,61,.72);width:31px;height:31px;border-radius:50%;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0;transition:color .14s ease,background .14s ease,transform .18s ease}
.ai-ticket:hover{color:#10243D;background:rgba(255,255,255,.34)}
.ai-ticket svg{width:16px;height:16px}
.ai-reset{flex:none;border:0;background:none;color:rgba(16,36,61,.72);width:31px;height:31px;border-radius:50%;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0;transition:color .14s ease,background .14s ease,transform .18s ease}
.ai-reset:hover{color:#10243D;background:rgba(255,255,255,.34)}
.ai-reset svg{width:16px;height:16px}

/* Header controls animate on hover so the bare icons still feel live. */
.ai-max svg,.ai-reset svg,.ai-ticket svg{transition:transform .22s cubic-bezier(.3,.8,.3,1)}
.ai-max:hover{transform:translateY(-1px)}
.ai-max:hover svg{transform:scale(1.1)}
.ai-max:active svg{transform:scale(.94)}
.ai-reset:hover{transform:translateY(-1px)}
.ai-reset:hover svg{transform:rotate(-90deg)}
.ai-reset:active svg{transform:rotate(-90deg) scale(.94)}
.ai-ticket:hover{transform:translateY(-1px)}
.ai-ticket:hover svg{transform:scale(1.1)}
.ai-ticket:active svg{transform:scale(.94)}
@media (prefers-reduced-motion:reduce){
  .ai-max svg,.ai-reset svg,.ai-ticket svg,
  .ai-max:hover,.ai-reset:hover,.ai-ticket:hover{transition:none;transform:none}
}
.ai-log{flex:1;min-height:0;overflow-y:auto;padding:15px 13px 8px;display:flex;flex-direction:column;gap:16px;scrollbar-width:thin}
.ai-log::-webkit-scrollbar{width:6px}
.ai-log::-webkit-scrollbar-thumb{background:rgba(0,0,0,.17);border-radius:3px}
.ai-turn{display:flex;flex-direction:column;max-width:88%;align-self:flex-start}
.ai-turn.me{align-self:flex-end;align-items:flex-end}
/* Sent time, under each bubble and aligned to its side. */
.ai-time{margin:7px 3px 0;display:flex;align-items:center;gap:7px;
  font-size:11.5px;line-height:1.25;color:var(--muted);font-variant-numeric:tabular-nums}
.ai-copy,.ai-rate{flex:none;width:21px;height:21px;padding:0;border:0;background:none;
  color:var(--muted);border-radius:50%;cursor:pointer;opacity:0;
  display:flex;align-items:center;justify-content:center;
  transition:opacity .14s ease,color .14s ease,background .14s ease}
.ai-copy svg,.ai-rate svg{width:12.5px;height:12.5px}
/* The button only appears on the turn being pointed at, so a long
   transcript is not a column of icons. */
.ai-turn:hover .ai-copy,.ai-turn:hover .ai-rate,
.ai-copy:focus-visible,.ai-rate:focus-visible{opacity:1}
.ai-copy:hover,.ai-rate:hover{color:var(--ink-soft);background:rgba(16,36,61,.07)}
/* A chosen rating stays lit, and the other fades back so the answer
   carries one clear verdict. */
.ai-rate[data-rate="up"].ai-rated{opacity:1;color:#15803D;background:rgba(21,128,61,.12)}
.ai-rate[data-rate="down"].ai-rated{opacity:1;color:#C2383E;background:rgba(194,56,62,.12)}
.ai-rate[data-rate="up"].ai-rated:hover{background:rgba(21,128,61,.2);color:#15803D}
.ai-rate[data-rate="down"].ai-rated:hover{background:rgba(194,56,62,.2);color:#C2383E}
.ai-time.ai-has-rating .ai-rate:not(.ai-rated){opacity:.3}
/* Follow-up after a rating: a prompt, a box and the choice to skip. */
.ai-fb{margin-top:20px;align-self:stretch;padding:14px 14px 13px;
  background:var(--surface-sunk,#F2F6FB);border:1px solid var(--rule);border-radius:12px}
.ai-fb-ask{margin:0 0 13px;text-align:center;font-size:12.5px;font-weight:600;
  line-height:1.45;color:var(--ink)}
.ai-fb textarea{width:100%;box-sizing:border-box;font:inherit;font-size:12.5px;color:var(--ink);
  background:#fff;border:1px solid var(--rule-strong);border-radius:9px;padding:8px 10px;
  outline:none;resize:vertical;min-height:58px;line-height:1.5;
  transition:border-color .14s ease,box-shadow .14s ease}
.ai-fb textarea::placeholder{color:var(--muted)}
.ai-fb textarea:focus{border-color:var(--chrome);box-shadow:0 0 0 3px rgba(1,114,205,.14)}
.ai-fb-foot{margin-top:9px;display:flex;align-items:center;gap:10px}
.ai-fb-count{flex:1;font-size:11px;color:var(--muted);font-variant-numeric:tabular-nums}
.ai-fb-skip{font:inherit;font-size:13px;font-weight:600;color:var(--ink-soft);
  background:none;border:0;padding:8px 10px;cursor:pointer;border-radius:999px}
.ai-fb-skip:hover{color:var(--ink);background:rgba(16,36,61,.06)}
.ai-fb-add{font:inherit;font-size:13px;font-weight:600;color:#fff;background:var(--chrome);
  border:0;border-radius:999px;padding:8px 16px;cursor:pointer;
  transition:filter .14s ease,transform .14s ease}
.ai-fb-add:hover{filter:brightness(1.08)}
.ai-fb-add:active{transform:scale(.97)}
.ai-fb-done{margin:0;text-align:center;font-size:12.5px;color:var(--ink-soft)}
.ai-copy.ai-copied{opacity:1;color:#0050B5}
.ai-bubble{border-radius:14px;padding:9px 13px;font-size:13px;font-weight:400;line-height:1.58;color:var(--ink-soft)}
.ai-turn.bot .ai-bubble{background:var(--surface-sunk,#F2F6FB);border:1px solid var(--rule);border-top-left-radius:4px}
.ai-turn.me .ai-bubble{background:var(--chrome);color:#fff;border-top-right-radius:4px}
.ai-bubble p{margin:0 0 7px}
.ai-bubble p:last-child{margin-bottom:0}
.ai-bubble ul{margin:0 0 7px;padding-left:17px}
.ai-bubble li{margin:2px 0}
.ai-bubble strong{font-weight:600;color:var(--ink)}
.ai-turn.me .ai-bubble strong{color:#fff}

/* The ticket form: all three fields in one bubble, each with its own label
   and validation message, and a single submit. */
/* The form's bubble is the positioning context for its close button. */
.ai-turn.ai-turn-form{position:relative;overflow:visible}
.ai-form-x{position:absolute;top:-9px;right:-9px;z-index:2;
  width:22px;height:22px;padding:0;border:1px solid #CBD3DC;
  background:#E3E7EC;color:#5F6B7A;cursor:pointer;border-radius:50%;
  display:flex;align-items:center;justify-content:center;
  transition:color .14s ease,background .14s ease,transform .14s ease}
.ai-form-x svg{width:11px;height:11px}
.ai-form-x:hover{color:var(--ink);background:#D5DBE3;transform:scale(1.06)}
.ai-turn-form .ai-bubble{padding:14px 14px 0;overflow:hidden}
.ai-ask{margin:0;display:flex;align-items:center;gap:7px;
  font-weight:600;font-size:14px;color:var(--ink)}
.ai-ask svg{flex:none;width:22px;height:16px;color:var(--chrome)}
/* The form bubble runs full width: a chat reply reads better narrow, a
   form does not. */
.ai-turn.ai-turn-form{max-width:94%;width:94%}
.ai-turn.ai-turn-form .ai-bubble{flex:1;min-width:0}
.ai-form{margin:0;padding:12px 0 14px;display:flex;flex-direction:column;gap:9px}
.ai-row{display:flex;flex-direction:column;gap:4px}
.ai-row-label{font-size:11.5px;font-weight:600;letter-spacing:.02em;color:var(--ink-soft)}
.ai-form input,.ai-form textarea{font:inherit;font-size:13.5px;color:var(--ink);
  background:#fff;border:1px solid var(--rule-strong);border-radius:9px;
  padding:8px 11px;outline:none;width:100%;box-sizing:border-box;
  transition:border-color .14s ease,box-shadow .14s ease}
.ai-form textarea{resize:vertical;min-height:62px;line-height:1.5}
.ai-form input::placeholder,.ai-form textarea::placeholder{color:var(--muted)}
.ai-form input:focus,.ai-form textarea:focus{border-color:var(--chrome);
  box-shadow:0 0 0 3px rgba(1,114,205,.14)}
.ai-row-bad input,.ai-row-bad textarea{border-color:#C2383E}
.ai-row-err{font-size:11.5px;color:#B4232A}
.ai-form-go{margin-top:2px;align-self:flex-end;font:inherit;font-size:13px;font-weight:600;
  color:#fff;background:var(--chrome);border:0;border-radius:999px;padding:8px 16px;
  cursor:pointer;transition:filter .14s ease,transform .14s ease}
.ai-form-go:hover{filter:brightness(1.08)}
.ai-form-go:active{transform:scale(.97)}
/* Quick replies — the two buttons under the welcome-back prompt. Pill shaped
   like the form's Submit, but outlined rather than filled: they offer a
   choice, where Submit commits one. */
.ai-chips{margin:9px 0 0;display:flex;flex-wrap:wrap;gap:7px}
.ai-chip{font:inherit;font-size:12.5px;font-weight:600;color:var(--chrome);
  background:#fff;border:1px solid var(--chrome);border-radius:999px;
  padding:7px 14px;cursor:pointer;
  transition:color .14s ease,background .14s ease,transform .14s ease}
.ai-chip:hover{color:#fff;background:var(--chrome)}
.ai-chip:active{transform:scale(.97)}
/* The restored transcript sits dimmed behind the prompt, so what is old is
   legible but plainly not the live turn. Continuing clears the dimming. */
.ai-stale{opacity:.52}
@media (prefers-reduced-motion:reduce){
  .ai-chip{transition:none}
  .ai-chip:active{transform:none}
}
/* The receipt: what happened, then the ID to quote. */
/* A submitted ticket is an ordinary message: same width and padding as
   any other bubble, with the receipt supplying no inset of its own. */
.ai-turn-receipt .ai-bubble{padding:9px 13px}
.ai-ticket-made{margin:0;font-size:13px;line-height:1.58;color:var(--ink-soft)}
.ai-ticket-made strong{font-weight:600;color:var(--ink)}
.ai-ticket-ref{margin:7.5px 0 0;padding:0;display:flex;align-items:center;gap:8px;
  font-size:13px}
.ai-ref-copy{flex:none;width:21px;height:21px;padding:0;border:0;background:none;
  color:var(--muted);border-radius:50%;cursor:pointer;
  display:flex;align-items:center;justify-content:center;
  transition:color .14s ease,background .14s ease}
.ai-ref-copy svg{width:12.5px;height:12.5px}
.ai-ref-copy:hover{color:var(--ink-soft);background:rgba(16,36,61,.07)}
.ai-ref-copy.ai-copied{color:#0050B5}
.ai-ticket-ref span{color:var(--muted)}
.ai-ticket-ref strong{font-weight:600;color:var(--ink);letter-spacing:.02em;
  font-variant-numeric:tabular-nums}
.ai-cites{display:flex;flex-wrap:wrap;gap:5px;margin-top:9px}
.ai-cite{display:inline-flex;align-items:center;gap:4px;font-size:10.5px;font-weight:500;font-family:"IBM Plex Mono",monospace;color:var(--chrome);background:#fff;border:1px solid var(--rule-strong);border-radius:999px;padding:2px 8px;cursor:pointer;text-decoration:none}
.ai-cite:hover{background:#E8F1FA;border-color:var(--chrome-soft,#4C9FC8)}
.ai-cite svg{width:10px;height:10px;flex:none}

.ai-typing{display:flex;gap:4px;padding:4px 1px}
.ai-typing i{width:5px;height:5px;border-radius:50%;background:#9FB0C2;animation:aiBlink 1.25s infinite ease-in-out}
.ai-typing i:nth-child(2){animation-delay:.18s}
.ai-typing i:nth-child(3){animation-delay:.36s}
@keyframes aiBlink{0%,70%,100%{opacity:.28;transform:translateY(0)}35%{opacity:1;transform:translateY(-2px)}}


.ai-composer{display:flex;align-items:flex-end;gap:8px;padding:12px 13px 6px;flex:none}
/* A quiet attribution line closing the panel. */
.ai-madeby{margin:0;padding:0 13px 11px;flex:none;text-align:center;
  font-size:11.5px;letter-spacing:.02em;color:var(--muted)}
.ai-madeby b{font-weight:600;color:var(--ink-soft)}
.ai-composer textarea{flex:1;resize:none;font:inherit;font-size:13px;color:var(--ink);background:#fff;border:1px solid var(--rule-strong);border-radius:18px;padding:9px 15px;line-height:1.5;max-height:92px;font-family:inherit;overflow-y:hidden;scrollbar-width:thin}
.ai-composer textarea.is-full{overflow-y:auto}
.ai-composer textarea:focus{outline:none;border-color:var(--chrome-soft,#4C9FC8);box-shadow:0 0 0 3px rgba(0,80,181,.14)}
.ai-send{flex:none;width:34px;height:34px;border-radius:50%;border:0;background:#0050B5;color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer}
.ai-send:hover{background:#003F91}
.ai-send:disabled{background:#C9D6E2;cursor:default}
.ai-send svg{width:16px;height:16px;position:relative;left:-1.2px;top:1.2px}

@media (max-width:620px){
  .ai-fab{bottom:58px;right:14px;width:80px;height:80px}
  .ai-greet{bottom:148px;right:14px;width:auto;max-width:calc(100vw - 28px);font-size:13.5px}
  .ai-fab .ai-ico-open{width:82px;height:82px}
  .ai-panel{bottom:144px;right:14px;height:min(720px,calc(100vh - 166px))}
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
    var r = best || missReply();
    if (!best) r.miss = true;
    return r;
  }

  // ---------------- render ----------------
  var fab = document.getElementById('ai-fab'), panel = document.getElementById('ai-panel');
  var greet = document.getElementById('ai-greet');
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
      greet && greet.parentNode && greet.parentNode.removeChild(greet);
      return;
    }
  } catch (e) { /* cross-origin frame — leave the widget as-is */ }

  var CITE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a2.5 2.5 0 0 1 0-5H20"/></svg>';

  function down(){ log.scrollTop = log.scrollHeight; }

  // Otus's opening line, the same wording as the bubble outside the panel.
  // It is placed directly rather than typed, so the panel has content the
  // moment it opens.
  function greetBubble(){
    var t = document.createElement('div');
    t.className = 'ai-turn bot';
    t.innerHTML = '<div class="ai-bubble">'
      + '<p>Hi there! I&rsquo;m Otus, your TimeTec AI assistant. Tell me what you&rsquo;d like to know, and I&rsquo;ll do my best to guide you.</p>'
      + '</div>' + stamp(true);
    log.appendChild(t); down();
  }

  var UP_ICO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"'
             + ' stroke-linecap="round" stroke-linejoin="round">'
             + '<path d="M7 10v12"/>'
             + '<path d="M15 5.88 14 10h5.83a2 2 0 0 1 1.92 2.56l-2.33 8A2 2 0 0 1 17.5 22H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2.76a2 2 0 0 0 1.79-1.11L12 2a3.13 3.13 0 0 1 3 3.88Z"/></svg>';
  var DOWN_ICO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"'
               + ' stroke-linecap="round" stroke-linejoin="round" style="transform:rotate(180deg)">'
               + '<path d="M7 10v12"/>'
               + '<path d="M15 5.88 14 10h5.83a2 2 0 0 1 1.92 2.56l-2.33 8A2 2 0 0 1 17.5 22H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2.76a2 2 0 0 0 1.79-1.11L12 2a3.13 3.13 0 0 1 3 3.88Z"/></svg>';

  var COPY_ICO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"'
               + ' stroke-linecap="round" stroke-linejoin="round">'
               + '<rect width="14" height="14" x="8" y="8" rx="2"/>'
               + '<path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/></svg>';

  // The meta row under a bubble: when the message landed, and a button to copy
  // its text. Formatted per turn, so a long conversation shows real times.
  var MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  function stamp(rate){ return stampAt(Date.now(), rate); }

  // The same row for a turn replayed from a saved session, which must show
  // the time it originally landed rather than the time it was redrawn. A turn
  // kept from yesterday reads "Oct 6" instead of "Today".
  function stampAt(ts, rate){
    var d = new Date(ts), h = d.getHours(), m = d.getMinutes();
    var ampm = h < 12 ? 'AM' : 'PM';
    h = h % 12; if (h === 0) h = 12;
    var n = new Date(), day;
    if (d.getFullYear() === n.getFullYear() && d.getMonth() === n.getMonth()
        && d.getDate() === n.getDate()){
      day = 'Today';
    } else {
      day = MON[d.getMonth()] + ' ' + d.getDate();
    }
    return '<p class="ai-time">'
         + day + ', ' + h + ':'
         + String(m).padStart(2, '0') + ' ' + ampm
         + (rate
            ? '<button type="button" class="ai-copy" title="Copy" aria-label="Copy message">'
              + COPY_ICO + '</button>'
              + '<button type="button" class="ai-rate" data-rate="up" title="Good answer"'
              + ' aria-label="Good answer">' + UP_ICO + '</button>'
              + '<button type="button" class="ai-rate" data-rate="down" title="Not helpful"'
              + ' aria-label="Not helpful">' + DOWN_ICO + '</button>'
            : '')
         + '</p>';
  }

  function me(text){
    var t = document.createElement('div');
    t.className = 'ai-turn me';
    var safe = text.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
    t.innerHTML = '<div class="ai-bubble">' + safe + '</div>' + stamp();
    log.appendChild(t); down();
    record('me', safe);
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
    t.innerHTML = '<div class="ai-bubble">' + body + '</div>' + stamp(true);
    log.appendChild(t); down();
    record('bot', body);
  }

  function typing(){
    var t = document.createElement('div');
    t.className = 'ai-turn bot';
    t.innerHTML = ''
      + '<div class="ai-bubble"><div class="ai-typing"><i></i><i></i><i></i></div></div>';
    log.appendChild(t); down();
    return t;
  }



  // ---------------- the session ----------------
  // Closing the panel or leaving the page does not throw the conversation
  // away. Every turn is written to localStorage with the time it landed, so
  // returning to the page can offer to carry on rather than starting over.
  //
  // Two thresholds, read on open:
  //   under SOFT_MS   - restore and carry on, no prompt
  //   SOFT_MS..STALE  - restore dimmed, then ask continue or start new
  //   over STALE_MS   - clear it and greet as a first visit
  // The soft timeout pauses the conversation; it deletes nothing. Only the
  // stale threshold clears, and only because a day-old transcript is more
  // likely to confuse the next question than to help it.
  var SOFT_MS  = 10 * 60 * 1000;             // 10 minutes
  var STALE_MS = 12 * 60 * 60 * 1000;        // 12 hours
  var TURN_CAP = 40;                         // keep the newest N turns only

  // One key per document, so the SRS the user is reading and the hub do not
  // show each other's history.
  var SKEY = 'srs.ai.session:' + (location.pathname || '/');

  var paused = false;                        // past the soft timeout
  var softTimer = null;

  // {turns:[{role,html,ts}], ticket:{name,email,detail}|null, last:ms}
  var session = {turns: [], ticket: null, last: 0};

  function loadSession(){
    try {
      var raw = localStorage.getItem(SKEY);
      if (!raw) return;
      var v = JSON.parse(raw);
      if (v && v.turns instanceof Array){
        session = {turns: v.turns, ticket: v.ticket || null, last: v.last || 0};
      }
    } catch (e) { /* unreadable or blocked - carry on with an empty session */ }
  }

  function saveSession(){
    if (session.turns.length > TURN_CAP)
      session.turns = session.turns.slice(-TURN_CAP);
    try { localStorage.setItem(SKEY, JSON.stringify(session)); } catch (e) {}
  }

  function clearSession(){
    session = {turns: [], ticket: null, last: 0};
    paused = false;
    if (softTimer){ clearTimeout(softTimer); softTimer = null; }
    try { localStorage.removeItem(SKEY); } catch (e) {}
  }

  // Called by me() and bot() so no turn can be rendered without being kept.
  function record(role, html){
    session.turns.push({role: role, html: html, ts: Date.now()});
    touch();
  }

  // Mark the conversation live again and restart the countdown to paused.
  function touch(){
    session.last = Date.now();
    paused = false;
    saveSession();
    if (softTimer) clearTimeout(softTimer);
    softTimer = setTimeout(function(){
      softTimer = null;
      paused = true;                 // idle, not ended - nothing is cleared
    }, SOFT_MS);
  }

  loadSession();

  // Replay the kept turns into an empty log. Rendered without re-recording,
  // since these turns are already in the session.
  function restoreTurns(dim){
    for (var i = 0; i < session.turns.length; i++){
      var k = session.turns[i];
      var t = document.createElement('div');
      t.className = 'ai-turn ' + (k.role === 'me' ? 'me' : 'bot');
      if (dim) t.classList.add('ai-stale');
      t.innerHTML = '<div class="ai-bubble">' + k.html + '</div>'
                  + stampAt(k.ts, k.role === 'bot');
      log.appendChild(t);
    }
    down();
  }

  // Lift the dimming off a restored transcript once the user carries on.
  function unStale(){
    var old = log.querySelectorAll('.ai-stale');
    for (var i = 0; i < old.length; i++) old[i].classList.remove('ai-stale');
  }

  // A bot turn carrying a question and a row of buttons. The turn removes
  // itself once one is clicked, so a spent choice does not sit in scrollback
  // inviting a second press. Not recorded - the prompt belongs to this
  // return, not to the conversation.
  function chipTurn(html, choices){
    var t = document.createElement('div');
    t.className = 'ai-turn bot';
    var btns = '';
    for (var i = 0; i < choices.length; i++)
      btns += '<button type="button" class="ai-chip" data-i="' + i + '">'
            + choices[i].label + '</button>';
    t.innerHTML = '<div class="ai-bubble">' + html
                + '<div class="ai-chips">' + btns + '</div></div>';
    log.appendChild(t); down();
    t.addEventListener('click', function(e){
      var b = e.target.closest && e.target.closest('.ai-chip');
      if (!b) return;
      var pick = choices[+b.getAttribute('data-i')];
      t.parentNode && t.parentNode.removeChild(t);
      pick.go();
    });
    return t;
  }

  // The kept form, but only if something was actually typed into it. A form
  // the user filled and then emptied holds nothing to put back.
  function filledTicket(){
    var d = session.ticket;
    if (!d) return null;
    for (var k in d) if (d[k] && String(d[k]).trim()) return d;
    return null;
  }

  // The welcome back. What it offers depends on what was left unfinished: a
  // part-filled ticket is real context to resume, where a run of questions
  // is only scrollback.
  function askResume(){
    var pending = filledTicket();
    var html = pending
      ? '<p>Welcome back! We were partway through raising a ticket. '
        + 'Would you like to pick up where you left off, or start something new?</p>'
      : '<p>Welcome back! Your earlier questions are still here. '
        + 'Would you like to carry on, or start something new?</p>';
    chipTurn(html, [
      {label: pending ? 'Continue the ticket' : 'Continue',
       go: function(){
         unStale();
         touch();
         if (pending) startTicket(pending);
         input.focus();
       }},
      {label: 'Start something new',
       go: function(){
         log.innerHTML = '';      // drop the restored turns with the old data
         reset();
         input.focus();
       }}
    ]);
  }

  // Decide what the panel opens onto. Called every time the panel is opened,
  // including the first time after a page load.
  function openLog(){
    if (log.children.length) return;        // already on screen, leave it
    if (!session.turns.length){ reset(); return; }
    var gap = Date.now() - (session.last || 0);
    if (gap > STALE_MS){ reset(); return; }        // reset() clears the session
    if (gap < SOFT_MS){                     // still warm - no prompt needed
      restoreTurns(false);
      touch();
      return;
    }
    restoreTurns(true);                     // paused - offer the choice
    askResume();
  }

  // ---------------- demo hook ----------------
  // The return-visit flows are defined by elapsed time, which makes them
  // untestable in a demo: nobody can wait ten minutes in front of an
  // audience, let alone twelve hours. So the clock is left alone and the
  // saved timestamp is moved backwards instead - the same thing the code
  // sees, reached in one call.
  //
  //   otus.pause()    the conversation went quiet 30 minutes ago
  //   otus.yesterday()  it was a day ago, past the stale threshold
  //   otus.state()    what the panel will do next time it opens
  //
  // Type one with the panel closed, then open the panel. Harmless in
  // production: it only rewrites a timestamp this widget already owns.
  window.otus = {
    // Backdate the session by `mins` minutes. Defaults to just past the soft
    // timeout, which is the welcome-back case.
    back: function(mins){
      var m = typeof mins === 'number' ? mins : 30;
      session.last = Date.now() - m * 60000;
      saveSession();
      if (softTimer){ clearTimeout(softTimer); softTimer = null; }
      paused = m * 60000 >= SOFT_MS;
      log.innerHTML = '';            // so the next open re-reads the session
      close();
      return this.state();
    },
    pause:     function(){ return this.back(30); },        // welcome back
    yesterday: function(){ return this.back(13 * 60); },   // stale, starts fresh
    // Put a half-filled ticket in the session, so the welcome back offers to
    // resume the form rather than only the transcript.
    ticket: function(){
      session.ticket = {name: 'Ali Rahman', email: '',
                        detail: 'Denied at the Finance door.'};
      saveSession();
      return this.back(30);
    },
    // Seed a short conversation, for when there is nothing to come back to.
    seed: function(){
      var now = Date.now();
      session.turns = [
        {role: 'me',  html: 'why was Ali Rahman denied at the Finance door?',
         ts: now - 120000},
        {role: 'bot', html: '<p>Work down the chain &mdash; the first broken'
                          + ' link is the answer.</p>', ts: now - 118000}
      ];
      saveSession();
      return this.back(30);
    },
    wipe:  function(){ clearSession(); log.innerHTML = ''; close(); return 'cleared'; },
    // What the panel will do next time it opens, and why.
    state: function(){
      var gap = Date.now() - (session.last || 0);
      // No session means no last turn, so there is no gap to report.
      var mins = session.last ? Math.round(gap / 60000) : 0;
      var next = !session.turns.length ? 'greet fresh - nothing saved'
               : gap > STALE_MS        ? 'greet fresh - older than 12 h'
               : gap < SOFT_MS         ? 'restore and carry on - under 10 min'
               :                         'restore dimmed, then welcome back';
      return {idleMinutes: mins, turns: session.turns.length,
              pendingTicket: !!filledTicket(), paused: paused, onOpen: next};
    }
  };

  // ---------------- raise a ticket ----------------
  // One bubble carrying the whole form: name, email and a description, with a
  // single submit. Each field validates on submit and keeps its own message,
  // so the user can correct everything in place rather than being re-asked
  // one question at a time.
  var ticket = null;              // the open form, or null

  var TICKET_FIELDS = [
    {key: 'name',  label: 'Name',  ph: 'John Doe', type: 'text',
     bad: 'Please enter your name.',
     ok: function(v){ return v.length >= 2; }},
    {key: 'email', label: 'Email', ph: 'john.doe@example.com', type: 'email',
     bad: 'That doesn&rsquo;t look like an email address.',
     ok: function(v){ return /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v); }},
    {key: 'detail', label: 'How can we help?',
     ph: 'Tell us what you need help with.',
     type: 'textarea',
     bad: 'A sentence or two would help whoever picks this up.',
     ok: function(v){ return v.length >= 10; }}
  ];

  function esc(v){
    return String(v == null ? '' : v)
      .replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  }

  // `fill` carries the values of a form the user abandoned, so resuming puts
  // back what was typed rather than asking for it again.
  function startTicket(fill){
    if (ticket) { ticket.querySelector('input,textarea').focus(); return; }
    // Guard the prefill: only a plain object of field values is honoured, so
    // being wired straight to an event listener cannot corrupt the form.
    if (!fill || typeof fill !== 'object' || fill.nodeType || fill.target) fill = {};

    var t = document.createElement('div');
    t.className = 'ai-turn bot ai-turn-form';
    var rows = '';
    for (var i = 0; i < TICKET_FIELDS.length; i++){
      var f = TICKET_FIELDS[i];
      var v = esc(fill[f.key] || '');
      rows += '<label class="ai-row" data-key="' + f.key + '">'
            +   '<span class="ai-row-label">' + f.label + '</span>'
            +   (f.type === 'textarea'
                 ? '<textarea rows="3" placeholder="' + f.ph + '">' + v + '</textarea>'
                 : '<input type="' + f.type + '" placeholder="' + f.ph + '"'
                   + ' value="' + v.replace(/"/g, '&quot;') + '">')
            +   '<span class="ai-row-err" hidden></span>'
            + '</label>';
    }
    t.innerHTML = '<div class="ai-bubble">'
      + '<button type="button" class="ai-form-x" aria-label="Close" title="Close">'
      +   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"'
      +   ' stroke-linecap="round"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>'
      + '</button>'
      + '<p class="ai-ask">'
      +   '<svg viewBox="-1.4 0.94 26.8 24" fill="none" stroke="currentColor" stroke-width="2.25"'
      +   ' stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
      +   '<path d="M1.75 6.75a2.25 2.25 0 0 1 2.25-2.25h20.25a2.25 2.25 0 0 1 2.25 2.25v3.38'
      +     'a2.81 2.81 0 0 0 0 5.62v3.38a2.25 2.25 0 0 1-2.25 2.25H4a2.25 2.25 0 0 1-2.25-2.25'
      +     'v-3.38a2.81 2.81 0 0 0 0-5.62Z"/>'
      +   '<path d="M15.5 4.5v2.25"/><path d="M15.5 12.75v2.25"/><path d="M15.5 21v-2.25"/></svg>'
      +   'Raise a ticket</p>'
      + '<div class="ai-form">' + rows
      +   '<button type="button" class="ai-form-go">Submit</button>'
      + '</div></div>';
    log.appendChild(t); down();
    ticket = t;

    t.querySelector('.ai-form-x').addEventListener('click', function(){
      t.parentNode && t.parentNode.removeChild(t);
      ticket = null;
      session.ticket = null;          // closed by hand - nothing to resume
      saveSession();
    });
    t.querySelector('.ai-form-go').addEventListener('click', function(){ submitTicket(t); });
    // Keep what has been typed, so a form left half filled survives a reload.
    t.querySelectorAll('input,textarea').forEach(function(el){
      el.addEventListener('input', function(){
        var d = {};
        for (var j = 0; j < TICKET_FIELDS.length; j++){
          var key = TICKET_FIELDS[j].key;
          var row = t.querySelector('.ai-row[data-key="' + key + '"]');
          d[key] = row.querySelector('input,textarea').value;
        }
        session.ticket = d;
        touch();
      });
    });
    // Enter submits from the single-line fields; the description takes newlines.
    t.querySelectorAll('input').forEach(function(el){
      el.addEventListener('keydown', function(e){
        if (e.key === 'Enter'){ e.preventDefault(); submitTicket(t); }
      });
    });
    t.querySelector('input').focus();
  }

  function submitTicket(t){
    var data = {}, bad = null;
    for (var i = 0; i < TICKET_FIELDS.length; i++){
      var f = TICKET_FIELDS[i];
      var row = t.querySelector('.ai-row[data-key="' + f.key + '"]');
      var el  = row.querySelector('input,textarea');
      var err = row.querySelector('.ai-row-err');
      var v   = el.value.trim();
      if (!f.ok(v)){
        err.innerHTML = f.bad; err.hidden = false;
        row.classList.add('ai-row-bad');
        if (!bad) bad = el;
      } else {
        err.hidden = true; row.classList.remove('ai-row-bad');
        data[f.key] = v;
      }
    }
    if (bad){ bad.focus(); return; }

    // Replace the form with what was entered, so the transcript reads back.
    // A reference the user can quote. Date-stamped and sequential, which is
    // what a real ticket number tends to look like.
    var CHARS = '23456789ABCDEFGHJKLMNPQRSTUVWXYZ';   // no 0/O or 1/I to misread
    var ref = 'TT-';
    for (var c = 0; c < 5; c++) ref += CHARS.charAt(Math.floor(Math.random() * CHARS.length));
    t.classList.remove('ai-turn-form');
    t.classList.add('ai-turn-receipt');
    t.querySelector('.ai-bubble').innerHTML =
        '<p class="ai-ticket-made">All done! Our support team will get back to you soon.</p>'
      + '<p class="ai-ticket-ref">'
      + '<span>Ticket ID</span><strong>' + ref + '</strong>'
      + '<button type="button" class="ai-ref-copy" data-ref="' + ref + '"'
      +   ' title="Copy" aria-label="Copy ticket ID">' + COPY_ICO + '</button></p>';
    t.insertAdjacentHTML('beforeend', stamp());
    record('bot', t.querySelector('.ai-bubble').innerHTML);

    // Hand the conversation back, so the panel does not read as finished.
    setTimeout(function(){
      bot({html: '<p>Anything else I can help you with?</p>'});
      input.focus();
    }, 700);
    ticket = null;
    session.ticket = null;            // submitted - no longer a form to resume
    saveSession();
  }

  var busy = false;

  function ask(text){
    var q = (text || '').trim();
    if (!q || busy) return;
    busy = true; send.disabled = true;
    unStale();                  // typing resumes the conversation
    me(q);
    input.value = ''; input.style.height = 'auto';
    var entry = answerFor(q), ghost = typing();
    fab.classList.remove('ai-asking');
    fab.classList.add('ai-thinking');
    document.body.classList.remove('ai-asking');
    document.body.classList.add('ai-thinking');
    // Pause scaled to answer length, so longer replies feel considered.
    setTimeout(function(){
      ghost.parentNode && ghost.parentNode.removeChild(ghost);
      fab.classList.remove('ai-thinking');
      document.body.classList.remove('ai-thinking');
      if (entry.miss){ fab.classList.add('ai-asking'); document.body.classList.add('ai-asking'); }
      bot(entry);
      busy = false; send.disabled = false; input.focus();
    }, Math.min(1400, 400 + entry.html.length * 1.5));
  }


  // The panel opens straight onto Otus's greeting — the same words the
  // bubble outside the panel uses, so the two read as one voice.
  function reset(){
    clearSession();
    missN = 0;
    fab.classList.remove('ai-thinking', 'ai-asking');
    document.body.classList.remove('ai-thinking', 'ai-asking');
    ticket = null;
    log.innerHTML = '';
    greetBubble();
    input.value = ''; input.style.height = 'auto';
    busy = false; send.disabled = false;
  }

  // Maximize — dock the panel as a full-height right rail, document shifted left.
  // The bubble is fixed to the bottom-right corner on every page, so there is
  // no position to track: the panel and the greeting take their place from the
  // same corner in CSS.

  // The greeting opens every page: dismissing it clears it for that page only,
  // so a reload always shows the same welcome.
  function dismissGreet(){
    if (!greet || greet.classList.contains('ai-gone')) return;
    greet.classList.add('ai-gone');
    if (idleTimer){ clearTimeout(idleTimer); idleTimer = null; }
    fab.classList.add('ai-idle');                 // free to idle now
  }
  if (greet){
    greet.style.visibility = 'hidden';
    document.getElementById('ai-greet-x').addEventListener('click', dismissGreet);
    // Clicking the greeting itself opens the panel, like the bubble.
    greet.addEventListener('click', function(e){
      if (e.target.closest('.ai-greet-x')) return;
      dismissGreet();
      fab.click();
    });
  }

  // The idle beat waits while the greeting is up, so the two never run at
  // once - but only for a few seconds, in case the bubble is never dismissed.
  var idleTimer = null;
  function startIdle(){
    if (fab.classList.contains('ai-idle')) return;
    var waiting = greet && !greet.classList.contains('ai-gone');
    if (!waiting){ fab.classList.add('ai-idle'); return; }
    if (idleTimer) return;
    idleTimer = setTimeout(function(){
      idleTimer = null;
      fab.classList.add('ai-idle');               // start anyway after the hold
    }, 6000);
  }

  // Entrance, then the greeting, then the idle loop. One pass on load:
  // Otus pops in, peeks up, the bubble follows ~200ms behind, and only then
  // does he settle into the occasional blink and float.
  (function intro(){
    var reduce = false;
    try { reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}
    if (reduce){
      if (greet) greet.style.visibility = '';
      fab.classList.add('ai-idle');
      return;
    }
    fab.classList.add('ai-pre');
    requestAnimationFrame(function(){
      fab.classList.remove('ai-pre');
      fab.classList.add('ai-enter');
    });
    setTimeout(function(){
      fab.classList.remove('ai-enter');
      fab.classList.add('ai-peek');                 // he looks up...
      setTimeout(function(){
        if (greet) greet.style.visibility = '';     // ...and the bubble follows
      }, 210);
      setTimeout(function(){
        fab.classList.remove('ai-peek');
        startIdle();
      }, 560);
    }, 540);
  })();

  // An earlier build let the bubble be dragged aside and saved the spot.
  // It is fixed to the corner now, so clear anything that was left behind.
  try { localStorage.removeItem('srs.ai.pos'); } catch (e) {}

  var maxBtn = document.getElementById('ai-max');
  function setDocked(on){
    document.body.classList.toggle('ai-docked', on);
    maxBtn.title = on ? 'Restore to bubble' : 'Dock to right panel';
    maxBtn.setAttribute('aria-label', maxBtn.title);
    try { localStorage.setItem('srs.ai.docked', on ? '1' : '0'); } catch (e) {}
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
    if (!panel.hidden){ close(); return; }
    dismissGreet();
    panel.hidden = false;
    document.body.classList.add('ai-open');
    // Reopen in whichever mode was last used.
    var wasDocked = false;
    try { wasDocked = localStorage.getItem('srs.ai.docked') === '1'; } catch (e) {}
    setDocked(wasDocked);
    openLog();
    input.focus();
  });

  // Copy a message. Delegated, so turns added later need no new listener.
  log.addEventListener('click', function(e){
    var btn = e.target.closest && e.target.closest('.ai-copy');
    if (!btn) return;
    var turn = btn.closest('.ai-turn');
    var bubble = turn && turn.querySelector('.ai-bubble');
    if (!bubble) return;
    var text = bubble.innerText.trim();
    var done = function(){
      btn.classList.add('ai-copied');
      btn.title = 'Copied';
      setTimeout(function(){ btn.classList.remove('ai-copied'); btn.title = 'Copy'; }, 1400);
    };
    if (navigator.clipboard && navigator.clipboard.writeText){
      navigator.clipboard.writeText(text).then(done, function(){});
    } else {
      // Older browsers: a hidden textarea is the only route.
      var ta = document.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly', '');
      ta.style.cssText = 'position:fixed;left:-9999px';
      document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); done(); } catch (err) {}
      document.body.removeChild(ta);
    }
  });

  var FEEDBACK = {
    up:   {ask: 'Thanks for the positive feedback! Any additional thoughts?',
           ph:  'What made this response helpful?'},
    down: {ask: 'Thanks for letting us know. What could be improved?',
           ph:  'What was unhelpful about this response?'}
  };
  var MAX_NOTE = 500;

  // The follow-up panel: a short prompt, a box with a counter, and the choice
  // to skip. One panel at a time, replaced if another turn is rated.
  function feedbackPanel(turn, dir){
    var old = log.querySelector('.ai-fb');
    if (old) old.parentNode.removeChild(old);
    var cfg = FEEDBACK[dir];
    var box = document.createElement('div');
    box.className = 'ai-fb';
    box.innerHTML = '<p class="ai-fb-ask">' + cfg.ask + '</p>'
      + '<textarea rows="3" maxlength="' + MAX_NOTE + '" placeholder="' + cfg.ph + '"></textarea>'
      + '<div class="ai-fb-foot">'
      +   '<span class="ai-fb-count">0/' + MAX_NOTE + '</span>'
      +   '<button type="button" class="ai-fb-skip">Skip</button>'
      +   '<button type="button" class="ai-fb-add">Send</button>'
      + '</div>';
    turn.appendChild(box); down();

    var ta = box.querySelector('textarea');
    var count = box.querySelector('.ai-fb-count');
    ta.addEventListener('input', function(){
      count.textContent = ta.value.length + '/' + MAX_NOTE;
    });
    function close(){ box.parentNode && box.parentNode.removeChild(box); }
    box.querySelector('.ai-fb-skip').addEventListener('click', close);
    box.querySelector('.ai-fb-add').addEventListener('click', function(){
      // Nothing is sent anywhere — this is a UI mockup.
      box.innerHTML = '<p class="ai-fb-done">Thanks! This helps me improve.</p>';
      setTimeout(close, 2200);
    });
    ta.focus();
  }

  // Copy a ticket reference. Separate from the message copy, since the value
  // is the ID alone rather than the line it sits in.
  log.addEventListener('click', function(e){
    var btn = e.target.closest && e.target.closest('.ai-ref-copy');
    if (!btn) return;
    var ref = btn.getAttribute('data-ref');
    var done = function(){
      btn.classList.add('ai-copied'); btn.title = 'Copied';
      setTimeout(function(){ btn.classList.remove('ai-copied'); btn.title = 'Copy'; }, 1400);
    };
    if (navigator.clipboard && navigator.clipboard.writeText){
      navigator.clipboard.writeText(ref).then(done, function(){});
    } else {
      var ta = document.createElement('textarea');
      ta.value = ref; ta.setAttribute('readonly', '');
      ta.style.cssText = 'position:fixed;left:-9999px';
      document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); done(); } catch (err) {}
      document.body.removeChild(ta);
    }
  });

  // Rate an answer. One verdict per turn: clicking the other thumb moves it,
  // clicking the same one again clears it.
  log.addEventListener('click', function(e){
    var btn = e.target.closest && e.target.closest('.ai-rate');
    if (!btn) return;
    var row = btn.closest('.ai-time');
    var turn = btn.closest('.ai-turn');
    var was = btn.classList.contains('ai-rated');
    row.querySelectorAll('.ai-rate').forEach(function(el){ el.classList.remove('ai-rated'); });
    var open = turn.querySelector('.ai-fb');
    if (open) open.parentNode.removeChild(open);
    if (was){
      row.classList.remove('ai-has-rating');
    } else {
      btn.classList.add('ai-rated');
      row.classList.add('ai-has-rating');
      feedbackPanel(turn, btn.getAttribute('data-rate'));
    }
  });

  document.getElementById('ai-ticket')
    .addEventListener('click', function(){ startTicket(); });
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
    // A preview page may show a second copy of this widget; a press on it
    // is not a press on the document, so it must not close this panel.
    if (target && target.closest && target.closest('[class*="ai-fab"],[class*="ai-panel"],[class*="ai-greet"]')) return;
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
