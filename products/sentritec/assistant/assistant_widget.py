# =====================================================================
# Otus — the in-document AI assistant.
# (Otus is the genus of scops owls; Greek "otos", eared owl — the ear
#  tufts on the mark are the namesake.)
#
# Shared by every SRS generator: each one imports ASSISTANT and splices
# it into SHELL_TAIL just before </body>. inject_assistant.py writes the
# same widget into the hub and the standalone pages.
#
# Answers come from the real Otus agent in assistant/ts/docs-chatbot (a
# Mastra server that searches the indexed docs). The widget posts each
# question to <base>/api/agents/otus/stream, where <base> is
#   - window.OTUS_API_BASE_URL, when a page sets it;
#   - http://localhost:4111 on localhost or a file:// page;
#   - otherwise the page's own origin, which the server proxies to Mastra.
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
        <g class="ai-owl-tufts" fill="var(--ai-owl-ink,#363B57)"><g class="ai-owl-ear ai-owl-ear-l"><path d="M 193.5,148.4 L 107.7,139.6 C 99.3,114.5 99.3,88.1 106.4,67 C 111.6,51.1 125.7,38.8 137.2,33.5 Q 140.7,32.6 142.4,35.7 L 221.1,96.4 Z"/></g><g class="ai-owl-ear ai-owl-ear-r"><path d="M 538.5,148.4 L 624.3,139.6 C 632.7,114.5 632.7,88.1 625.6,67 C 620.4,51.1 606.3,38.8 594.8,33.5 Q 591.3,32.6 589.6,35.7 L 510.9,96.4 Z"/></g></g>
      <path class="ai-owl-body" fill="var(--ai-owl-ink,#363B57)" d="M 196,94 L 536,94 A 190 168 0 0 1 726,262 L 726,358 A 190 168 0 0 1 536,526 L 345,526 C 300,528 258,562 222,593 C 205,608 193,603 195,584 L 197,527 L 196,526 A 190 168 0 0 1 6,358 L 6,262 A 190 168 0 0 1 196,94 Z"/>

      <g class="ai-owl-centerfix" transform="translate(2 0)"><path class="ai-owl-face" fill="#fff" d="M 364,237.5 A 156 148 0 0 0 228,162 A 156 148 0 0 0 72,310 A 156 148 0 0 0 228,458 L 500,458 A 156 148 0 0 0 656,310 A 156 148 0 0 0 500,162 A 156 148 0 0 0 364,237.5 Z"/>
      <path class="ai-owl-beak" fill="#1A1A1A" d="M 332,350 L 396,350 Q 406,350 400,358 L 373,395 Q 364,405 355,395 L 328,358 Q 322,350 332,350 Z"/>
      <g class="ai-owl-eyes"><g class="ai-owl-eye"><circle cx="208" cy="310" r="72" fill="#616794"/><circle class="ai-owl-pupil" cx="212" cy="314" r="44" fill="#1F2233"/><circle class="ai-owl-glint" cx="190" cy="292" r="16" fill="#fff"/></g><g class="ai-owl-eye"><circle cx="520" cy="310" r="72" fill="#616794"/><circle class="ai-owl-pupil" cx="524" cy="314" r="44" fill="#1F2233"/><circle class="ai-owl-glint" cx="502" cy="292" r="16" fill="#fff"/></g></g>
      </g></g>
      <!-- Thinking: three dots rising away from the right tuft. -->
      <g class="ai-owl-think" fill="#8389B5">
        <circle cx="754" cy="46" r="28"/>
        <circle cx="838" cy="46" r="28"/>
        <circle cx="922" cy="46" r="28"/>
      </g>
      <!-- Puzzled: a question mark above the right tuft. -->
      <g class="ai-owl-ask" fill="none" stroke="#8389B5" stroke-width="40"
         stroke-linecap="round" stroke-linejoin="round">
        <path d="M 712,22 q 0,-46 46,-46 q 44,0 44,42 q 0,31 -42,48 q -17,7 -17,27"/>
        <path d="M 743,156 l 0,2"/>
      </g>
      </g>
    </g>
  </svg></span>
  <svg class="ai-ico-close" viewBox="0 0 48 48" fill="none" aria-hidden="true">
    <circle cx="24" cy="24" r="23" fill="#F4F5F9"/>
    <path d="M17.5 17.5 30.5 30.5M30.5 17.5 17.5 30.5" stroke="#454B6B" stroke-width="1.9" stroke-linecap="round"/>
  </svg>
</button>

<div class="ai-panel" id="ai-panel" hidden>
  <div class="ai-head">
    <span class="ai-avatar"><svg viewBox="5.5 8 318 224.5" fill="none" aria-hidden="true">
    <g transform="translate(12.0000 38.4975) scale(0.294416)">
      <g class="ai-owl-head" transform="translate(29.3200 0) scale(0.920 1)">
        <g class="ai-owl-tufts" fill="#363B57"><g class="ai-owl-ear ai-owl-ear-l"><path d="M 193.5,148.4 L 107.7,139.6 C 99.3,114.5 99.3,88.1 106.4,67 C 111.6,51.1 125.7,38.8 137.2,33.5 Q 140.7,32.6 142.4,35.7 L 221.1,96.4 Z"/></g><g class="ai-owl-ear ai-owl-ear-r"><path d="M 538.5,148.4 L 624.3,139.6 C 632.7,114.5 632.7,88.1 625.6,67 C 620.4,51.1 606.3,38.8 594.8,33.5 Q 591.3,32.6 589.6,35.7 L 510.9,96.4 Z"/></g></g>
      <path class="ai-owl-body" fill="#363B57" d="M 196,94 L 536,94 A 190 168 0 0 1 726,262 L 726,358 A 190 168 0 0 1 536,526 L 345,526 C 300,528 258,562 222,593 C 205,608 193,603 195,584 L 197,527 L 196,526 A 190 168 0 0 1 6,358 L 6,262 A 190 168 0 0 1 196,94 Z"/>

      <g class="ai-owl-centerfix" transform="translate(2 0)"><path class="ai-owl-face" fill="#fff" d="M 364,237.5 A 156 148 0 0 0 228,162 A 156 148 0 0 0 72,310 A 156 148 0 0 0 228,458 L 500,458 A 156 148 0 0 0 656,310 A 156 148 0 0 0 500,162 A 156 148 0 0 0 364,237.5 Z"/>
      <path class="ai-owl-beak" fill="#1A1A1A" d="M 332,350 L 396,350 Q 406,350 400,358 L 373,395 Q 364,405 355,395 L 328,358 Q 322,350 332,350 Z"/>
      <g class="ai-owl-eyes"><g class="ai-owl-eye"><circle cx="208" cy="310" r="72" fill="#616794"/><circle class="ai-owl-pupil" cx="212" cy="314" r="44" fill="#1F2233"/><circle class="ai-owl-glint" cx="190" cy="292" r="16" fill="#fff"/></g><g class="ai-owl-eye"><circle cx="520" cy="310" r="72" fill="#616794"/><circle class="ai-owl-pupil" cx="524" cy="314" r="44" fill="#1F2233"/><circle class="ai-owl-glint" cx="502" cy="292" r="16" fill="#fff"/></g></g>
      <!-- Thinking: three dots rising away from the right tuft. -->

      <!-- Puzzled: a question mark above the right tuft. -->

      <g class="ai-owl-think" fill="#8389B5">
        <circle cx="754" cy="46" r="28"/><circle cx="838" cy="46" r="28"/>
        <circle cx="922" cy="46" r="28"/>
      </g>
      <g class="ai-owl-ask" fill="none" stroke="#8389B5" stroke-width="40"
         stroke-linecap="round" stroke-linejoin="round">
        <path d="M 712,22 q 0,-46 46,-46 q 44,0 44,42 q 0,31 -42,48 q -17,7 -17,27"/>
        <path d="M 743,156 l 0,2"/>
      </g>
      </g>
    </g>
  </svg><span class="ai-dot" role="img" aria-label="Online" title="Online"></span></span>
    <span class="ai-who"><b>Otus<span class="ai-tag">Beta</span></b><i>AI Assistant</i></span>
    <button class="ai-history-button" id="ai-history-button" type="button" title="Conversation history" aria-label="Conversation history" aria-expanded="false" aria-controls="ai-history"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></button>
    <button class="ai-max" id="ai-max" type="button" title="Dock to right panel" aria-label="Dock to right panel"><svg class="ai-ico-max" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M15 3v18"/></svg><svg class="ai-ico-min" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M15 3v18"/><path d="m10 9-3 3 3 3"/></svg></button>
    <button class="ai-reset" id="ai-reset" type="button" title="New chat" aria-label="New chat"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/></svg></button>
  </div>
  <section class="ai-history" id="ai-history" aria-label="Conversation history" hidden>
    <div class="ai-history-heading"><h3>Conversation history</h3><button id="ai-history-back" type="button">Back to chat</button></div>
    <p class="ai-history-note">Saved in this browser. Open any conversation to continue where you left off.</p>
    <div id="ai-history-list"></div>
  </section>
  <p class="ai-history-warning" id="ai-history-warning" role="status" hidden></p>
  <div class="ai-log" id="ai-log" aria-live="polite"></div>
  <form class="ai-composer" id="ai-composer">
    <textarea id="ai-input" rows="1" placeholder="Ask me anything&hellip;" autocomplete="off"></textarea>
    <button class="ai-send" id="ai-send" type="submit" title="Send" aria-label="Send"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/></svg></button>
  </form>
  <p class="ai-madeby">Powered by <b>TimeTec</b></p>
</div>

<style>
/* Sentritec indigo: the owl is #363B57, the chrome keeps the shell's
   #454B6B, and the softer #8389B5 carries borders, focus rings and the
   owl's thinking accents. --ai-owl-ink tints the owl's own markings. */
/* No circle — the owl stands on its own, so it carries the colour itself:
   indigo body, white face mask. --ai-owl-ink is that indigo. */
.ai-fab{--ai-brand:#454B6B;--ai-owl-ink:#363B57;
  position:fixed;bottom:64px;right:18px;z-index:72;width:90px;height:90px;border:0;cursor:pointer;
  background:none;padding:0;color:#454B6B;display:flex;align-items:center;justify-content:center;overflow:visible;
  transition:transform .16s ease}
/* The owl casts no shadow of its own — it sits on a soft ellipse instead, so
   it reads as standing on the page rather than floating above it. The ellipse
   is ::before so it stays behind the owl and never tints the mark.
   One flat colour, not a gradient and not a true blur: a solid pale indigo
   ellipse with a hair of blur to soften the edge, so it reads as a drawn
   part of the mark rather than a cast shadow: a crisp edge, no blur. It is
   narrower than the owl,
   and the -5px nudge centres it under the owl rather than under the button:
   the icon's viewBox carries spare width on the right for the thinking
   dots and question mark, which puts the owl itself left of the button's
   centre. */
.ai-fab::before{content:'';position:absolute;left:50%;bottom:5px;z-index:-1;
  width:30px;height:7px;transform:translateX(calc(-50% - 10.7px));
  background:#E4E6EF;border-radius:50%;
  transition:width .3s ease,height .3s ease,opacity .3s ease}
.ai-fab .ai-ico-open{width:94px;height:94px;overflow:visible}

/* Greeting — a speech bubble above the owl, shown until it is dismissed or
   the panel is opened. It is anchored to the same corner as the bubble, so
   the two stay together. */
.ai-greet{position:fixed;z-index:69;bottom:162px;right:18px;
  max-width:310px;width:max-content;padding:13px 34px 13px 16px;
  background:#FFFFFF;border:1px solid #E4E6EF;color:#1F2233;border-radius:18px;
  font-family:"IBM Plex Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
  font-size:14.5px;line-height:1.5;
  box-shadow:0 1px 3px rgba(54,59,87,.06),0 6px 16px -10px rgba(54,59,87,.18);
  animation:aiGreetIn .46s cubic-bezier(.16,.72,.28,1) both;
  transform-origin:88% 100%;will-change:transform,opacity}
.ai-greet p{margin:0}
.ai-greet-x{position:absolute;top:6px;right:6px;width:19px;height:19px;padding:0;border:0;
  background:none;color:#1F2233;opacity:.35;cursor:pointer;border-radius:50%;
  display:flex;align-items:center;justify-content:center;transition:opacity .14s ease,background .14s ease}
.ai-greet-x svg{width:11px;height:11px}
.ai-greet-x:hover{opacity:.85;background:rgba(31,34,51,.1)}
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
  filter:drop-shadow(0 2px 5px rgba(54,59,87,.18)) drop-shadow(0 8px 18px rgba(54,59,87,.16))}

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
  --surface-sunk:#F4F5F9; --rule:#E4E6EF; --rule-strong:#D3D6E3;
  --muted:#6B7088; --ink-soft:#3C4055;
}
.ai-panel{font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;position:fixed;bottom:160px;right:18px;z-index:70;width:min(440px,calc(100vw - 36px));height:min(820px,calc(100vh - 170px));display:flex;flex-direction:column;overflow:hidden;background:var(--surface);border:1px solid var(--rule-strong);border-radius:14px;box-shadow:0 2px 6px rgba(25,25,25,.06),0 20px 50px -16px rgba(25,25,25,.45);animation:aiIn .18s cubic-bezier(.2,.7,.3,1) both}
.ai-panel[hidden]{display:none}
.ai-panel,.ai-panel *{box-sizing:border-box}
@keyframes aiIn{from{opacity:0;transform:translateY(8px) scale(.985)}to{opacity:1;transform:none}}

.ai-head{display:flex;align-items:center;gap:11px;padding:16px 15px;border-bottom:1px solid #E4E6EF;background:#F4F5F9;flex:none}
.ai-avatar{position:relative;flex:none;width:44px;height:44px;color:#fff;background:#ECEDF2;border-radius:50%;display:flex;align-items:center;justify-content:center}
.ai-avatar svg{width:47px;height:47px;transform:translate(5px,-1.3px)}
/* Online indicator — 7px is 17.5% of the 40px icon, with a 2px white
   border, sat bottom-right so it overlaps the mark slightly. */
.ai-dot{position:absolute;right:2px;bottom:2px;flex:none;width:9px;height:9px;
  min-width:9px;min-height:9px;box-sizing:border-box;border-radius:50%;
  background:#10B981;box-shadow:0 0 0 2px #fff}
.ai-who{flex:1;min-width:0;display:flex;flex-direction:column}
.ai-who b{font-size:15.5px;font-weight:600;color:#1F2233;line-height:1.35;display:flex;align-items:center;gap:7px;margin-bottom:3px}
.ai-tag{font-size:10px;font-weight:600;letter-spacing:.07em;text-transform:uppercase;
  color:rgba(31,34,51,.9);background:rgba(255,255,255,.3);
  border:1px solid rgba(31,34,51,.22);
  border-radius:4px;padding:1px 5px;line-height:1.5}
.ai-who i{font-style:normal;font-weight:400;font-size:12.5px;color:rgba(31,34,51,.78);display:flex;align-items:center;gap:5px;line-height:1.3}

.ai-max{flex:none;border:0;background:none;color:rgba(31,34,51,.72);width:31px;height:31px;border-radius:50%;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0;transition:color .14s ease,background .14s ease,transform .18s ease}
.ai-max:hover{color:#1F2233;background:rgba(54,59,87,.08)}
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
.ai-max+.ai-reset{margin-left:-5px}
/* The last control's icon sits inside a larger hit area, so without this
   its ink would read further from the edge than the avatar does. */
.ai-reset{margin-right:-7px}
.ai-reset{flex:none;border:0;background:none;color:rgba(31,34,51,.72);width:31px;height:31px;border-radius:50%;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0;transition:color .14s ease,background .14s ease,transform .18s ease}
.ai-reset:hover{color:#1F2233;background:rgba(54,59,87,.08)}
.ai-reset svg{width:16px;height:16px}

/* Header controls animate on hover so the bare icons still feel live. */
.ai-max svg,.ai-reset svg{transition:transform .22s cubic-bezier(.3,.8,.3,1)}
.ai-max:hover{transform:translateY(-1px)}
.ai-max:hover svg{transform:scale(1.1)}
.ai-max:active svg{transform:scale(.94)}
.ai-reset:hover{transform:translateY(-1px)}
.ai-reset:hover svg{transform:rotate(-90deg)}
.ai-reset:active svg{transform:rotate(-90deg) scale(.94)}
.ai-history-button{flex:none;border:0;background:none;color:inherit;width:31px;height:31px;border-radius:50%;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0}
.ai-history-button:hover{background:rgba(54,59,87,.08)}
.ai-history-button svg{width:17px;height:17px}
.ai-history{flex:1;min-height:0;overflow-y:auto;padding:14px}
.ai-history[hidden],.ai-log[hidden],.ai-composer[hidden]{display:none}
.ai-history-heading{display:flex;align-items:center;justify-content:space-between;gap:8px}
.ai-history-heading h3{font-size:14px;margin:0}
.ai-history-heading button{font:inherit;font-size:12px;border:0;background:none;color:var(--chrome);cursor:pointer;padding:5px}
.ai-history-note{font-size:12px;line-height:1.5;color:var(--muted)}
.ai-history-item{display:block;width:100%;text-align:left;font:inherit;font-size:13px;color:var(--ink);background:var(--surface,#fff);border:1px solid var(--rule);border-radius:8px;padding:10px;margin:8px 0;cursor:pointer;overflow-wrap:anywhere}
.ai-history-item[aria-current="true"]{border-color:var(--chrome-soft)}
.ai-history-item small{display:block;margin-top:5px;color:var(--muted);font-size:11px}
.ai-history-warning{margin:0;padding:8px 13px;font-size:12px;line-height:1.4;background:#fff3d6;color:#684b0f}
@media (prefers-reduced-motion:reduce){
  .ai-max svg,.ai-reset svg,.ai-max:hover,.ai-reset:hover{transition:none;transform:none}
}
.ai-log{flex:1;min-height:0;overflow-y:auto;padding:15px 13px 8px;display:flex;flex-direction:column;gap:16px;scrollbar-width:thin}
.ai-log::-webkit-scrollbar{width:6px}
.ai-log::-webkit-scrollbar-thumb{background:rgba(0,0,0,.17);border-radius:3px}
.ai-turn{display:flex;flex-direction:column;min-width:0;max-width:88%;align-self:flex-start}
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
.ai-copy:hover,.ai-rate:hover{color:var(--ink-soft);background:rgba(31,34,51,.07)}
/* A chosen rating stays lit, and the other fades back so the answer
   carries one clear verdict. */
.ai-rate[data-rate="up"].ai-rated{opacity:1;color:#15803D;background:rgba(21,128,61,.12)}
.ai-rate[data-rate="down"].ai-rated{opacity:1;color:#C2383E;background:rgba(194,56,62,.12)}
.ai-rate[data-rate="up"].ai-rated:hover{background:rgba(21,128,61,.2);color:#15803D}
.ai-rate[data-rate="down"].ai-rated:hover{background:rgba(194,56,62,.2);color:#C2383E}
.ai-time.ai-has-rating .ai-rate:not(.ai-rated){opacity:.3}
/* Follow-up after a rating: a prompt, a box and the choice to skip. */
.ai-fb{margin-top:20px;align-self:stretch;padding:14px 14px 13px;
  background:var(--surface-sunk,#F4F5F9);border:1px solid var(--rule);border-radius:12px}
.ai-fb-ask{margin:0 0 13px;text-align:center;font-size:12.5px;font-weight:600;
  line-height:1.45;color:var(--ink)}
.ai-fb textarea{width:100%;box-sizing:border-box;font:inherit;font-size:12.5px;color:var(--ink);
  background:#fff;border:1px solid var(--rule-strong);border-radius:9px;padding:8px 10px;
  outline:none;resize:vertical;min-height:58px;line-height:1.5;
  transition:border-color .14s ease,box-shadow .14s ease}
.ai-fb textarea::placeholder{color:var(--muted)}
.ai-fb textarea:focus{border-color:var(--chrome);box-shadow:0 0 0 3px rgba(97,103,148,.14)}
.ai-fb-foot{margin-top:9px;display:flex;align-items:center;gap:10px}
.ai-fb-count{flex:1;font-size:11px;color:var(--muted);font-variant-numeric:tabular-nums}
.ai-fb-skip{font:inherit;font-size:13px;font-weight:600;color:var(--ink-soft);
  background:none;border:0;padding:8px 10px;cursor:pointer;border-radius:999px}
.ai-fb-skip:hover{color:var(--ink);background:rgba(31,34,51,.06)}
.ai-fb-add{font:inherit;font-size:13px;font-weight:600;color:#fff;background:var(--chrome);
  border:0;border-radius:999px;padding:8px 16px;cursor:pointer;
  transition:filter .14s ease,transform .14s ease}
.ai-fb-add:hover{filter:brightness(1.08)}
.ai-fb-add:active{transform:scale(.97)}
.ai-fb-done{margin:0;text-align:center;font-size:12.5px;color:var(--ink-soft)}
.ai-copy.ai-copied{opacity:1;color:#454B6B}
.ai-bubble{border-radius:14px;padding:9px 13px;font-size:13px;font-weight:400;line-height:1.58;color:var(--ink-soft);overflow-wrap:anywhere}
.ai-bubble,.ai-answer-ui,.ai-ui-column,.ai-ui-text,.ai-source-list,.ai-source-card,.ai-table-wrap,.ai-bubble pre{min-width:0;max-width:100%}
.ai-turn.bot .ai-bubble{background:var(--surface-sunk,#F4F5F9);border:1px solid var(--rule);border-top-left-radius:4px}
.ai-turn.me .ai-bubble{background:var(--chrome);color:#fff;border-top-right-radius:4px}
.ai-bubble p{margin:0 0 7px}
.ai-bubble p:last-child{margin-bottom:0}
.ai-bubble ul{margin:0 0 7px;padding-left:17px}
.ai-bubble li{margin:2px 0}
.ai-bubble strong{font-weight:600;color:var(--ink)}
.ai-turn.me .ai-bubble strong{color:#fff}
/* Answers arrive as Markdown, so headings, numbered lists and code need a
   style that fits the bubble. */
.ai-bubble ol{margin:0 0 7px;padding-left:21px}
.ai-bubble h1,.ai-bubble h2,.ai-bubble h3,.ai-bubble h4{font-size:13px;line-height:1.4;margin:4px 0 7px;color:var(--ink);font-weight:650}
.ai-bubble code{font-family:"IBM Plex Mono",monospace;font-size:.92em;background:rgba(54,59,87,.08);border-radius:4px;padding:1px 4px}
.ai-bubble pre{overflow:auto;white-space:pre;padding:10px;background:rgba(54,59,87,.06);border-radius:6px;max-height:320px}
.ai-bubble pre code{padding:0;background:none}
.ai-table-wrap{overflow-x:auto}
.ai-bubble table{border-collapse:collapse;font-size:.92em;width:100%}
.ai-bubble th,.ai-bubble td{padding:6px 8px;border:1px solid var(--rule);text-align:left;vertical-align:top}
.ai-tool{margin:0 0 8px;border:1px solid var(--rule);border-radius:6px;font-size:12px}
.ai-tool summary{padding:7px 9px;cursor:pointer;overflow-wrap:anywhere}
.ai-tool pre{margin:0;border-radius:0;font-size:11px}
.ai-tool[data-state="failed"],.ai-tool[data-state="interrupted"]{border-color:#bd6969}
.ai-stream-status{font-size:12px;color:var(--muted);margin:6px 0}
.ai-source-list{display:grid;grid-template-columns:minmax(0,1fr);gap:6px;padding:0 8px 8px}
.ai-source-card{border:1px solid var(--rule);border-radius:5px;padding:8px;overflow-wrap:anywhere}
.ai-source-card small{display:block;color:var(--muted);margin-top:3px}
.ai-source-card p{margin:5px 0 0}
.ai-answer-ui:empty{display:none}
.ai-answer-ui:not(:empty){margin:10px 0 14px}
.ai-turn.bot .ai-tools,.ai-turn.bot .ai-answer{display:none!important}
.ai-ui-column{display:grid;grid-template-columns:minmax(0,1fr);gap:8px}
.ai-ui-card{background:var(--surface,#fff)}
/* A cited source is a link pill inside the sentence. */
.ai-bubble a.ai-cite{display:inline-block;max-width:100%;white-space:normal;overflow-wrap:anywhere;vertical-align:1px;margin:0 1px}

/* Quick replies — the two outlined pill buttons under the welcome-back
   prompt. */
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
.ai-cites{display:flex;flex-wrap:wrap;gap:5px;margin-top:9px}
.ai-cite{display:inline-flex;align-items:center;gap:4px;font-size:10.5px;font-weight:500;font-family:"IBM Plex Mono",monospace;color:var(--chrome);background:#fff;border:1px solid var(--rule-strong);border-radius:999px;padding:2px 8px;cursor:pointer;text-decoration:none}
.ai-cite:hover{background:#EEEFF5;border-color:var(--chrome-soft,#8389B5)}
.ai-cite svg{width:10px;height:10px;flex:none}

.ai-typing{display:flex;gap:4px;padding:4px 1px}
.ai-typing i{width:5px;height:5px;border-radius:50%;background:#A9A9B6;animation:aiBlink 1.25s infinite ease-in-out}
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
.ai-composer textarea:focus{outline:none;border-color:var(--chrome-soft,#8389B5);box-shadow:0 0 0 3px rgba(97,103,148,.14)}
/* The composer bottom-aligns, so a tall message keeps the button by its last
   line. The margin is half the gap between the one-line field (19.5px line +
   18px padding + 2px border) and the 34px button, which centres the two. */
.ai-send{flex:none;width:34px;height:34px;margin-bottom:2.75px;border-radius:50%;border:0;background:#191919;color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer}
.ai-send:hover{background:#000}
.ai-send:disabled{background:#D6D6DE;cursor:default}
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
  // ---------------- the agent ----------------
  // The docs root, as a path. The hub sits at the root; SRS, standalone and
  // reference pages sit one folder below it.
  var DOCS_ROOT = location.pathname.replace(/\/(srs|user-guide|others|pages)\/[^\/]*$/, '/')
                                   .replace(/[^\/]*$/, '');

  // Replies are Markdown. Rendered here with a small, escape-first parser:
  // every piece of text is escaped, and only links to http(s) or a relative
  // docs path become anchors.
  function escapeHtml(value){
    return value.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;');
  }

  function answerInline(value){
    var source = String(value || '').replace(/\\\*/g, '*').replace(/\\#/g, '#')
      .replace(/\\-/g, '-').replace(/\\\[/g, '[').replace(/\\\]/g, ']')
      .replace(/\\\(/g, '(').replace(/\\\)/g, ')').replace(/\\`/g, '`');
    var token = /\*\*(.+?)\*\*|\*([^*]+)\*|`([^`]+)`|\[([^\]]+)\]\(([^)\s]+)\)/g;
    var html = '';
    var cursor = 0;
    var match;
    while ((match = token.exec(source))) {
      html += escapeHtml(source.slice(cursor, match.index));
      if (match[1] !== undefined) {
        html += '<strong>' + answerInline(match[1]) + '</strong>';
      } else if (match[2] !== undefined) {
        html += '<em>' + escapeHtml(match[2]) + '</em>';
      } else if (match[3] !== undefined) {
        html += '<code>' + escapeHtml(match[3]) + '</code>';
      } else {
        var href = match[5];
        var allowed = /^https?:\/\//i.test(href)
          || (/^(?!\/\/)(?:\/|\.\.?\/|#|[A-Za-z0-9_-]+\/)/.test(href));
        // The agent cites paths from the docs root ("srs/x.html#fr-02"). A
        // page one folder down would resolve those under itself, so they are
        // rebased onto the root first.
        if (allowed && /^[A-Za-z0-9_-]+\//.test(href)) href = DOCS_ROOT + href;
        if (allowed) {
          html += '<a class="ai-cite" href="' + escapeHtml(href) + '" target="_blank" rel="noopener noreferrer">'
            + answerInline(match[4]) + '</a>';
        } else {
          html += escapeHtml(match[0]);
        }
      }
      cursor = token.lastIndex;
    }
    return html + escapeHtml(source.slice(cursor));
  }

  function answerHtml(value){
    var source = String(value || '');
    var lines = source.split(/\r?\n/);
    var html = '';
    var paragraph = [];
    var listType = '';
    var listItems = [];
    var codeLines = null;
    var tableRows = null;

    function flushParagraph(){
      if (!paragraph.length) return;
      html += '<p>' + paragraph.map(answerInline).join('<br>') + '</p>';
      paragraph = [];
    }
    function flushList(){
      if (!listItems.length) return;
      html += '<' + listType + '>' + listItems.map(function(item){ return '<li>' + answerInline(item) + '</li>'; }).join('') + '</' + listType + '>';
      listItems = [];
      listType = '';
    }

    function tableCells(line){ return line.trim().replace(/^\||\|$/g, '').split('|').map(function(cell){ return cell.trim(); }); }
    function flushTable(){
      if (!tableRows) return;
      html += '<div class="ai-table-wrap"><table><thead><tr>'
        + tableRows[0].map(function(cell){ return '<th>' + answerInline(cell) + '</th>'; }).join('')
        + '</tr></thead><tbody>' + tableRows.slice(1).map(function(row){
          return '<tr>' + row.map(function(cell){ return '<td>' + answerInline(cell) + '</td>'; }).join('') + '</tr>';
        }).join('') + '</tbody></table></div>';
      tableRows = null;
    }
    lines.forEach(function(line, index){
      var text = line.trim();
      if (/^```/.test(text)){
        flushParagraph(); flushList(); flushTable();
        if (codeLines !== null){ html += '<pre><code>' + escapeHtml(codeLines.join('\n')) + '</code></pre>'; codeLines = null; }
        else codeLines = [];
        return;
      }
      if (codeLines !== null){ codeLines.push(line); return; }
      if (tableRows){
        if (/^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$/.test(text)) return;
        if (/\|/.test(text)){ tableRows.push(tableCells(text)); return; }
        flushTable();
      }
      if (/\|/.test(text) && index + 1 < lines.length
          && /^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$/.test(lines[index + 1])){
        flushParagraph(); flushList(); tableRows = [tableCells(text)]; return;
      }
      var heading = text.match(/^(#{1,4})\s+(.+)$/);
      var unordered = text.match(/^[-*+]\s+(.+)$/);
      var ordered = text.match(/^\d+[.)]\s+(.+)$/);
      if (!text){ flushParagraph(); flushList(); return; }
      if (heading){
        flushParagraph(); flushList();
        var level = Math.min(heading[1].length, 4);
        html += '<h' + level + '>' + answerInline(heading[2]) + '</h' + level + '>';
        return;
      }
      if (unordered || ordered){
        flushParagraph();
        var nextType = unordered ? 'ul' : 'ol';
        if (listType && listType !== nextType) flushList();
        listType = nextType;
        listItems.push((unordered || ordered)[1]);
        return;
      }
      flushList();
      paragraph.push(text);
    });
    flushParagraph(); flushList(); flushTable();
    if (codeLines !== null) html += '<pre><code>' + escapeHtml(codeLines.join('\n')) + '</code></pre>';
    return html;
  }

  // Mastra's native stream is SSE JSON chunks, ending with [DONE]. Keep
  // incomplete frames between reads: TCP chunks do not align with events.
  function createSseParser(onChunk){
    var buffer = '';
    return function push(text, final){
      buffer += text;
      var boundary;
      while ((boundary = /\r?\n\r?\n/.exec(buffer))){
        var frame = buffer.slice(0, boundary.index);
        buffer = buffer.slice(boundary.index + boundary[0].length);
        var data = frame.split(/\r?\n/).filter(function(line){ return line.indexOf('data:') === 0; })
          .map(function(line){ return line.slice(5).replace(/^ /, ''); }).join('\n');
        if (data && data !== '[DONE]') onChunk(JSON.parse(data));
      }
      if (final && buffer.trim()) throw new Error('Otus stream ended inside an event.');
    };
  }

  // Only this application's read-only A2UI catalog is supported. Never
  // interpret arbitrary components, actions, HTML or renderer functions.
  function a2uiSourcesHtml(messages){
    if (!Array.isArray(messages)) return '';
    return messages.slice(0, 1).map(function(message){
      var surface = message && message.createSurface;
      if (!message || message.version !== '1.0' || !surface
          || Object.keys(message).some(function(key){ return ['version', 'createSurface'].indexOf(key) < 0; })
          || Object.keys(surface).some(function(key){ return ['surfaceId', 'catalogId', 'components'].indexOf(key) < 0; })
          || typeof surface.surfaceId !== 'string' || !surface.surfaceId
          || surface.catalogId !== 'sentritec:otus-sources-v1'
          || !Array.isArray(surface.components) || !surface.components.length || surface.components.length > 40) return '';
      var nodes = Object.create(null), visited = Object.create(null), count = 0, textSize = 0;
      for (var i = 0; i < surface.components.length; i++){
        var node = surface.components[i];
        if (!node || typeof node !== 'object' || typeof node.id !== 'string' || !node.id
            || node.id.length > 120 || nodes[node.id]) return '';
        nodes[node.id] = node;
      }
      function sourceList(sources){
        if (!Array.isArray(sources) || !sources.length || sources.length > 8) throw new Error('Invalid source list.');
        var cards = sources.map(function(source){
        if (!source || typeof source.title !== 'string' || typeof source.path !== 'string'
            || typeof source.url !== 'string' || source.title.length > 300 || source.path.length > 500
            || Object.keys(source).some(function(key){ return ['title', 'path', 'url', 'startLine', 'endLine', 'excerpt'].indexOf(key) < 0; })
            || (source.excerpt !== undefined && (typeof source.excerpt !== 'string' || source.excerpt.length > 800))
            || ['startLine', 'endLine'].some(function(key){ return source[key] !== undefined && (!Number.isSafeInteger(source[key]) || source[key] < 1); })) throw new Error('Invalid source.');
        var href = source.url;
        var safe = !/[\\\x00-\x20]/.test(href) && (/^https?:\/\//i.test(href)
          || /^(?!\/\/)(?:\/|[A-Za-z0-9_-]+\/)/.test(href));
        if (safe && /^[A-Za-z0-9_-]+\//.test(href)) href = DOCS_ROOT + href;
        var title = escapeHtml(source.title);
        var label = source.path;
        if (Number.isSafeInteger(source.startLine) && source.startLine > 0){
          label += ':' + source.startLine;
          if (Number.isSafeInteger(source.endLine) && source.endLine >= source.startLine) label += '–' + source.endLine;
        }
        return '<article class="ai-source-card">'
          + (safe ? '<a class="ai-cite" href="' + escapeHtml(href) + '" target="_blank" rel="noopener noreferrer">' + title + '</a>' : title)
          + '<small>' + escapeHtml(label) + '</small>'
          + (source.excerpt ? '<p>' + escapeHtml(source.excerpt) + '</p>' : '') + '</article>';
        });
        return '<div class="ai-source-list">' + cards.join('') + '</div>';
      }
      function render(id, depth){
        var component = nodes[id];
        if (!component || visited[id] || depth > 8) throw new Error('Invalid component tree.');
        visited[id] = true; count++;
        var allowed = {Column: ['children'], Card: ['child'], Text: ['text', 'variant'], SourceList: ['sources']}[component.component];
        if (!allowed || Object.keys(component).some(function(key){ return ['id', 'component'].concat(allowed).indexOf(key) < 0; }))
          throw new Error('Unsupported component.');
        if (component.component === 'SourceList') return sourceList(component.sources);
        if (component.component === 'Column'){
          if (!Array.isArray(component.children) || !component.children.length || component.children.length > 12
              || component.children.some(function(child){ return typeof child !== 'string'; })) throw new Error('Invalid column.');
          return '<div class="ai-ui-column">' + component.children.map(function(child){ return render(child, depth + 1); }).join('') + '</div>';
        }
        if (component.component === 'Card'){
          if (typeof component.child !== 'string') throw new Error('Invalid card.');
          return '<section class="ai-source-card ai-ui-card">' + render(component.child, depth + 1) + '</section>';
        }
        if (typeof component.text !== 'string' || !component.text || component.text.length > 4000
            || (component.variant !== undefined && ['h2', 'h3', 'body'].indexOf(component.variant) < 0)) throw new Error('Invalid text.');
        textSize += component.text.length;
        if (textSize > 24000) throw new Error('Layout text exceeds its limit.');
        if (component.variant === 'h2' || component.variant === 'h3')
          return '<' + component.variant + '>' + escapeHtml(component.text) + '</' + component.variant + '>';
        return '<div class="ai-ui-text">' + answerHtml(component.text) + '</div>';
      }
      try {
        var html = render('root', 0);
        return count === surface.components.length ? html : '';
      } catch (error) { return ''; }
    }).join('');
  }

  var fallbackSurfaceNumber = 0;
  function textAnswerUiHtml(text){
    var html = '';
    // Each local surface stays within the trusted renderer's limits while
    // preserving long answers in full, including plain-text-only replies.
    for (var start = 0; start < text.length; ){
      var end = Math.min(start + 4000, text.length);
      if (end < text.length && /[\uD800-\uDBFF]/.test(text.charAt(end - 1))) end--;
      html += a2uiSourcesHtml([{version: '1.0', createSurface: {
        surfaceId: 'otus-local-' + ++fallbackSurfaceNumber,
        catalogId: 'sentritec:otus-sources-v1',
        components: [
          {id: 'root', component: 'Card', child: 'body'},
          {id: 'body', component: 'Text', variant: 'body', text: text.slice(start, end)}
        ]
      }}]);
      start = end;
    }
    return html;
  }

  function restoreAnswerUi(bubble){
    var ui = bubble.querySelector('.ai-answer-ui');
    if (ui && ui.querySelector('.ai-ui-column,.ai-ui-card,.ai-source-list,.ai-ui-text')) return;
    var legacy = bubble.querySelector('.ai-answer');
    if (!legacy && ui) return;
    var text = document.createElement('div');
    text.innerHTML = (legacy || bubble).innerHTML.replace(/<br\s*\/?\s*>|<\/(?:p|div|li|tr|h[1-6]|pre)>/gi, '\n');
    text.querySelectorAll('a[href]').forEach(function(link){
      link.replaceWith(document.createTextNode('[' + link.textContent + '](' + link.getAttribute('href') + ')'));
    });
    var rendered = textAnswerUiHtml(text.textContent || '');
    if (!rendered) return;
    if (!ui){
      ui = document.createElement('div'); ui.className = 'ai-answer-ui';
      if (!legacy) bubble.innerHTML = '';
      bubble.appendChild(ui);
    }
    ui.innerHTML = rendered;
  }

  // Where the agent lives. A page can set window.OTUS_API_BASE_URL before
  // this script runs; otherwise a local or file:// page uses the Mastra dev
  // server, and a deployed page uses its own origin.
  var apiBase = window.OTUS_API_BASE_URL;
  if (!apiBase) {
    apiBase = (location.protocol === 'file:'
               || /^(localhost|127\.0\.0\.1)$/.test(location.hostname))
      ? 'http://localhost:4111'
      : location.origin;
  }
  apiBase = String(apiBase).replace(/\/+$/, '');

  function makeId(){
    return (window.crypto && crypto.randomUUID) ? crypto.randomUUID()
      : (Date.now().toString(36) + Math.random().toString(36).slice(2));
  }
  // One resource per browser, so the agent's memory knows a returning reader.
  var resourceId = (function(){
    try {
      var v = localStorage.getItem('otus.resource');
      if (!v){ v = makeId(); localStorage.setItem('otus.resource', v); }
      return v;
    } catch (e) { return makeId(); }
  })();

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


  function down(){ log.scrollTop = log.scrollHeight; }

  // Otus's opening line, the same wording as the bubble outside the panel.
  // It is placed directly rather than typed, so the panel has content the
  // moment it opens.
  function greetBubble(){
    var t = document.createElement('div');
    t.className = 'ai-turn bot';
    t.innerHTML = '<div class="ai-bubble"><div class="ai-answer-ui">'
      + textAnswerUiHtml('Hi there! I’m Otus, your TimeTec AI assistant. Tell me what you’d like to know, and I’ll do my best to guide you.')
      + '</div>'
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



  // ---------------- the session ----------------
  // Closing the panel or leaving the page does not throw the conversation
  // away. Every turn is written to localStorage with the time it landed, so
  // returning to the page can offer to carry on rather than starting over.
  //
  // Two thresholds, read on open:
  //   under SOFT_MS   - restore and carry on, no prompt
  //   SOFT_MS..STALE  - restore dimmed, then ask continue or start new
  //   over STALE_MS   - archive it and greet as a first visit
  // Earlier conversations remain in History, including after New chat.
  var SOFT_MS  = 10 * 60 * 1000;             // 10 minutes
  var STALE_MS = 12 * 60 * 60 * 1000;        // 12 hours
  // Keep the legacy per-page active session and an origin-wide archive, so
  // old page sessions migrate without changing their agent thread IDs.
  var SKEY = 'srs.ai.session:' + (location.pathname || '/');
  var HISTORY_KEY = 'otus.conversations.v1';
  var conversations = [];
  var historyPanel = document.getElementById('ai-history');
  var historyButton = document.getElementById('ai-history-button');
  var historyList = document.getElementById('ai-history-list');
  var historyWarning = document.getElementById('ai-history-warning');

  var paused = false;                        // past the soft timeout
  var softTimer = null;

  // {turns:[{role,html,ts}], last:ms, thread:id}. The thread is the agent's
  // memory of this conversation; a new chat starts a new one.
  var session = {turns: [], last: 0, thread: makeId()};

  function storageWarning(){
    historyWarning.hidden = false;
    historyWarning.textContent = 'Conversation history could not be saved in this browser. Your chats remain available here until you reload or leave this page. Browser storage may be full or disabled.';
  }

  function validSession(value){
    return value && Array.isArray(value.turns) && value.turns.every(function(turn){
      return turn && (turn.role === 'me' || turn.role === 'bot') && typeof turn.html === 'string'
        && typeof turn.ts === 'number' && Number.isFinite(turn.ts);
    });
  }

  function rememberConversation(value){
    if (!validSession(value) || !value.turns.length) return;
    var copy = {thread: value.thread || makeId(), last: value.last || 0, turns: value.turns.slice()};
    var index = conversations.findIndex(function(chat){ return chat.thread === copy.thread; });
    if (index < 0) conversations.push(copy);
    else {
      var saved = conversations[index];
      var turns = new Map();
      saved.turns.concat(copy.turns).forEach(function(turn){
        var key = turn.id ? 'id:' + turn.id : JSON.stringify([turn.role, turn.ts, turn.html]);
        turns.set(key, turn);
      });
      conversations[index] = {thread: copy.thread, last: Math.max(saved.last, copy.last),
        turns: Array.from(turns.values()).sort(function(a, b){ return a.ts - b.ts; })};
    }
  }

  function mergeSavedHistory(){
    var saved = JSON.parse(localStorage.getItem(HISTORY_KEY) || '[]');
    if (Array.isArray(saved)) saved.forEach(rememberConversation);
  }

  function loadSession(){
    try { mergeSavedHistory(); } catch (e) { storageWarning(); }
    try {
      for (var i = 0; i < localStorage.length; i++){
        var key = localStorage.key(i);
        if (key && key.indexOf('srs.ai.session:') === 0){
          try { rememberConversation(JSON.parse(localStorage.getItem(key))); } catch (e) { storageWarning(); }
        }
      }
      var raw = localStorage.getItem(SKEY);
      var value = raw && JSON.parse(raw);
      if (validSession(value)){
        var saved = conversations.find(function(chat){ return chat.thread === value.thread; });
        var current = saved || value;
        session = {turns: current.turns.slice(), last: current.last || 0, thread: current.thread || makeId()};
      }
      rememberConversation(session);
      localStorage.setItem(HISTORY_KEY, JSON.stringify(conversations));
    } catch (e) { storageWarning(); }
  }

  function saveSession(){
    try { mergeSavedHistory(); } catch (e) { storageWarning(); }
    rememberConversation(session);
    var saved = conversations.find(function(chat){ return chat.thread === session.thread; });
    if (saved) session = {thread: saved.thread, last: saved.last, turns: saved.turns.slice()};
    try {
      localStorage.setItem(HISTORY_KEY, JSON.stringify(conversations));
      localStorage.setItem(SKEY, JSON.stringify(session));
      historyWarning.hidden = true;
    } catch (e) { storageWarning(); }
  }

  function clearSession(){
    saveSession();
    session = {turns: [], last: 0, thread: makeId()};
    paused = false;
    if (softTimer){ clearTimeout(softTimer); softTimer = null; }
    saveSession();
  }

  // Keep each user turn and each finished or interrupted assistant response.
  function record(role, html){
    session.turns.push({id: makeId(), role: role, html: html, ts: Date.now()});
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

  function showHistory(on){
    historyPanel.hidden = !on;
    log.hidden = on;
    form.hidden = on;
    historyButton.setAttribute('aria-expanded', String(on));
    if (!on) return;
    saveSession();
    historyList.innerHTML = '';
    if (!conversations.length){
      var empty = document.createElement('p'); empty.textContent = 'Your conversations will appear here after you send a message.';
      historyList.appendChild(empty);
    }
    conversations.slice().sort(function(a, b){ return b.last - a.last; }).forEach(function(chat){
      var button = document.createElement('button');
      button.type = 'button'; button.className = 'ai-history-item';
      button.setAttribute('aria-current', String(chat.thread === session.thread));
      var first = chat.turns.find(function(turn){ return turn.role === 'me'; });
      var title = first ? first.html.replace(/<[^>]*>/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&') : 'Conversation';
      button.textContent = title.slice(0, 140);
      var date = document.createElement('small');
      date.textContent = new Date(chat.last).toLocaleString() + ' · ' + chat.turns.length + ' messages';
      button.appendChild(date);
      button.addEventListener('click', function(){ openConversation(chat.thread); });
      historyList.appendChild(button);
    });
    var firstButton = historyList.querySelector('button');
    if (firstButton) firstButton.focus();
    else document.getElementById('ai-history-back').focus();
  }

  function stopRequest(){
    if (!activeRequest) return;
    if (activeRequest.preserve) activeRequest.preserve();
    activeRequest.abort(); activeRequest = null;
    thinking(false); busy = false; send.disabled = false;
  }

  window.addEventListener('pagehide', stopRequest);

  function openConversation(thread){
    stopRequest();
    saveSession();
    var saved = conversations.find(function(chat){ return chat.thread === thread; });
    if (!saved) return;
    session = {thread: saved.thread, last: saved.last, turns: saved.turns.slice()};
    if (softTimer){ clearTimeout(softTimer); softTimer = null; }
    paused = false;
    log.innerHTML = ''; restoreTurns(false); showHistory(false);
    input.value = ''; input.style.height = 'auto';
    touch(); input.focus();
  }

  historyButton.addEventListener('click', function(){ showHistory(historyPanel.hidden); });
  document.getElementById('ai-history-back').addEventListener('click', function(){ showHistory(false); input.focus(); });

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
      if (k.role === 'bot') restoreAnswerUi(t.querySelector('.ai-bubble'));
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

  // The welcome back, offered when the user returns to a paused
  // conversation: carry on, or start something new.
  function askResume(){
    chipTurn('<p>Welcome back! Your earlier questions are still here. '
           + 'Would you like to carry on, or start something new?</p>', [
      {label: 'Continue',
       go: function(){
         unStale();
         touch();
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
    if (gap > STALE_MS){ reset(); return; }        // reset() archives the session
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
    // Seed a short conversation, for when there is nothing to come back to.
    seed: function(){
      var now = Date.now();
      session.turns = [
        {role: 'me',  html: 'why was Ali Rahman denied at the Finance door?',
         ts: now - 120000},
        {role: 'bot', html: '<p>Work down the chain &mdash; the first broken'
                          + ' link is the answer.</p>', ts: now - 118000}
      ];
      session.thread = makeId();   // seeded turns are not in any agent thread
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
              paused: paused, onOpen: next};
    }
  };

  var busy = false;
  var activeRequest = null;       // the reply in flight, so New chat can drop it

  function thinking(on){
    fab.classList.toggle('ai-thinking', on);
    document.body.classList.toggle('ai-thinking', on);
  }

  function ask(text){
    var q = (text || '').trim();
    if (!q || busy) return;
    busy = true; send.disabled = true;
    unStale();                  // typing resumes the conversation
    me(q);
    input.value = ''; input.style.height = 'auto';
    var turn = document.createElement('div');
    turn.className = 'ai-turn bot';
    turn.innerHTML = '<div class="ai-bubble"><div class="ai-tools" hidden></div>'
      + '<div class="ai-answer-ui"></div><div class="ai-answer" hidden></div><p class="ai-stream-status" role="status">Preparing answer…</p></div>';
    log.appendChild(turn); down();
    var bubble = turn.querySelector('.ai-bubble');
    var tools = turn.querySelector('.ai-tools');
    var answer = turn.querySelector('.ai-answer');
    var answerUi = turn.querySelector('.ai-answer-ui');
    var status = turn.querySelector('.ai-stream-status');
    var calls = Object.create(null);
    var reply = '', finished = false, finishReason = '', recorded = false, hasAnswerUi = false;
    fab.classList.remove('ai-asking');
    document.body.classList.remove('ai-asking');
    thinking(true);

    var controller = new AbortController();
    activeRequest = controller;
    function settle(){
      answer.innerHTML = answerHtml(reply);
      if (!hasAnswerUi) answerUi.innerHTML = textAnswerUiHtml(reply);
      thinking(false);
      busy = false; send.disabled = false; input.focus();
    }
    function recordReply(){
      if (recorded) return;
      recorded = true;
      record('bot', bubble.innerHTML);
    }
    controller.preserve = function(){
      if (recorded) return;
      interruptTools(); settle();
      status.textContent = 'Response stopped when you switched conversations.';
      recordReply();
    };
    function detail(value){
      var text = typeof value === 'string' ? value : JSON.stringify(value, null, 2);
      text = text || '';
      return text.length > 6000 ? text.slice(0, 6000) + '\n… preview truncated' : text;
    }
    function updateTool(payload, state){
      var id = payload.toolCallId;
      if (!id) return;
      var call = calls[id];
      if (!call){
        var card = document.createElement('details'); card.className = 'ai-tool';
        var summary = document.createElement('summary');
        var sources = document.createElement('div');
        var raw = document.createElement('details');
        var rawLabel = document.createElement('summary'); rawLabel.textContent = 'Raw input and result';
        var body = document.createElement('pre'); raw.appendChild(rawLabel); raw.appendChild(body);
        card.appendChild(summary); card.appendChild(sources); card.appendChild(raw); tools.appendChild(card);
        call = calls[id] = {card: card, summary: summary, sources: sources, body: body, name: payload.toolName || 'Tool', args: payload.args};
      }
      if (payload.args !== undefined) call.args = payload.args;
      call.card.dataset.state = state;
      var args = call.args || {};
      var target = args.query || args.path || args.pattern || '';
      call.summary.textContent = (state === 'running' ? 'Running' : state === 'completed' ? 'Completed' : state === 'failed' ? 'Failed' : 'Interrupted')
        + ' · ' + call.name + (target ? ' · ' + String(target).slice(0, 160) : '');
      call.body.textContent = 'Input\n' + detail(call.args)
        + (payload.result !== undefined ? '\n\nResult\n' + detail(payload.result) : '')
        + (state === 'failed' ? '\n\nThe tool reported an error.' : '');
      if (state === 'completed' && payload.result && typeof payload.result === 'object'){
        var rendered = a2uiSourcesHtml(payload.result.a2ui);
        if (call.name === 'render_answer_ui') {
          if (rendered){ answerUi.innerHTML = rendered; hasAnswerUi = true; }
          else {
            call.card.dataset.state = 'failed';
            call.summary.textContent = 'Failed · render_answer_ui · Unsupported answer layout';
          }
        }
        else {
          call.sources.innerHTML = rendered;
          if (rendered) call.card.open = true;
        }
      }
      status.textContent = 'Preparing answer…';
      down();
    }
    function interruptTools(){
      Object.keys(calls).forEach(function(id){
        if (calls[id].card.dataset.state === 'running') updateTool({toolCallId: id}, 'interrupted');
      });
    }
    function consume(chunk){
      if (controller.signal.aborted) return;
      if (finished && chunk.type !== 'error' && chunk.type !== 'abort') return;
      var payload = chunk.payload || {};
      if (chunk.type === 'text-delta'){
        reply += typeof payload.text === 'string' ? payload.text : '';
        status.textContent = 'Writing answer…';
      } else if (chunk.type === 'tool-call') updateTool(payload, 'running');
      else if (chunk.type === 'tool-result') updateTool(payload, payload.isError ? 'failed' : 'completed');
      else if (chunk.type === 'tool-error' || chunk.type === 'tool-output-denied') updateTool(payload, 'failed');
      else if (chunk.type === 'error' || chunk.type === 'abort') throw new Error('Otus could not finish this response.');
      else if (chunk.type === 'finish'){
        finished = true;
        finishReason = payload.stepResult && payload.stepResult.reason || '';
      }
    }
    fetch(apiBase + '/api/agents/otus/stream', {
      method: 'POST',
      headers: { 'content-type': 'application/json', 'accept': 'text/event-stream' },
      signal: controller.signal,
      body: JSON.stringify({
        messages: [{ role: 'user', content: q }],
        memory: { resource: resourceId, thread: { id: session.thread } }
      })
    })
    .then(async function(response){
      if (!response.ok) throw new Error('Otus request failed with HTTP ' + response.status);
      if (!response.body || !/text\/event-stream/i.test(response.headers.get('content-type') || ''))
        throw new Error('The Otus endpoint did not return an event stream.');
      var reader = response.body.getReader();
      var decoder = new TextDecoder();
      var push = createSseParser(consume);
      try {
        while (true){
          var part = await reader.read();
          if (part.done){ push(decoder.decode(), true); break; }
          push(decoder.decode(part.value, {stream: true}), false);
        }
      } catch (error){
        await reader.cancel().catch(function(){});
        throw error;
      } finally { reader.releaseLock(); }
      if (controller.signal.aborted) return;
      if (!finished || (!reply.trim() && !hasAnswerUi)) throw new Error('Otus stream ended before an answer was completed.');
      interruptTools();
      settle();
      if (finishReason === 'length' || finishReason === 'tool-calls'){
        status.textContent = 'This response reached its limit. Ask Otus to continue for the remaining detail.';
      } else if (finishReason !== 'stop'){
        status.textContent = 'This response could not be completed. You can retry your question.';
      } else status.remove();
      turn.insertAdjacentHTML('beforeend', stamp(true));
      recordReply(); down();
    })
    .catch(function(error){
      if (controller.signal.aborted) return;
      console.error('Otus request failed:', error);
      interruptTools();
      settle();
      // The puzzled owl, and a plain apology rather than a made-up answer.
      fab.classList.add('ai-asking'); document.body.classList.add('ai-asking');
      status.textContent = reply || hasAnswerUi ? 'The connection ended before this answer was complete. You can retry your question.'
        : 'I couldn’t complete this request. Please try again in a moment.';
      recordReply(); down();
    })
    .finally(function(){
      if (activeRequest === controller) activeRequest = null;
    });
  }


  // The panel opens straight onto Otus's greeting — the same words the
  // bubble outside the panel uses, so the two read as one voice.
  function reset(){
    stopRequest();
    clearSession();               // archives this chat and starts a new thread
    showHistory(false);
    fab.classList.remove('ai-thinking', 'ai-asking');
    document.body.classList.remove('ai-thinking', 'ai-asking');
    log.innerHTML = '';
    greetBubble();
    input.value = ''; input.style.height = 'auto';
    busy = false; send.disabled = false;
  }

  // Maximize — dock the panel as a full-height right rail, document shifted left.
  // The bubble is fixed to the bottom-right corner on every page, so there is
  // no position to track: the panel and the greeting take their place from the
  // same corner in CSS.

  // The greeting shows until the reader first dismisses it. The dismissal is
  // remembered in this browser, so no page shows the greeting again.
  var GREET_KEY = 'otus.greetDismissed';
  function dismissGreet(){
    if (!greet || greet.classList.contains('ai-gone')) return;
    greet.classList.add('ai-gone');
    try { localStorage.setItem(GREET_KEY, '1'); } catch (e) {}
    if (idleTimer){ clearTimeout(idleTimer); idleTimer = null; }
    fab.classList.add('ai-idle');                 // free to idle now
  }
  try { if (greet && localStorage.getItem(GREET_KEY) === '1') greet.classList.add('ai-gone'); } catch (e) {}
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
