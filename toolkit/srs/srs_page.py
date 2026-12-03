# SRS page shell and page builder, shared by every draft SRS.
#
# Not imported: srs_engine.build(globals()) runs this file inside a
# generator's namespace, after its DOCUMENT CONTENT block. Every name the
# content defines (MODULE, FRS, UI, RULES, ...) is available here, and
# __file__ is the generator's. Change the look here once, never in a
# generator, then re-run every draft generator.
import os as _os, sys as _sys

# Edit the document content above, not this.
SHELL_HEAD = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{DOC_TITLE_PLAIN}</title></head><body>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<style>
:root{--ground:#FFFFFF;--surface:#FFFFFF;--sunk:#F1EFEB;--ink:#191919;--ink-soft:#3E3E3C;--muted:#6E6B66;--rule:#E3E0D9;--rule-strong:#CFCBC2;--surface-sunk:#F1EFEB;--chrome:#454B6B;--chrome-soft:#8389B5;--blocker:#ED5145;--blocker-ink:#A32A20;--conflict:#F28F3B;--conflict-ink:#96540F;--ok:#059669;--ok-ink:#046B4C;--shadow:0 1px 2px rgba(25,25,25,.05),0 8px 24px -16px rgba(25,25,25,.28)}
*{box-sizing:border-box}
*{scrollbar-width:thin;scrollbar-color:rgba(0,0,0,.25) transparent}
*::-webkit-scrollbar{width:6px;height:6px}
*::-webkit-scrollbar-track{background:transparent}
*::-webkit-scrollbar-thumb{background:rgba(0,0,0,.18);border-radius:3px}
*::-webkit-scrollbar-thumb:hover{background:rgba(0,0,0,.35)}
body{margin:0;background:#F9F9F9;color:var(--ink);font-family:"IBM Plex Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:15px;line-height:1.6;-webkit-font-smoothing:antialiased}
.wrap{max-width:794px;margin:28px auto 56px;padding:0;display:flex;flex-direction:column;gap:24px}
h1,h2,h3{font-family:Archivo,"IBM Plex Sans",sans-serif;text-wrap:balance;margin:0}
h1{font-size:clamp(22px,2.6vw,28px);font-weight:700;letter-spacing:-.022em;line-height:1.05}
h2{font-size:21px;font-weight:650;letter-spacing:-.012em}
p{margin:0}
code,.ref{font-family:"IBM Plex Mono",ui-monospace,monospace;font-size:12px}
code{background:#EDEEF4;color:var(--chrome);padding:0 4px;border-radius:3px}
.ref{color:var(--chrome);background:#EDEEF4;padding:1px 5px;border-radius:3px;white-space:nowrap;font-size:11.5px}
.eyebrow{font-family:"IBM Plex Mono",monospace;font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.masthead{padding:76px 56px 56px}
.masthead,section.sec{background:var(--surface);border:1px solid var(--rule);border-radius:6px;box-shadow:var(--shadow);min-height:1123px}
.wrap{counter-reset:sheet}
.masthead,section.sec{position:relative;counter-increment:sheet}
.masthead::after,section.sec::after{content:"Page " counter(sheet);position:absolute;top:26px;right:32px;font-family:"IBM Plex Mono",monospace;font-size:11px;color:var(--muted)}
.masthead::before,section.sec::before{content:"Confidential";position:absolute;top:26px;left:32px;font-family:"IBM Plex Mono",monospace;font-size:11px;letter-spacing:.08em;color:var(--muted)}
.masthead .eyebrow{display:flex;flex-wrap:wrap;gap:10px 18px;margin-bottom:22px}
.dot{width:5px;height:5px;border-radius:50%;background:var(--blocker);display:inline-block;margin-right:7px;vertical-align:middle}
.lede{margin-top:20px;max-width:66ch;font-size:18px;line-height:1.58;color:var(--ink-soft)}
.lede b{font-weight:600;color:var(--ink);box-shadow:inset 0 -.42em 0 rgba(242,143,59,.26)}
.gloss-fab{position:fixed;top:18px;right:18px;z-index:60;display:flex;flex-direction:column;align-items:flex-end;gap:8px}
.gloss-btn{display:inline-flex;align-items:center;gap:7px;padding:9px 14px 9px 11px;border:1px solid var(--rule-strong);border-radius:999px;background:var(--surface);color:var(--ink);font:inherit;font-size:13px;font-weight:600;font-family:Archivo,"IBM Plex Sans",sans-serif;cursor:pointer;box-shadow:var(--shadow);transition:border-color .15s,transform .15s,background .15s,color .15s}
.gloss-btn:hover{border-color:var(--chrome-soft);transform:translateY(-1px)}
.gloss-btn:focus-visible{outline:2px solid var(--chrome);outline-offset:2px}
.gloss-btn svg{width:21px;height:21px;flex:none;color:var(--chrome);transition:color .15s}
.gloss-btn[aria-expanded=true]{background:var(--chrome);color:#fff;border-color:var(--chrome)}
.gloss-btn[aria-expanded=true] svg{color:#fff}
.gloss-panel{width:min(380px,calc(100vw - 36px));max-height:min(70vh,560px);overflow:auto;padding:16px 18px;background:var(--surface);border:1px solid var(--rule-strong);border-radius:12px;box-shadow:0 2px 6px rgba(25,25,25,.06),0 18px 44px -18px rgba(25,25,25,.4);animation:glossIn .18s cubic-bezier(.2,.7,.3,1) both}
@keyframes glossIn{from{opacity:0;transform:translateY(-6px) scale(.985)}to{opacity:1;transform:none}}
.gloss-panel>b{font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);font-weight:600}
.gloss-search{position:sticky;top:-16px;margin:12px -2px 0;padding:4px 2px 6px;background:var(--surface);display:flex;align-items:center}
.gloss-search svg{position:absolute;left:12px;width:15px;height:15px;fill:none;stroke:var(--muted);stroke-width:2;stroke-linecap:round}
.gloss-search input{width:100%;padding:8px 10px 8px 32px;border:1px solid var(--rule-strong);border-radius:18px;font:inherit;font-size:13.5px;color:var(--ink);background:var(--ground);transition:border-color .15s,box-shadow .15s}
.gloss-search input:focus{outline:none;border-color:var(--chrome-soft);box-shadow:0 0 0 3px #EDEEF4;background:var(--surface)}
/* The native search clear control renders as a bare square in some
   browsers — replace it with a proper x drawn as a mask. */
.gloss-search input::-webkit-search-cancel-button{-webkit-appearance:none;appearance:none;height:14px;width:14px;cursor:pointer;background-color:var(--muted);-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.4' stroke-linecap='round'%3E%3Cpath d='M6 6l12 12M18 6L6 18'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.4' stroke-linecap='round'%3E%3Cpath d='M6 6l12 12M18 6L6 18'/%3E%3C/svg%3E") center/contain no-repeat}
.gloss-search input::-webkit-search-cancel-button:hover{background-color:var(--ink)}
.gloss-panel dt[hidden],.gloss-panel dd[hidden]{display:none}
.gloss-empty{margin:12px 0 2px;font-size:13px;color:var(--muted)}
.gloss-panel dl{margin:8px 0 0;display:grid;grid-template-columns:auto 1fr;gap:16px 18px;font-size:13.2px;line-height:1.55}
.gloss-panel dt{font-weight:600;color:var(--ink);white-space:nowrap}
.gloss-panel dd{margin:0;color:var(--muted)}
@media (max-width:620px){.gloss-fab{top:12px;right:12px}.gloss-btn span{display:none}.gloss-btn{padding:10px;gap:0}.gloss-panel dl{grid-template-columns:1fr;gap:3px}.gloss-panel dd{margin-bottom:13px}}
@media print{.gloss-fab{display:none}}
.legend{margin-top:28px;display:flex;flex-wrap:wrap;gap:10px 22px;align-items:center;font-size:12.5px;color:var(--ink-soft)}
.legend span{display:inline-flex;align-items:center;gap:8px}
.sw{width:26px;height:16px;border-radius:4px;border:1.3px solid;display:inline-block}
.sw.step{background:#fff;border-color:#191919}.sw.system{background:#F1EFEB;border-color:#8389B5}
.sw.decision{background:#fff;border-color:#454B6B;border-radius:8px}.sw.ok{background:#E8F5F0;border-color:#059669}
.sw.mock{background:#FDF2E6;border-color:#F28F3B;border-style:dashed}.sw.dead{background:#FDEDEB;border-color:#ED5145;border-style:dashed}
.sw.ghost{background:#fff;border-color:#CFCBC2;border-style:dotted}.sw.alt{background:#FDF2E6;border-color:#F28F3B;border-style:dashed}.sw.stop{background:#FDEDEB;border-color:#ED5145}.sw.email{background:#EEF1F8;border-color:#616794}
.assume{margin-top:56px;padding:22px 24px;background:var(--surface);border:1px solid var(--rule);border-radius:12px}.assume h2{font-size:17px;margin-bottom:10px}.assume ul{margin:0;padding-left:18px;color:var(--ink-soft);font-size:13.8px;line-height:1.6}.assume li+li{margin-top:4px}
.toc{margin-top:34px}
.toc .toc-title{font-family:Archivo,"IBM Plex Sans",sans-serif;font-size:17px;font-weight:700;margin-bottom:12px}
.toc a{display:flex;align-items:baseline;gap:10px;padding:5px 0;text-decoration:none;color:var(--ink);font-size:14.5px;line-height:1.5;transition:color .15s}
.toc a::after{content:"";flex:1;margin-left:10px;border-bottom:1.5px dotted var(--rule-strong);transform:translateY(-3px)}
.toc a:hover{color:var(--chrome);text-shadow:0 0 .6px currentColor,0 0 .6px currentColor}
.toc a:hover::after{border-bottom-color:var(--chrome-soft)}
.toc a:focus-visible{outline:2px solid var(--chrome);outline-offset:2px}
.toc a.sub{padding-left:26px}
.toc a.sub2{padding-left:52px}
.toc a.sub2 .k{min-width:52px}
.toc .k{font-family:"IBM Plex Mono",monospace;font-size:12.5px;color:var(--chrome);min-width:32px}
figure{margin:0;padding-top:56px;animation:rise .5s cubic-bezier(.2,.7,.3,1) both}
.fig-head{display:flex;gap:14px;align-items:baseline;flex-wrap:wrap}
.fig-num{font-family:"IBM Plex Mono",monospace;font-size:12px;color:var(--chrome-soft);border:1px solid var(--rule-strong);border-radius:4px;padding:2px 7px}
.who{font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--chrome);background:#EDEEF4;border-radius:3px;padding:2px 7px;font-weight:500}
.claim{margin-top:10px;max-width:70ch;color:var(--muted);font-size:14.5px}
.canvas{margin-top:18px;background:var(--surface);border:1px solid var(--rule);border-radius:12px;box-shadow:var(--shadow);overflow-x:auto;padding:6px}
/* Legend + flow diagram share one card. */
.flow-card{margin-top:14px;background:var(--surface);border:1px solid var(--rule);border-radius:12px;box-shadow:var(--shadow);overflow:hidden}
.flow-card .legend{margin:0;padding:8px 14px;border-top:1px solid var(--rule);font-size:11px;gap:6px 14px}
.flow-card .legend .sw{width:19px;height:12px;border-radius:3px}
.flow-card .legend .sw.decision{border-radius:999px}
.flow-card .canvas{margin:0;border:0;border-radius:0;box-shadow:none}
/* Canvas scrollbar appears only while hovering the diagram. */
.canvas{scrollbar-color:transparent transparent}
.canvas:hover{scrollbar-color:rgba(0,0,0,.25) transparent}
.canvas::-webkit-scrollbar-thumb{background:transparent}
.canvas:hover::-webkit-scrollbar-thumb{background:rgba(0,0,0,.18)}
.canvas:hover::-webkit-scrollbar-thumb:hover{background:rgba(0,0,0,.35)}
.canvas svg{display:block;min-width:900px;width:100%;height:auto}
figcaption{margin-top:18px;overflow-x:auto}
table.spec{width:100%;border-collapse:collapse;font-size:13.3px;line-height:1.5;background:var(--surface);border:1px solid var(--rule-strong)}
table.spec>thead th{background:var(--chrome);color:#fff;text-align:left;padding:9px 12px;font-family:Archivo,sans-serif;font-weight:600;font-size:13px;letter-spacing:.01em;border:1px solid var(--chrome)}
table.spec>tbody>tr>th{width:190px;text-align:left;vertical-align:top;padding:11px 12px;background:var(--surface-sunk,#F1EFEB);border:1px solid var(--rule-strong);font-family:Archivo,sans-serif;font-weight:600;font-size:13.5px;color:var(--ink)}
table.spec>tbody>tr>td{vertical-align:top;padding:10px 12px;border:1px solid var(--rule-strong);color:var(--ink-soft)}
table.spec ul,table.spec ol{margin:0;padding-left:18px}
table.spec li+li{margin-top:4px}
table.sub{width:100%;border-collapse:collapse;font-size:13px}
table.sub th{text-align:left;font-weight:600;color:var(--ink);background:#F7F6F3;padding:6px 10px;border:1px solid var(--rule)}
table.sub td{vertical-align:top;padding:6px 10px;border:1px solid var(--rule);color:var(--ink-soft)}
table.sub td:first-child{width:30%;font-weight:600;color:var(--ink)}table.sub tr.cont td:first-child{width:auto;font-weight:400;color:var(--ink-soft)}table.sub td a,table.spec td a,figcaption a{color:var(--chrome);font-weight:500;text-decoration:underline;text-underline-offset:2px}table.sub td a:hover,table.spec td a:hover{color:var(--chrome-soft)}figure[id^="fig-"],span[id^="br-"],h4[id^="fr-"],h4[id^="ent-"],h3[id]{scroll-margin-top:64px}
table.sub td p{margin:0 0 6px}
.cell-note{display:block;margin-top:7px;padding:6px 10px;background:#F7F6F3;border-left:2px solid var(--chrome-soft);border-radius:0 4px 4px 0;color:var(--muted);font-size:12.4px;line-height:1.5}
.cell-note b{font-weight:600;color:var(--ink-soft)}
.col-list{margin:7px 0 2px;padding-left:20px}
.col-list li{margin-bottom:5px}
.col-list li::marker{color:var(--chrome-soft);font-weight:600}
.state-list{margin:5px 0 2px;padding-left:18px;list-style:disc}
blockquote.dev-note,blockquote.reader-note{margin:6px 0 2px;padding:6px 12px;border-left:3px solid var(--chrome-soft);background:var(--sunk);color:var(--ink-soft);font-size:12.5px;border-radius:0 4px 4px 0}
.state-list li{margin-bottom:2px}
table.sub td p.note{margin:6px 0 0;font-size:12.3px;color:var(--muted)}
table.sub td ul{margin:0;padding-left:16px}
table.sub td li+li{margin-top:3px}
table.mini{width:100%;border-collapse:collapse;font-size:12.6px;margin:2px 0}
table.mini th{text-align:left;font-weight:600;color:var(--muted);background:#FAF9F7;padding:4px 8px;border:1px solid var(--rule)}
table.mini td{padding:4px 8px;border:1px solid var(--rule);vertical-align:top;color:var(--ink-soft)}
table.mini td:first-child{width:44%;font-weight:500;color:var(--ink)}
.lu{display:inline-flex;align-items:center;gap:7px;font-size:13px;color:#67718a;background:#fff;border:1px solid var(--rule);border-radius:999px;padding:3px 11px;white-space:nowrap}
.lu.amber{color:#96540F;background:#FDF2E6;border-color:#F5C58F}
.lu.red{color:#A32A20;background:#FDEDEB;border-color:#F3A79F}
.lu-spin{width:11px;height:11px;border:2px solid #CFCBC2;border-top-color:#454B6B;border-radius:50%;animation:spin .8s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
table.states td:first-child{width:16%}table.states td:nth-child(2){width:34%}
.ui-label{margin-top:18px;font-family:"IBM Plex Mono",monospace;font-size:11.5px;letter-spacing:.14em;color:var(--muted)}
.shots{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:8px}
figure.shot{margin:0;animation:none;padding:0}
figure.shot.wide{grid-column:1/-1}
.sec>figure.shot{margin-top:16px}
figure.shot img{display:block;width:100%;height:auto;border:1px solid var(--rule);border-radius:10px;box-shadow:var(--shadow);background:#fff;transition:transform .2s}figure.shot.modal img{width:auto;max-width:min(100%,400px);margin:0 auto}
figure.shot a:hover img{transform:translateY(-2px)}
figure.shot figcaption{margin-top:7px;font-size:12.8px;color:var(--muted)}
figure.shot figcaption b{color:var(--ink-soft)}
@media (max-width:760px){.shots{grid-template-columns:1fr}}
table.spec li ol{margin:6px 0 2px;padding-left:20px}
table.spec li ol li{margin-top:4px}
@media (max-width:820px){table.spec>tbody>tr>th{width:120px}}
footer{margin-top:64px;padding-top:22px;border-top:1px solid var(--rule);font-size:12.5px;color:var(--muted);max-width:74ch}
@keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@media (max-width:760px){.wrap{margin:0;gap:0}.masthead,section.sec{border:0;border-radius:0;box-shadow:none;min-height:0;padding:24px 16px 48px}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}

.sw.stop{border-style:solid}
.doc-code{font-family:"IBM Plex Mono",monospace;font-size:12.5px;color:var(--chrome);margin-bottom:10px}
.doc-kind{margin-top:10px;font-size:17px;color:var(--muted);font-weight:500}
.meta{margin-top:24px;display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));border:1px solid var(--rule);border-radius:10px;background:var(--surface);overflow:hidden}
.masthead h1{text-align:center;white-space:nowrap;font-size:22.5px}
/* figures, screenshots and their captions sit centred on the sheet */
.fig figcaption,figure.shot figcaption{text-align:center}
.shots{justify-items:center}
.shots>.shot:not(.wide):only-child,.shots>.shot:not(.wide):last-child:nth-child(odd){grid-column:1/-1;justify-self:center;width:100%;max-width:min(100%,560px)}
.meta-line{margin:14px 0 0;font-size:13px;color:var(--muted);text-align:center;font-style:italic}
.meta div{padding:10px 14px;border-right:1px solid var(--rule)}
.meta div:last-child{border-right:0}
.meta dt{font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.meta dd{margin:2px 0 0;font-weight:600;font-size:14px}
.status{display:inline-block;background:#FDF2E6;color:var(--conflict-ink);border-radius:999px;padding:0 9px;font-size:12.5px}
section.sec{padding:76px 56px 64px;animation:rise .5s cubic-bezier(.2,.7,.3,1) both}
/* A flow-block opening its own sheet drops the in-flow divider. */
section.flow-sheet>.flow-block{margin-top:0;padding-top:0;border-top:0}
section.sec>h2{font-size:26px;padding-bottom:10px;border-bottom:2px solid var(--chrome)}
.sec h3{font-size:18px;font-weight:650;margin:30px 0 10px}
.sec h4{font-size:15.5px;font-weight:650;margin:26px 0 8px;font-family:Archivo,sans-serif}
.num{font-family:"IBM Plex Mono",monospace;color:var(--chrome-soft);font-weight:500;margin-right:8px}
.sec p.body{max-width:76ch;color:var(--ink-soft)}
.sec p.hint{max-width:76ch;color:var(--muted);font-size:13.5px;margin-bottom:10px}
.sec ul.body{margin:0;padding-left:20px;max-width:80ch;color:var(--ink-soft)}
.sec ul.body li+li{margin-top:4px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.box{background:var(--surface);border:1px solid var(--rule);border-radius:10px;padding:14px 16px}
.box b.t{display:block;font-size:12px;letter-spacing:.06em;text-transform:uppercase;margin-bottom:6px}
.box.in b.t{color:var(--ok-ink)}.box.out b.t{color:var(--blocker-ink)}
.box ul{margin:0;padding-left:18px;font-size:14px;color:var(--ink-soft)}
.box li+li{margin-top:4px}
@media (max-width:760px){.two{grid-template-columns:1fr}}
.module{margin-top:26px;padding:20px 22px;background:#EDEEF4;border-radius:12px}
.module h3{margin:0 0 4px}
.flow-block{margin-top:34px;padding-top:6px;border-top:1px dashed var(--rule-strong)}
.flow-block h4 .fid{font-family:"IBM Plex Mono",monospace;font-size:12px;color:#fff;background:var(--chrome);border-radius:4px;padding:2px 7px;margin-right:9px;vertical-align:2px}
table.flow{table-layout:fixed}table.flow thead th:first-child{width:170px}
table.br td:first-child{width:76px;white-space:nowrap;font-family:"IBM Plex Mono",monospace;font-size:12px}table.br td:nth-child(2){width:24%;font-weight:600;color:var(--ink)}
table.dt{width:auto;margin:6px 0 2px;border-collapse:collapse;font-size:12.5px}
table.dt th,table.br table.dt td{width:auto;padding:4px 10px;border:1px solid var(--rule);text-align:left;vertical-align:top;white-space:normal;font-family:inherit;font-size:inherit;font-weight:400;color:var(--ink-soft)}
table.dt th{background:#F7F6F3;font-weight:600;color:var(--ink)}
table.br table.dt td:last-child{font-weight:600;color:var(--ink)}
figure.fig{padding-top:14px}
figure.fig figcaption{margin-top:8px;font-size:12.8px;color:var(--muted);overflow:visible}
figure.fig figcaption b{color:var(--ink-soft)}
.entity{margin-top:20px}
.entity h4{margin:0 0 2px}
.entity p{font-size:12.8px;color:var(--muted);margin-bottom:6px}
table.dm td:first-child{font-weight:600;color:var(--ink);width:16%}.dm-foot{margin:8px 0 0;font-size:12.8px;color:var(--muted)}
table.dm td:nth-child(2),table.dm td:nth-child(3):not(:last-child){white-space:nowrap}table.dm .enum-vals{white-space:normal;max-width:200px;font-size:12.3px;line-height:1.5;color:var(--muted);margin-top:3px}.car{position:relative;margin-top:8px}.car-vp{overflow:hidden}.car-track{display:flex;transition:transform .35s cubic-bezier(.2,.7,.3,1)}.car-track>figure{flex:0 0 100%;min-width:100%;margin:0;padding-top:8px;animation:none}.car-btn{position:absolute;top:45%;transform:translateY(-50%);width:36px;height:36px;border-radius:50%;border:1px solid var(--rule-strong);background:var(--surface);color:var(--chrome);font-size:20px;line-height:1;cursor:pointer;box-shadow:var(--shadow);z-index:2;display:flex;align-items:center;justify-content:center;padding:0}.car-prev{left:10px}.car-next{right:10px}.car-btn:hover:not(:disabled){background:var(--sunk);border-color:var(--chrome-soft);color:var(--chrome)}.car-btn:disabled{opacity:.3;cursor:default}.car-dots{display:flex;gap:7px;justify-content:center;margin-top:10px}.car-dots span{width:8px;height:8px;border-radius:50%;background:var(--rule-strong);cursor:pointer}.car-dots span.on{background:var(--chrome)}
table.dm th:last-child,table.dm td:last-child{width:38%;min-width:220px}
.ui-label{margin-top:18px;font-family:"IBM Plex Mono",monospace;font-size:11.5px;letter-spacing:.14em;color:var(--muted)}
.shots{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:8px}
figure.shot{margin:0;animation:none;padding:0}
figure.shot.wide{grid-column:1/-1}
.sec>figure.shot{margin-top:16px}
figure.shot img{display:block;width:100%;height:auto;border:1px solid var(--rule);border-radius:10px;box-shadow:var(--shadow);background:#fff;transition:transform .2s}
figure.shot a:hover img{transform:translateY(-2px)}
figure.shot figcaption{margin-top:7px;font-size:12.8px;color:var(--muted)}
figure.shot figcaption b{color:var(--ink-soft)}
@media (max-width:760px){.shots{grid-template-columns:1fr}}
.toc a .k{letter-spacing:.04em}
</style>
<div class="gloss-fab">
  <button type="button" class="gloss-btn" id="glossBtn" aria-expanded="false" aria-controls="glossPanel">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6.5 3.2H19.7v17H6.5a2.1 2.1 0 0 1 0-4.2H19.7"/><path d="M6.5 3.2a2.1 2.1 0 0 0-2.1 2.1v12.9a2.1 2.1 0 0 0 2.1 2.1"/><path d="M9 8.5h7.5M9 11.9h5"/></svg>
    <span>Glossary</span>
  </button>
  <div class="gloss-panel" id="glossPanel" hidden>
    <b>Definitions &amp; Acronyms</b>
    <div class="gloss-search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input type="search" id="glossQ" placeholder="Search terms" aria-label="Search definitions and acronyms" autocomplete="off"></div>
    <dl id="glossList">{GLOSS_DL}</dl>
    <p class="gloss-empty" id="glossEmpty" hidden>No matching term.</p>
  </div>
</div>
<script>
(function(){
  var b=document.getElementById('glossBtn'),p=document.getElementById('glossPanel');
  if(!b||!p)return;
  function set(open){b.setAttribute('aria-expanded',open?'true':'false');p.hidden=!open;}
  var q=document.getElementById('glossQ'),empty=document.getElementById('glossEmpty');
  var dts=[].slice.call(p.querySelectorAll('dt'));
  q.addEventListener('input',function(){
    var t=q.value.trim().toLowerCase(),n=0;
    dts.forEach(function(dt){var dd=dt.nextElementSibling;
      var hit=!t||(dt.textContent+' '+dd.textContent).toLowerCase().indexOf(t)>-1;
      dt.hidden=dd.hidden=!hit;if(hit)n++;});
    empty.hidden=n>0;
  });
  b.addEventListener('click',function(e){e.stopPropagation();set(p.hidden);if(!p.hidden)q.focus();});
  document.addEventListener('click',function(e){if(!p.hidden&&!p.contains(e.target)&&!b.contains(e.target))set(false);});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!p.hidden){set(false);b.focus();}});
})();
</script>
<div class="wrap">
'''

SHELL_TAIL = r'''
</div>

<style>
.toc-bar{position:fixed;top:0;left:0;right:0;z-index:50;background:rgba(255,255,255,.97);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px);border:1px solid var(--rule);border-top:0;border-radius:0 0 12px 12px;box-shadow:0 6px 20px rgba(25,25,25,.08);transform:translateY(calc(-100% - 4px));visibility:hidden;transition:transform .18s ease,visibility .18s}
.toc-bar .in{max-width:794px;margin:0 auto;display:flex;gap:20px;align-items:center;height:40px;padding:0 20px;white-space:nowrap}
.toc-bar .tb-item{position:relative;display:inline-flex;align-items:center;height:38px}
.toc-bar .tb-menu{position:absolute;top:calc(100% + 5px);left:-10px;display:none;flex-direction:column;min-width:260px;background:#fff;border:1px solid var(--rule);border-radius:10px;box-shadow:0 14px 30px rgba(0,0,0,.14);padding:6px;z-index:51}
.toc-bar .tb-item::after{content:"";position:absolute;left:0;right:0;top:100%;height:8px}
.toc-bar .tb-item:hover .tb-menu{display:flex}
.toc-bar .tb-menu a{padding:7px 10px;border-radius:5px}
.toc-bar .tb-menu a:hover{background:var(--surface-sunk)}
.toc-bar .tb-menu .k{min-width:40px}
.toc-bar a{text-decoration:none;color:var(--ink-soft);font-size:12.5px;display:inline-flex;gap:6px;align-items:baseline;flex:none}
.toc-bar a:hover{color:var(--chrome);text-shadow:0 0 .6px currentColor,0 0 .6px currentColor}
.toc-bar .k{font-family:"IBM Plex Mono",monospace;font-size:11px;color:var(--chrome)}
.toc-bar .lbl{font-family:"IBM Plex Mono",monospace;font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);flex:none}
body.tocbar-on .toc-bar{transform:translateY(0);visibility:visible}
.toc-bar .tb-close{order:99;margin-left:auto;border:0;background:none;cursor:pointer;font-size:16px;line-height:1;color:var(--muted);padding:4px 8px;border-radius:6px}
.toc-bar .tb-close:hover{color:var(--ink);background:var(--surface-sunk)}
body.tocbar-on .gloss-fab{top:50px}
.gloss-fab{transition:top .18s ease}
@media print{.toc-bar{display:none}
@page{size:A4;margin:16mm 14mm;@top-right{content:"Page " counter(page);font-family:"IBM Plex Mono",monospace;font-size:10px;color:#6E6B66}@top-left{content:"Confidential";font-family:"IBM Plex Mono",monospace;font-size:10px;letter-spacing:.08em;color:#6E6B66}}
body{background:#fff}
.wrap{margin:0;max-width:none;gap:0}
.masthead,section.sec{border:0;border-radius:0;box-shadow:none;min-height:0;padding:0 0 24px}
.masthead::after,section.sec::after,.masthead::before,section.sec::before{display:none}
section.sec{break-before:page}}
</style>
<script>
(function(){var t=document.querySelector('nav.toc');if(!t)return;function sync(on){document.body.classList.toggle('tocbar-on',on);try{parent.postMessage({sentritecTocbar:on},'*')}catch(err){}}new IntersectionObserver(function(e){var r=e[0];sync(!r.isIntersecting&&r.boundingClientRect.top<0&&!window.__tocbarHidden)},{threshold:0}).observe(t);var c=document.getElementById('tb-close');if(c)c.addEventListener('click',function(){window.__tocbarHidden=true;sync(false)});})();
</script>

<div class="lightbox" id="lightbox" hidden><img alt=""></div>
<style>
.lightbox{position:fixed;inset:0;z-index:80;background:rgba(20,19,17,.85);display:flex;align-items:center;justify-content:center;padding:28px;cursor:zoom-out}
.lightbox[hidden]{display:none}
.lightbox img{max-width:96%;max-height:96%;border-radius:6px;box-shadow:0 12px 48px rgba(0,0,0,.5);background:#fff}
figure a:has(img){cursor:zoom-in}a.zoom{cursor:zoom-in;display:block}figcaption a{cursor:pointer}
figure.fig .canvas{cursor:zoom-in}
.lightbox .lb-svg{width:min(96vw,1500px);height:auto;max-height:94vh;background:#fff;border-radius:6px;box-shadow:0 12px 48px rgba(0,0,0,.5);padding:18px;box-sizing:border-box}.lightbox .lb-nav{position:fixed;top:50%;transform:translateY(-50%);width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.35);background:rgba(0,0,0,.45);color:#fff;font-size:26px;line-height:1;cursor:pointer;display:flex;align-items:center;justify-content:center;z-index:81;padding:0}.lightbox .lb-prev{left:22px}.lightbox .lb-next{right:22px}.lightbox .lb-nav:hover:not(:disabled){background:rgba(255,255,255,.22);border-color:rgba(255,255,255,.6)}.lightbox .lb-nav:disabled{opacity:.3;cursor:default}
@media print{.lightbox{display:none}}
</style>
<script>
(function(){var lb=document.getElementById('lightbox'),im=lb.querySelector('img');
var gal=null,gi=0;
var prev=document.createElement('button');prev.type='button';prev.className='lb-nav lb-prev';prev.innerHTML='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg>';
var next=document.createElement('button');next.type='button';next.className='lb-nav lb-next';next.innerHTML='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>';
lb.appendChild(prev);lb.appendChild(next);
function sync(){var has=!!(gal&&gal.length>1);prev.style.display=has?'':'none';next.style.display=has?'':'none';
if(has){prev.disabled=gi===0;next.disabled=gi===gal.length-1}}
function openAt(n){gi=Math.max(0,Math.min(gal.length-1,n));var g=gal[gi];im.src=g.src;im.alt=g.alt||'';sync()}
function show(){lb.hidden=false;document.body.style.overflow='hidden';try{parent.postMessage({sentritecLightbox:true},'*')}catch(err){}}
document.addEventListener('click',function(e){
var a=e.target.closest('figure a, a.zoom');
if(a){var img=a.querySelector('img');if(!img)return;e.preventDefault();
var track=a.closest('.car-track');
if(track){gal=Array.prototype.slice.call(track.querySelectorAll('figure a img'));gi=gal.indexOf(img)}else{gal=null}
im.src=img.src;im.alt=img.alt||'';im.style.display='';sync();show();return}
var cv=e.target.closest('figure.fig .canvas');
if(cv){var svg=cv.querySelector('svg');if(!svg)return;var cl=svg.cloneNode(true);cl.setAttribute('class','lb-svg');im.style.display='none';gal=null;sync();lb.appendChild(cl);show()}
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

<div class="page-badge" id="page-badge" aria-hidden="true">Page 1</div>
<style>
.page-badge{position:fixed;right:28px;top:50%;transform:translateY(-50%);background:rgba(25,25,25,.85);color:#fff;font-family:"IBM Plex Mono",monospace;font-size:12px;letter-spacing:.04em;padding:6px 13px;border-radius:999px;opacity:0;transition:opacity .18s;pointer-events:none;z-index:70}
.page-badge.on{opacity:1}
@media print{.page-badge{display:none}}
</style>
<script>
(function(){var sheets=Array.prototype.slice.call(document.querySelectorAll('.masthead,section.sec'));
if(!sheets.length)return;var badge=document.getElementById('page-badge'),t;
addEventListener('scroll',function(){var mid=innerHeight/2,idx=-1;
for(var i=0;i<sheets.length;i++){var r=sheets[i].getBoundingClientRect();if(r.top<=mid&&r.bottom>=mid){idx=i;break}}
if(idx<0){idx=(sheets[0].getBoundingClientRect().top>mid)?0:sheets.length-1}
var h=sheets[idx]?sheets[idx].querySelector('h4[id^="fr-"]'):null;var fr=h?h.id:null;if(fr!==window.__lastFr){window.__lastFr=fr;try{parent.postMessage({sentritecActiveFr:fr},'*')}catch(e){}}badge.textContent='Page '+(idx+1);badge.classList.add('on');
clearTimeout(t);t=setTimeout(function(){badge.classList.remove('on')},900)},{passive:true});
})();
</script>
<script>
/* Masthead title always sits on one line: shrink it until it fits the sheet. */
(function(){var h=document.querySelector('.masthead h1');if(!h)return;
function fit(){h.style.fontSize='';var s=parseFloat(getComputedStyle(h).fontSize);
while(h.scrollWidth>h.clientWidth&&s>13){s-=0.5;h.style.fontSize=s+'px'}}
fit();if(document.fonts&&document.fonts.ready){document.fonts.ready.then(fit)}
addEventListener('resize',fit);})();
</script>
<script>
(function(){var k='srs.scroll:'+location.pathname;
if(!location.hash)try{var y=parseFloat(localStorage.getItem(k));if(!isNaN(y)&&y>0)requestAnimationFrame(function(){window.scrollTo(0,y)})}catch(e){}
var t;addEventListener('scroll',function(){clearTimeout(t);t=setTimeout(function(){try{localStorage.setItem(k,window.scrollY)}catch(e){}},150)},{passive:true})
})();
</script>
<div class="zoom-ctl" id="zoom-ctl" aria-label="Zoom">
  <button type="button" id="zoom-out" title="Zoom out">−</button>
  <button type="button" id="zoom-val" title="Reset zoom">100%</button>
  <button type="button" id="zoom-in" title="Zoom in">+</button>
</div>
<style>
.zoom-ctl{position:fixed;right:18px;bottom:18px;z-index:60;display:flex;align-items:stretch;background:#fff;border:1px solid var(--rule);border-radius:999px;box-shadow:0 2px 12px rgba(25,25,25,.10);overflow:hidden}
.zoom-ctl button{border:0;background:none;cursor:pointer;font-family:"IBM Plex Mono",monospace;font-size:14px;color:var(--ink-soft);padding:8px 13px;line-height:1}
.zoom-ctl button:hover{background:var(--surface-sunk);color:var(--ink)}
#zoom-val{font-size:11.5px;min-width:54px;text-align:center;border-left:1px solid var(--rule);border-right:1px solid var(--rule)}
@media print{.zoom-ctl{display:none}.wrap{zoom:1!important}}
</style>
<script>
(function(){var w=document.querySelector('.wrap');if(!w)return;
var K='srs.zoom',z=parseFloat(localStorage.getItem(K))||1;
function apply(){z=Math.min(1.6,Math.max(0.6,Math.round(z*10)/10));w.style.zoom=z;
document.getElementById('zoom-val').textContent=Math.round(z*100)+'%';
try{localStorage.setItem(K,z)}catch(e){}}
document.getElementById('zoom-in').addEventListener('click',function(){z+=0.1;apply()});
document.getElementById('zoom-out').addEventListener('click',function(){z-=0.1;apply()});
document.getElementById('zoom-val').addEventListener('click',function(){z=1;apply()});
apply();
})();
</script>
<script>document.querySelectorAll(".car").forEach(function(car){var track=car.querySelector(".car-track");var slides=track.children.length;var prev=car.querySelector(".car-prev"),next=car.querySelector(".car-next");var dots=car.querySelectorAll(".car-dots span");var i=0;function go(n){i=Math.max(0,Math.min(slides-1,n));track.style.transform="translateX(-"+(i*100)+"%)";prev.disabled=i===0;next.disabled=i===slides-1;dots.forEach(function(d,k){d.classList.toggle("on",k===i)});}prev.addEventListener("click",function(){go(i-1)});next.addEventListener("click",function(){go(i+1)});dots.forEach(function(d,k){d.addEventListener("click",function(){go(k)})});go(0);});</script></body></html>'''

# ================================================================ PAGE (no edits needed below)
def li(t):
    if t.startswith('[KIV] '):
        return f'<li>{t[6:]}</li>'
    return f'<li>{t}</li>'

def table(headers, rows, cls='sub', merge_first=False):
    # merge_first: consecutive rows sharing the first cell share it via rowspan.
    body, i, rows = [], 0, list(rows)
    while i < len(rows):
        r = rows[i]
        cls_ = ''
        span = 1
        if merge_first:
            while i + span < len(rows) and rows[i + span][0] == r[0]:
                span += 1
        first = f'<td rowspan="{span}">{r[0]}</td>' if span > 1 else f'<td>{r[0]}</td>'
        body.append(f'<tr{cls_}>' + first + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>')
        for j in range(1, span):
            rj = rows[i + j]
            body.append('<tr class="cont">' + ''.join(f'<td>{c}</td>' for c in rj[1:]) + '</tr>')
        i += span
    return (f'<table class="{cls}"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in headers) + '</tr></thead><tbody>' +
            ''.join(body) + '</tbody></table>')

def ol(items): return '<ol>' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'
def ul(items): return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

FIG = [len(CONCEPT_FIGURES)]  # concept figures in the module box take Figure 1..n
CAPTURE_SCALE = 2   # screenshots are captured at 2x (capture_srs_ui.py SCALE)

def image_width(path):
    """Pixel width of a WebP or PNG, read from its header. None if unknown."""
    try:
        with open(path, 'rb') as fh:
            h = fh.read(32)
    except OSError:
        return None
    if h[:8] == b'\x89PNG\r\n\x1a\n':
        return int.from_bytes(h[16:20], 'big')
    if h[:4] == b'RIFF' and h[8:12] == b'WEBP':
        if h[12:16] == b'VP8 ':
            return int.from_bytes(h[26:28], 'little') & 0x3FFF
        if h[12:16] == b'VP8L':
            return 1 + (int.from_bytes(h[21:23], 'little') & 0x3FFF)
        if h[12:16] == b'VP8X':
            return 1 + int.from_bytes(h[24:27], 'little')
    return None

def shot(file, caption, cls=''):
    FIG[0] += 1
    # A pop-up is shown at the size it has on screen, never stretched to the
    # column: a small confirmation blown up to 560px reads as oversized.
    size = ''
    if 'wide' not in cls:
        w = image_width(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), UI_DIR, file))
        if w:
            size = f' style="width:{w // CAPTURE_SCALE}px;max-width:100%;margin:0 auto"'
    return (f'<figure class="shot {cls}" id="fig-{FIG[0]}"><a href="{UI_DIR}/{file}" target="_blank" rel="noopener">'
            f'<img src="{UI_DIR}/{file}" alt="{esc(caption)}" loading="lazy"{size}></a>'
            f'<figcaption><b>Figure {FIG[0]}</b> — {esc(caption)}</figcaption></figure>')

NAV = [('s1', '1', 'Introduction', [('n1-1', '1.1', 'Purpose'), ('n1-2', '1.2', 'Scope')]),
       ('s2', '2', 'System Overview', [('n2-1', '2.1', 'Product Perspective'), ('n2-2', '2.2', 'User Roles'),
                                       ('n2-3', '2.3', 'Assumptions &amp; Constraints')]),
       ('s3', '3', 'Module Specification', [('n3-1', '3.1', 'Purpose'), ('n3-2', '3.2', 'Actors'),
                                            ('frs', '3.3', 'Functional Requirements')]),
       ('frs', '3.3', 'Functional Requirements',
        [(f"fr-{i + 1:02d}", FRS[fg['id']]['fid'], esc(FRS[fg['id']]['name'])) for i, fg in enumerate(figures)])]

gloss_dl = ''.join(f'<dt>{esc(k)}</dt><dd>{esc(v)}</dd>' for k, v in GLOSSARY)
parts = [SHELL_HEAD.replace('{GLOSS_DL}', gloss_dl).replace('{DOC_TITLE_PLAIN}', DOC_TITLE_PLAIN)]

toc = ['<div class="toc-title">Table of Contents</div>']
for a, n, t, kids in NAV[:3]:
    toc.append(f'<a href="#{a}"><span class="k">{n}</span>{t}</a>')
    for ka, kn, kt in kids:
        toc.append(f'<a href="#{ka}" class="sub"><span class="k">{kn}</span>{kt}</a>')
for ka, kn, kt in NAV[3][3]:
    toc.append(f'<a href="#{ka}" class="sub2"><span class="k">{kn}</span>{kt}</a>')
parts.append(f'''<header class="masthead">
  <h1>{DOC_TITLE}</h1>
  <p class="meta-line">{esc(BYLINE)}</p>
  <nav class="toc" aria-label="Table of Contents">{''.join(toc)}</nav></header>''')

# 1 Introduction
# Scope: a plain list, or (with SCOPE_INTRO and SCOPE_ELSEWHERE) an intro, the
# list, and a table of what other modules cover.
scope_list = f'''<ul class="body">{''.join(li(x) for x in SCOPE)}</ul>'''
if globals().get('SCOPE_ELSEWHERE'):
    scope_html = (f'''<p class="body">{SCOPE_INTRO}</p>
<p class="body"><b>Covered in this document</b></p>
{scope_list}
<p class="body" style="margin-top:18px"><b>Covered in other modules</b></p>
{table(['Item', 'Set in', 'Specified in'], SCOPE_ELSEWHERE)}''')
else:
    scope_html = scope_list
parts.append(f'''<section class="sec" id="s1"><h2><span class="num">1</span>Introduction</h2>
<h3 id="n1-1"><span class="num">1.1</span>Purpose</h3><p class="body">{PURPOSE}</p>
<h3 id="n1-2"><span class="num">1.2</span>Scope</h3>
{scope_html}
</section>''')

# 2 System Overview
parts.append(f'''<section class="sec" id="s2"><h2><span class="num">2</span>System Overview</h2>
<h3 id="n2-1"><span class="num">2.1</span>Product Perspective</h3><p class="body">{PERSPECTIVE}</p>
{shot(*OVERVIEW_SHOT) if OVERVIEW_SHOT else ''}
<h3 id="n2-2"><span class="num">2.2</span>User Roles</h3>
<p class="hint">Every role that interacts with this module and what it does here.</p>
{table(['Role', 'Primary responsibilities'], ROLES)}
<h3 id="n2-3"><span class="num">2.3</span>Assumptions &amp; Constraints</h3>
<ul class="body">{''.join(li(x) for x in CONSTRAINTS)}</ul>
</section>''')

# 3 Module Specification
if not CONCEPT_FIGURES:
    print('  ! no concept figure in the module box - every SRS needs one or two (see CONCEPT_FIGURES)')
concept_figs = ''.join(
    f'<figure class="fig" id="fig-{i + 1}" style="margin:18px 0 0">'
    f'<div class="canvas" style="max-width:660px;margin:0 auto;padding:18px">{svg}</div>'
    f'<figcaption><b>Figure {i + 1}</b> — {esc(cap)}</figcaption></figure>'
    for i, (svg, cap) in enumerate(CONCEPT_FIGURES))
parts.append(f'''<section class="sec" id="s3"><h2><span class="num">3</span>Module Specification</h2>
<div class="module"><h3>{esc(MODULE_QUESTION)}</h3>{MODULE_INTRO}{concept_figs}</div>
<h3 id="n3-1"><span class="num">3.1</span>Purpose</h3><p class="body">{MODULE_PURPOSE}</p>
<h3 id="n3-2"><span class="num">3.2</span>Actors</h3>
{table(['Role', 'Interaction', 'Where'], ACTORS, merge_first=True)}
<h3 id="frs"><span class="num">3.3</span>Functional Requirements</h3>
</section>''')

# one sheet per functional requirement: table, diagram, screens, data model, rules
legend = ''.join(f'<span><i class="sw {k}"></i>{esc(v)}</span>' for k, v in LEGEND)
BR = [0]
for i, fg in enumerate(figures):
    fr = FRS[fg['id']]
    rows = [('Actor', fr['actor']), ('Surface', fr['surface']), ('Trigger', fr['trigger']),
            # A one-item list renders as plain text — no lone bullet.
            ('Preconditions', ul(fr['pre']) if len(fr['pre']) > 1 else fr['pre'][0]),
            # A string passes through as-is — used when the steps carry their own headed sub-lists.
            ('Main steps', fr['steps'] if isinstance(fr['steps'], str) else ol(fr['steps'])),
            ('Postcondition', fr['post']),
            ('Alternate paths', (ul(fr['alt']) if len(fr['alt']) > 1 else fr['alt'][0])
                                if fr.get('alt') else '&mdash;')]
    # Error paths: input is invalid or missing, or the action is refused
    # or blocked — nothing is saved or done. Shown only when listed.
    if fr.get('err'):
        rows.append(('Error paths', ul(fr['err']) if len(fr['err']) > 1 else fr['err'][0]))
    body = ''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k, v in rows)
    # A view-only or straight-submit FR carries no flow diagram (svg=None):
    # skip the figure and its number so the remaining figures stay in order.
    fig_html = ''
    if fg['svg']:
        FIG[0] += 1
        fig_html = (f'<figure class="fig" id="fig-{FIG[0]}" style="animation-delay:{0.04 * i:.2f}s">'
                    f'<div class="flow-card"><div class="canvas">{fg["svg"]}</div>'
                    f'<div class="legend" style="margin:14px 0 4px">{legend}</div></div>'
                    f'<figcaption><b>Figure {FIG[0]}</b> — {esc(fr["name"])} — flow</figcaption></figure>')

    # Several screenshots form one carousel (writing rules, "Screens").
    ui_list = UI.get(fg['id'], [])
    if len(ui_list) > 1:
        CHEV_L = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg>'
        CHEV_R = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>'
        figs = ''.join(shot(*u) for u in ui_list)
        shots_inner = ('<div class="car"><div class="car-vp"><div class="car-track">' + figs + '</div></div>'
                       '<button type="button" class="car-btn car-prev" aria-label="Previous">' + CHEV_L + '</button>'
                       '<button type="button" class="car-btn car-next" aria-label="Next">' + CHEV_R + '</button>'
                       '<div class="car-dots">' + ''.join('<span></span>' for _ in ui_list) + '</div></div>')
    elif ui_list:
        shots_inner = '<div class="shots">' + shot(*ui_list[0]) + '</div>'
    else:
        shots_inner = ''
    shots_html = f'<p class="ui-label">SCREENS</p>{shots_inner}' if shots_inner else ''

    # An entity may carry its own headers as a 4th element. Default is the
    # form-style set; list/record entities use Field/Type/Filter/Rules.
    def _ent(e):
        nm, note, rws = e[0], e[1], e[2]
        hdrs = e[3] if len(e) > 3 else ['Field', 'Type', 'Required', 'Default', 'Rules']
        foot = f'<p class="dm-foot">{e[4]}</p>' if len(e) > 4 else ''
        # slug id so prose can deep-link an entity table ("see ...")
        import re as _slugre
        slug = _slugre.sub(r'[^a-z0-9]+', '-', _slugre.sub(r'<[^>]*>', '', nm).lower()).strip('-')
        return (f'<div class="entity"><h4 id="ent-{slug}">{esc(nm)}</h4><p>{note}</p><div style="overflow-x:auto">'
                + table(hdrs, rws, 'sub dm') + '</div>' + foot + '</div>')
    # A table with a Required column specifies a form's inputs, not a
    # stored record — label the section accordingly.
    def _kind(e):
        nm = e[0].lower()
        return 'FORM FIELDS' if ('form' in nm or 'spreadsheet' in nm or 'file' in nm) else 'DATA MODEL'
    ents, last_kind = '', None
    for e in DATA_MODEL.get(fg['id'], []):
        k = _kind(e)
        if k != last_kind:
            ents += f'<p class="ui-label">{k}</p>'
            last_kind = k
        ents += _ent(e)
    data_html = ents

    brs = []
    for case, beh in RULES.get(fg['id'], []):
        BR[0] += 1
        brs.append((f'<span id="br-{BR[0]:02d}">BR-{BR[0]:02d}</span>', esc(case), beh))
    rules_html = ('<p class="ui-label">BUSINESS RULES</p><div style="overflow-x:auto">'
                  + table(['ID', 'Rule', 'Behaviour'], brs, 'sub br') + '</div>') if brs else ''

    parts.append(f'''<section class="sec flow-sheet"><div class="flow-block" id="{fg['id']}">
<h4 id="fr-{i + 1:02d}"><span class="fid">{fr['fid']}</span>{esc(fr['name'])}</h4>
<p class="claim">{fr['claim']}</p>
{fig_html}<div style="margin-top:12px;overflow-x:auto"><table class="spec flow"><thead><tr><th>Field</th><th>Details</th></tr></thead><tbody>{body}</tbody></table></div>
{shots_html}
{data_html}
{rules_html}
</div></section>''')

# sticky contents bar, then the shell's styles and scripts
bar = ['<div class="toc-bar" id="toc-bar"><div class="in"><button type="button" class="tb-close" id="tb-close" title="Hide contents bar" aria-label="Hide contents bar">×</button><span class="lbl">Contents</span>']
for a, n, t, kids in NAV:
    menu = ''.join(f'<a href="#{ka}"><span class="k">{kn}</span>{kt}</a>' for ka, kn, kt in kids)
    bar.append(f'<span class="tb-item"><a href="#{a}"><span class="k">{n}</span>{t}</a>'
               f'<span class="tb-menu">{menu}</span></span>')
bar.append('</div></div>')
parts.append(''.join(bar))
parts.append(SHELL_TAIL)

import os, sys, base64, mimetypes
args = [a for a in sys.argv[1:] if not a.startswith('-')]
inline = '--inline' in sys.argv          # embed the screenshots, for a single sendable file
here = os.path.dirname(os.path.abspath(__file__))
out = args[0] if args else os.path.join(here, 'srs.html')
html = '\n'.join(parts)
if inline:
    base = os.path.dirname(os.path.abspath(out)) or here
    def embed(m):
        path = os.path.join(base, m.group(1))
        if not os.path.exists(path):
            print('  ! missing', m.group(1)); return m.group(1)
        kind = mimetypes.guess_type(path)[0] or 'image/webp'
        return 'data:' + kind + ';base64,' + base64.b64encode(open(path, 'rb').read()).decode()
    import re as _re
    html = _re.sub(r'(' + _re.escape(UI_DIR) + r'/[^"\']+)', embed, html)
# --- style gate -------------------------------------------------------------
# The writing rules are mechanical here so a banned word cannot reach the
# page. Scans the DOCUMENT CONTENT block above and exits without writing
# if anything fails. See toolkit/srs/srs_style.py; the banned words are in
# the product's house-style.md.
_here = _os.path.dirname(_os.path.abspath(__file__))
_sys.path[:0] = [_here, _os.path.join(_here, '..')]   # _last_updated and _changelog: beside the generator, or srs/
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(srs_engine.__file__)))   # toolkit/srs
import srs_style
_src = open(_os.path.abspath(__file__), encoding='utf-8').read().splitlines()
srs_style.check(_os.path.abspath(__file__),
                 next(n for n, l in enumerate(_src, 1) if l.startswith('# =') and 'DOCUMENT CONTENT' in l),
                 next(n for n, l in enumerate(_src, 1) if l.startswith('# Page shell')))

import _last_updated
import _changelog
html = _changelog.apply(html, out, _last_updated.TOKEN)   # confirmed SRSs only; see _changelog.py
html = _last_updated.stamp(html, out)
open(out, 'w', encoding='utf-8').write(html)
print('ok', out, f'({len(html)//1024} KB)')
