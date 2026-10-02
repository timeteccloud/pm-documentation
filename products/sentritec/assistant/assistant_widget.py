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
      <path class="ai-owl-body" fill="var(--ai-owl-ink,#363B57)" d="M 10,240 L 10,243 L 9,244 L 9,247 L 8,248 L 8,252 L 7,253 L 7,257 L 6,258 L 6,264 L 5,265 L 5,275 L 4,276 L 4,372 L 5,373 L 5,381 L 6,382 L 6,386 L 7,387 L 7,391 L 8,392 L 8,395 L 9,396 L 9,398 L 10,399 L 10,402 L 11,403 L 11,405 L 12,406 L 12,408 L 14,411 L 14,413 L 16,416 L 16,418 L 17,419 L 17,420 L 18,421 L 18,422 L 19,423 L 19,424 L 20,425 L 20,426 L 21,427 L 21,428 L 22,429 L 22,430 L 23,431 L 23,432 L 24,433 L 24,434 L 25,435 L 25,436 L 26,437 L 27,440 L 29,442 L 30,445 L 32,447 L 32,448 L 34,450 L 34,451 L 36,453 L 36,454 L 38,456 L 38,457 L 42,461 L 42,462 L 46,466 L 46,467 L 62,483 L 63,483 L 72,491 L 73,491 L 75,493 L 76,493 L 78,495 L 79,495 L 81,497 L 82,497 L 87,501 L 88,501 L 89,502 L 92,503 L 94,505 L 95,505 L 96,506 L 97,506 L 98,507 L 99,507 L 100,508 L 101,508 L 106,511 L 108,511 L 111,513 L 113,513 L 116,515 L 118,515 L 119,516 L 121,516 L 122,517 L 124,517 L 125,518 L 127,518 L 128,519 L 131,519 L 132,520 L 135,520 L 136,521 L 140,521 L 141,522 L 144,522 L 145,523 L 150,523 L 151,524 L 159,524 L 160,525 L 171,525 L 172,526 L 196,526 L 197,527 L 197,586 L 198,587 L 198,590 L 199,591 L 200,594 L 206,600 L 207,600 L 210,602 L 212,602 L 213,603 L 221,603 L 222,602 L 225,602 L 226,601 L 227,601 L 229,599 L 230,599 L 233,596 L 234,596 L 237,593 L 238,593 L 241,590 L 242,590 L 246,586 L 247,586 L 254,580 L 255,580 L 257,578 L 258,578 L 261,575 L 262,575 L 265,572 L 266,572 L 270,568 L 271,568 L 273,566 L 274,566 L 277,563 L 278,563 L 285,557 L 286,557 L 288,555 L 289,555 L 292,552 L 293,552 L 296,549 L 297,549 L 300,546 L 301,546 L 304,543 L 305,543 L 308,540 L 309,540 L 312,537 L 313,537 L 316,534 L 317,534 L 320,531 L 321,531 L 323,529 L 324,529 L 327,526 L 328,526 L 329,525 L 577,525 L 578,524 L 585,524 L 586,523 L 591,523 L 592,522 L 595,522 L 596,521 L 600,521 L 601,520 L 604,520 L 605,519 L 607,519 L 608,518 L 610,518 L 611,517 L 613,517 L 616,515 L 618,515 L 619,514 L 621,514 L 624,512 L 626,512 L 627,511 L 628,511 L 629,510 L 630,510 L 631,509 L 632,509 L 633,508 L 634,508 L 635,507 L 636,507 L 637,506 L 640,505 L 642,503 L 643,503 L 644,502 L 645,502 L 647,500 L 650,499 L 652,497 L 653,497 L 655,495 L 656,495 L 658,493 L 659,493 L 662,490 L 663,490 L 667,486 L 668,486 L 674,480 L 675,480 L 685,470 L 685,469 L 692,462 L 692,461 L 696,457 L 696,456 L 698,454 L 698,453 L 701,450 L 702,447 L 706,442 L 706,441 L 707,440 L 707,439 L 708,438 L 709,435 L 711,433 L 711,432 L 713,429 L 713,427 L 714,426 L 714,425 L 717,420 L 717,418 L 718,417 L 718,415 L 720,412 L 720,410 L 721,409 L 721,407 L 722,406 L 722,404 L 723,403 L 723,400 L 724,399 L 724,396 L 725,395 L 725,391 L 726,390 L 726,386 L 727,385 L 727,379 L 728,378 L 728,360 L 729,359 L 728,358 L 728,355 L 729,354 L 729,346 L 728,345 L 729,344 L 729,341 L 728,340 L 729,339 L 728,338 L 728,329 L 729,328 L 729,326 L 728,325 L 728,321 L 729,320 L 729,317 L 728,316 L 728,310 L 729,309 L 728,308 L 729,307 L 728,306 L 728,305 L 729,304 L 729,298 L 728,297 L 728,278 L 727,277 L 727,271 L 726,270 L 726,264 L 725,263 L 725,259 L 724,258 L 724,254 L 723,253 L 723,250 L 722,249 L 722,247 L 721,246 L 721,244 L 720,243 L 720,241 L 719,240 L 719,238 L 717,235 L 717,233 L 716,232 L 716,230 L 713,225 L 713,223 L 712,222 L 712,221 L 709,216 L 709,214 L 708,213 L 708,212 L 707,211 L 707,210 L 706,209 L 706,208 L 705,207 L 705,206 L 704,205 L 704,204 L 703,203 L 702,200 L 700,198 L 700,197 L 699,196 L 698,193 L 696,191 L 695,188 L 693,186 L 693,185 L 691,183 L 691,182 L 689,180 L 689,179 L 683,172 L 683,171 L 677,165 L 677,164 L 658,145 L 657,145 L 648,137 L 647,137 L 640,131 L 639,131 L 637,129 L 636,129 L 634,127 L 633,127 L 628,123 L 627,123 L 626,122 L 623,121 L 621,119 L 620,119 L 619,118 L 616,117 L 614,115 L 612,115 L 611,114 L 610,114 L 609,113 L 608,113 L 607,112 L 606,112 L 601,109 L 599,109 L 596,107 L 594,107 L 593,106 L 591,106 L 588,104 L 586,104 L 585,103 L 583,103 L 582,102 L 579,102 L 578,101 L 575,101 L 574,100 L 572,100 L 571,99 L 567,99 L 566,98 L 562,98 L 561,97 L 555,97 L 554,96 L 547,96 L 546,95 L 538,95 L 537,94 L 197,94 L 196,95 L 185,95 L 184,96 L 176,96 L 175,97 L 170,97 L 169,98 L 165,98 L 164,99 L 160,99 L 159,100 L 156,100 L 155,101 L 153,101 L 152,102 L 149,102 L 148,103 L 146,103 L 145,104 L 143,104 L 142,105 L 140,105 L 139,106 L 137,106 L 136,107 L 135,107 L 134,108 L 132,108 L 129,110 L 127,110 L 126,111 L 125,111 L 120,114 L 118,114 L 117,115 L 114,116 L 112,118 L 111,118 L 110,119 L 109,119 L 108,120 L 105,121 L 103,123 L 100,124 L 98,126 L 97,126 L 95,128 L 94,128 L 92,130 L 91,130 L 88,133 L 87,133 L 84,136 L 83,136 L 80,139 L 79,139 L 73,145 L 72,145 L 62,155 L 61,155 L 61,156 L 60,157 L 59,157 L 59,158 L 50,167 L 50,168 L 45,173 L 45,174 L 42,177 L 42,178 L 40,180 L 40,181 L 37,184 L 37,185 L 35,187 L 34,190 L 30,195 L 29,198 L 27,200 L 27,201 L 26,202 L 26,203 L 25,204 L 25,205 L 24,206 L 24,207 L 23,208 L 23,209 L 22,210 L 22,211 L 21,212 L 21,213 L 18,218 L 18,220 L 16,223 L 16,225 L 14,228 L 14,230 L 13,231 L 13,233 L 12,234 L 12,236 L 11,237 L 11,239 Z"/>
      
      <g class="ai-owl-centerfix" transform="translate(2 0)"><path class="ai-owl-face" fill="#fff" d="M 54,318 L 55,317 L 55,311 L 56,310 L 56,305 L 57,304 L 57,301 L 58,300 L 58,298 L 59,297 L 59,295 L 60,294 L 60,292 L 61,291 L 61,289 L 62,288 L 62,286 L 65,281 L 65,279 L 66,278 L 66,277 L 67,276 L 67,275 L 68,274 L 68,273 L 69,272 L 70,269 L 72,267 L 73,264 L 75,262 L 76,259 L 78,257 L 78,256 L 82,252 L 82,251 L 85,248 L 85,247 L 101,231 L 102,231 L 106,227 L 107,227 L 110,224 L 111,224 L 113,222 L 114,222 L 116,220 L 117,220 L 122,216 L 123,216 L 124,215 L 125,215 L 126,214 L 127,214 L 128,213 L 129,213 L 130,212 L 131,212 L 132,211 L 133,211 L 134,210 L 135,210 L 140,207 L 142,207 L 145,205 L 147,205 L 148,204 L 150,204 L 153,202 L 155,202 L 156,201 L 159,201 L 160,200 L 162,200 L 163,199 L 166,199 L 167,198 L 170,198 L 171,197 L 175,197 L 176,196 L 181,196 L 182,195 L 190,195 L 191,194 L 234,194 L 235,195 L 243,195 L 244,196 L 249,196 L 250,197 L 254,197 L 255,198 L 258,198 L 259,199 L 262,199 L 263,200 L 266,200 L 267,201 L 269,201 L 270,202 L 272,202 L 275,204 L 277,204 L 278,205 L 280,205 L 283,207 L 285,207 L 286,208 L 287,208 L 288,209 L 289,209 L 290,210 L 291,210 L 292,211 L 293,211 L 294,212 L 295,212 L 296,213 L 297,213 L 298,214 L 299,214 L 300,215 L 301,215 L 302,216 L 303,216 L 304,217 L 307,218 L 309,220 L 312,221 L 314,223 L 315,223 L 317,225 L 318,225 L 320,227 L 321,227 L 324,230 L 325,230 L 327,232 L 328,232 L 333,237 L 334,237 L 340,243 L 341,243 L 353,255 L 353,256 L 359,262 L 359,263 L 363,267 L 363,268 L 366,271 L 366,272 L 367,273 L 368,273 L 368,272 L 371,269 L 371,268 L 375,264 L 375,263 L 396,242 L 397,242 L 401,238 L 402,238 L 409,232 L 410,232 L 412,230 L 413,230 L 418,226 L 421,225 L 423,223 L 424,223 L 425,222 L 426,222 L 427,221 L 428,221 L 429,220 L 432,219 L 434,217 L 435,217 L 436,216 L 437,216 L 438,215 L 439,215 L 444,212 L 446,212 L 451,209 L 453,209 L 456,207 L 458,207 L 461,205 L 463,205 L 464,204 L 466,204 L 467,203 L 469,203 L 470,202 L 472,202 L 473,201 L 476,201 L 477,200 L 480,200 L 481,199 L 484,199 L 485,198 L 488,198 L 489,197 L 494,197 L 495,196 L 500,196 L 501,195 L 509,195 L 510,194 L 556,194 L 557,195 L 564,195 L 565,196 L 569,196 L 570,197 L 574,197 L 575,198 L 578,198 L 579,199 L 581,199 L 582,200 L 584,200 L 585,201 L 587,201 L 590,203 L 592,203 L 593,204 L 594,204 L 595,205 L 596,205 L 597,206 L 598,206 L 599,207 L 600,207 L 601,208 L 602,208 L 603,209 L 606,210 L 608,212 L 611,213 L 613,215 L 614,215 L 616,217 L 617,217 L 620,220 L 621,220 L 625,224 L 626,224 L 643,241 L 643,242 L 646,245 L 646,246 L 650,250 L 650,251 L 654,256 L 655,259 L 657,261 L 657,262 L 658,263 L 658,264 L 659,265 L 659,266 L 660,267 L 660,268 L 661,269 L 661,270 L 662,271 L 662,272 L 665,277 L 665,279 L 667,282 L 667,284 L 668,285 L 668,287 L 669,288 L 669,290 L 670,291 L 670,294 L 671,295 L 671,298 L 672,299 L 672,303 L 673,304 L 673,309 L 674,310 L 674,321 L 675,322 L 675,333 L 674,334 L 674,344 L 673,345 L 673,350 L 672,351 L 672,355 L 671,356 L 671,359 L 670,360 L 670,362 L 669,363 L 669,365 L 668,366 L 668,368 L 666,371 L 666,373 L 664,376 L 664,378 L 663,379 L 663,380 L 661,382 L 661,384 L 659,386 L 659,387 L 658,388 L 658,389 L 656,391 L 655,394 L 652,397 L 652,398 L 650,400 L 650,401 L 647,404 L 647,405 L 629,423 L 628,423 L 623,428 L 622,428 L 620,430 L 619,430 L 616,433 L 615,433 L 613,435 L 610,436 L 608,438 L 607,438 L 606,439 L 605,439 L 604,440 L 603,440 L 602,441 L 601,441 L 600,442 L 599,442 L 594,445 L 592,445 L 589,447 L 587,447 L 586,448 L 584,448 L 583,449 L 581,449 L 580,450 L 578,450 L 577,451 L 574,451 L 573,452 L 570,452 L 569,453 L 566,453 L 565,454 L 559,454 L 558,455 L 550,455 L 549,456 L 185,456 L 184,457 L 183,456 L 166,456 L 165,455 L 159,455 L 158,454 L 154,454 L 153,453 L 150,453 L 149,452 L 147,452 L 146,451 L 143,451 L 142,450 L 140,450 L 139,449 L 137,449 L 132,446 L 130,446 L 129,445 L 128,445 L 127,444 L 126,444 L 125,443 L 124,443 L 123,442 L 122,442 L 121,441 L 118,440 L 116,438 L 113,437 L 111,435 L 110,435 L 108,433 L 107,433 L 104,430 L 103,430 L 98,425 L 97,425 L 82,410 L 82,409 L 78,405 L 78,404 L 75,401 L 75,400 L 71,395 L 71,394 L 70,393 L 69,390 L 67,388 L 67,386 L 66,385 L 66,384 L 65,383 L 65,382 L 62,377 L 62,375 L 61,374 L 61,372 L 59,369 L 59,366 L 58,365 L 58,363 L 57,362 L 57,359 L 56,358 L 56,354 L 55,353 L 55,347 L 54,346 Z"/>
      <path class="ai-owl-beak" fill="var(--ai-owl-ink,#363B57)" d="M 331,352 L 325,358 L 325,360 L 324,361 L 324,371 L 325,372 L 325,373 L 326,374 L 327,377 L 329,379 L 329,380 L 331,382 L 331,383 L 333,385 L 333,386 L 337,391 L 337,392 L 338,393 L 338,394 L 340,396 L 341,399 L 343,401 L 343,402 L 345,404 L 345,405 L 347,407 L 347,408 L 349,410 L 349,411 L 351,413 L 351,414 L 355,418 L 356,418 L 359,420 L 361,420 L 362,421 L 367,421 L 368,420 L 370,420 L 371,419 L 372,419 L 378,413 L 378,412 L 380,410 L 381,407 L 383,405 L 383,404 L 385,402 L 385,401 L 387,399 L 387,398 L 389,396 L 389,395 L 391,393 L 391,392 L 393,390 L 393,389 L 395,387 L 395,386 L 397,384 L 397,383 L 401,378 L 402,375 L 404,373 L 404,371 L 405,370 L 405,361 L 404,360 L 404,358 L 401,355 L 401,354 L 400,354 L 398,352 L 397,352 L 394,350 L 335,350 L 334,351 Z"/>
      <g class="ai-owl-eyes" fill="var(--ai-owl-ink,#363B57)"><circle cx="203" cy="326" r="46"/><circle cx="187" cy="310" r="13" fill="#fff" opacity=".9"/><circle cx="526" cy="326" r="46"/><circle cx="542" cy="310" r="13" fill="#fff" opacity=".9"/></g></g>
      </g>
    </g>
  </svg>
  <svg class="ai-ico-close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>
</button>

<div class="ai-panel" id="ai-panel" hidden>
  <div class="ai-head">
    <span class="ai-avatar" aria-hidden="true"><svg viewBox="5.5 36.5 236 190" fill="none" aria-hidden="true"> <g transform="translate(12.0000 38.4975) scale(0.294416)"> <g transform="translate(29.3200 0) scale(0.920 1)"> <g fill="currentColor"><g><path d="M 114.0,120.0 L 159.2,58.1 Q 168.0,46.0 176.8,58.1 L 222.0,120.0 Z"/></g><g><path d="M 619,120.0 L 573.8,58.1 Q 565,46.0 556.2,58.1 L 511,120.0 Z"/></g></g> <path fill="currentColor" d="M 10,240 L 10,243 L 9,244 L 9,247 L 8,248 L 8,252 L 7,253 L 7,257 L 6,258 L 6,264 L 5,265 L 5,275 L 4,276 L 4,372 L 5,373 L 5,381 L 6,382 L 6,386 L 7,387 L 7,391 L 8,392 L 8,395 L 9,396 L 9,398 L 10,399 L 10,402 L 11,403 L 11,405 L 12,406 L 12,408 L 14,411 L 14,413 L 16,416 L 16,418 L 17,419 L 17,420 L 18,421 L 18,422 L 19,423 L 19,424 L 20,425 L 20,426 L 21,427 L 21,428 L 22,429 L 22,430 L 23,431 L 23,432 L 24,433 L 24,434 L 25,435 L 25,436 L 26,437 L 27,440 L 29,442 L 30,445 L 32,447 L 32,448 L 34,450 L 34,451 L 36,453 L 36,454 L 38,456 L 38,457 L 42,461 L 42,462 L 46,466 L 46,467 L 62,483 L 63,483 L 72,491 L 73,491 L 75,493 L 76,493 L 78,495 L 79,495 L 81,497 L 82,497 L 87,501 L 88,501 L 89,502 L 92,503 L 94,505 L 95,505 L 96,506 L 97,506 L 98,507 L 99,507 L 100,508 L 101,508 L 106,511 L 108,511 L 111,513 L 113,513 L 116,515 L 118,515 L 119,516 L 121,516 L 122,517 L 124,517 L 125,518 L 127,518 L 128,519 L 131,519 L 132,520 L 135,520 L 136,521 L 140,521 L 141,522 L 144,522 L 145,523 L 150,523 L 151,524 L 159,524 L 160,525 L 171,525 L 172,526 L 196,526 L 197,527 L 197,586 L 198,587 L 198,590 L 199,591 L 200,594 L 206,600 L 207,600 L 210,602 L 212,602 L 213,603 L 221,603 L 222,602 L 225,602 L 226,601 L 227,601 L 229,599 L 230,599 L 233,596 L 234,596 L 237,593 L 238,593 L 241,590 L 242,590 L 246,586 L 247,586 L 254,580 L 255,580 L 257,578 L 258,578 L 261,575 L 262,575 L 265,572 L 266,572 L 270,568 L 271,568 L 273,566 L 274,566 L 277,563 L 278,563 L 285,557 L 286,557 L 288,555 L 289,555 L 292,552 L 293,552 L 296,549 L 297,549 L 300,546 L 301,546 L 304,543 L 305,543 L 308,540 L 309,540 L 312,537 L 313,537 L 316,534 L 317,534 L 320,531 L 321,531 L 323,529 L 324,529 L 327,526 L 328,526 L 329,525 L 577,525 L 578,524 L 585,524 L 586,523 L 591,523 L 592,522 L 595,522 L 596,521 L 600,521 L 601,520 L 604,520 L 605,519 L 607,519 L 608,518 L 610,518 L 611,517 L 613,517 L 616,515 L 618,515 L 619,514 L 621,514 L 624,512 L 626,512 L 627,511 L 628,511 L 629,510 L 630,510 L 631,509 L 632,509 L 633,508 L 634,508 L 635,507 L 636,507 L 637,506 L 640,505 L 642,503 L 643,503 L 644,502 L 645,502 L 647,500 L 650,499 L 652,497 L 653,497 L 655,495 L 656,495 L 658,493 L 659,493 L 662,490 L 663,490 L 667,486 L 668,486 L 674,480 L 675,480 L 685,470 L 685,469 L 692,462 L 692,461 L 696,457 L 696,456 L 698,454 L 698,453 L 701,450 L 702,447 L 706,442 L 706,441 L 707,440 L 707,439 L 708,438 L 709,435 L 711,433 L 711,432 L 713,429 L 713,427 L 714,426 L 714,425 L 717,420 L 717,418 L 718,417 L 718,415 L 720,412 L 720,410 L 721,409 L 721,407 L 722,406 L 722,404 L 723,403 L 723,400 L 724,399 L 724,396 L 725,395 L 725,391 L 726,390 L 726,386 L 727,385 L 727,379 L 728,378 L 728,360 L 729,359 L 728,358 L 728,355 L 729,354 L 729,346 L 728,345 L 729,344 L 729,341 L 728,340 L 729,339 L 728,338 L 728,329 L 729,328 L 729,326 L 728,325 L 728,321 L 729,320 L 729,317 L 728,316 L 728,310 L 729,309 L 728,308 L 729,307 L 728,306 L 728,305 L 729,304 L 729,298 L 728,297 L 728,278 L 727,277 L 727,271 L 726,270 L 726,264 L 725,263 L 725,259 L 724,258 L 724,254 L 723,253 L 723,250 L 722,249 L 722,247 L 721,246 L 721,244 L 720,243 L 720,241 L 719,240 L 719,238 L 717,235 L 717,233 L 716,232 L 716,230 L 713,225 L 713,223 L 712,222 L 712,221 L 709,216 L 709,214 L 708,213 L 708,212 L 707,211 L 707,210 L 706,209 L 706,208 L 705,207 L 705,206 L 704,205 L 704,204 L 703,203 L 702,200 L 700,198 L 700,197 L 699,196 L 698,193 L 696,191 L 695,188 L 693,186 L 693,185 L 691,183 L 691,182 L 689,180 L 689,179 L 683,172 L 683,171 L 677,165 L 677,164 L 658,145 L 657,145 L 648,137 L 647,137 L 640,131 L 639,131 L 637,129 L 636,129 L 634,127 L 633,127 L 628,123 L 627,123 L 626,122 L 623,121 L 621,119 L 620,119 L 619,118 L 616,117 L 614,115 L 612,115 L 611,114 L 610,114 L 609,113 L 608,113 L 607,112 L 606,112 L 601,109 L 599,109 L 596,107 L 594,107 L 593,106 L 591,106 L 588,104 L 586,104 L 585,103 L 583,103 L 582,102 L 579,102 L 578,101 L 575,101 L 574,100 L 572,100 L 571,99 L 567,99 L 566,98 L 562,98 L 561,97 L 555,97 L 554,96 L 547,96 L 546,95 L 538,95 L 537,94 L 197,94 L 196,95 L 185,95 L 184,96 L 176,96 L 175,97 L 170,97 L 169,98 L 165,98 L 164,99 L 160,99 L 159,100 L 156,100 L 155,101 L 153,101 L 152,102 L 149,102 L 148,103 L 146,103 L 145,104 L 143,104 L 142,105 L 140,105 L 139,106 L 137,106 L 136,107 L 135,107 L 134,108 L 132,108 L 129,110 L 127,110 L 126,111 L 125,111 L 120,114 L 118,114 L 117,115 L 114,116 L 112,118 L 111,118 L 110,119 L 109,119 L 108,120 L 105,121 L 103,123 L 100,124 L 98,126 L 97,126 L 95,128 L 94,128 L 92,130 L 91,130 L 88,133 L 87,133 L 84,136 L 83,136 L 80,139 L 79,139 L 73,145 L 72,145 L 62,155 L 61,155 L 61,156 L 60,157 L 59,157 L 59,158 L 50,167 L 50,168 L 45,173 L 45,174 L 42,177 L 42,178 L 40,180 L 40,181 L 37,184 L 37,185 L 35,187 L 34,190 L 30,195 L 29,198 L 27,200 L 27,201 L 26,202 L 26,203 L 25,204 L 25,205 L 24,206 L 24,207 L 23,208 L 23,209 L 22,210 L 22,211 L 21,212 L 21,213 L 18,218 L 18,220 L 16,223 L 16,225 L 14,228 L 14,230 L 13,231 L 13,233 L 12,234 L 12,236 L 11,237 L 11,239 Z"/> <g transform="translate(2 0)"><path fill="#fff" d="M 54,318 L 55,317 L 55,311 L 56,310 L 56,305 L 57,304 L 57,301 L 58,300 L 58,298 L 59,297 L 59,295 L 60,294 L 60,292 L 61,291 L 61,289 L 62,288 L 62,286 L 65,281 L 65,279 L 66,278 L 66,277 L 67,276 L 67,275 L 68,274 L 68,273 L 69,272 L 70,269 L 72,267 L 73,264 L 75,262 L 76,259 L 78,257 L 78,256 L 82,252 L 82,251 L 85,248 L 85,247 L 101,231 L 102,231 L 106,227 L 107,227 L 110,224 L 111,224 L 113,222 L 114,222 L 116,220 L 117,220 L 122,216 L 123,216 L 124,215 L 125,215 L 126,214 L 127,214 L 128,213 L 129,213 L 130,212 L 131,212 L 132,211 L 133,211 L 134,210 L 135,210 L 140,207 L 142,207 L 145,205 L 147,205 L 148,204 L 150,204 L 153,202 L 155,202 L 156,201 L 159,201 L 160,200 L 162,200 L 163,199 L 166,199 L 167,198 L 170,198 L 171,197 L 175,197 L 176,196 L 181,196 L 182,195 L 190,195 L 191,194 L 234,194 L 235,195 L 243,195 L 244,196 L 249,196 L 250,197 L 254,197 L 255,198 L 258,198 L 259,199 L 262,199 L 263,200 L 266,200 L 267,201 L 269,201 L 270,202 L 272,202 L 275,204 L 277,204 L 278,205 L 280,205 L 283,207 L 285,207 L 286,208 L 287,208 L 288,209 L 289,209 L 290,210 L 291,210 L 292,211 L 293,211 L 294,212 L 295,212 L 296,213 L 297,213 L 298,214 L 299,214 L 300,215 L 301,215 L 302,216 L 303,216 L 304,217 L 307,218 L 309,220 L 312,221 L 314,223 L 315,223 L 317,225 L 318,225 L 320,227 L 321,227 L 324,230 L 325,230 L 327,232 L 328,232 L 333,237 L 334,237 L 340,243 L 341,243 L 353,255 L 353,256 L 359,262 L 359,263 L 363,267 L 363,268 L 366,271 L 366,272 L 367,273 L 368,273 L 368,272 L 371,269 L 371,268 L 375,264 L 375,263 L 396,242 L 397,242 L 401,238 L 402,238 L 409,232 L 410,232 L 412,230 L 413,230 L 418,226 L 421,225 L 423,223 L 424,223 L 425,222 L 426,222 L 427,221 L 428,221 L 429,220 L 432,219 L 434,217 L 435,217 L 436,216 L 437,216 L 438,215 L 439,215 L 444,212 L 446,212 L 451,209 L 453,209 L 456,207 L 458,207 L 461,205 L 463,205 L 464,204 L 466,204 L 467,203 L 469,203 L 470,202 L 472,202 L 473,201 L 476,201 L 477,200 L 480,200 L 481,199 L 484,199 L 485,198 L 488,198 L 489,197 L 494,197 L 495,196 L 500,196 L 501,195 L 509,195 L 510,194 L 556,194 L 557,195 L 564,195 L 565,196 L 569,196 L 570,197 L 574,197 L 575,198 L 578,198 L 579,199 L 581,199 L 582,200 L 584,200 L 585,201 L 587,201 L 590,203 L 592,203 L 593,204 L 594,204 L 595,205 L 596,205 L 597,206 L 598,206 L 599,207 L 600,207 L 601,208 L 602,208 L 603,209 L 606,210 L 608,212 L 611,213 L 613,215 L 614,215 L 616,217 L 617,217 L 620,220 L 621,220 L 625,224 L 626,224 L 643,241 L 643,242 L 646,245 L 646,246 L 650,250 L 650,251 L 654,256 L 655,259 L 657,261 L 657,262 L 658,263 L 658,264 L 659,265 L 659,266 L 660,267 L 660,268 L 661,269 L 661,270 L 662,271 L 662,272 L 665,277 L 665,279 L 667,282 L 667,284 L 668,285 L 668,287 L 669,288 L 669,290 L 670,291 L 670,294 L 671,295 L 671,298 L 672,299 L 672,303 L 673,304 L 673,309 L 674,310 L 674,321 L 675,322 L 675,333 L 674,334 L 674,344 L 673,345 L 673,350 L 672,351 L 672,355 L 671,356 L 671,359 L 670,360 L 670,362 L 669,363 L 669,365 L 668,366 L 668,368 L 666,371 L 666,373 L 664,376 L 664,378 L 663,379 L 663,380 L 661,382 L 661,384 L 659,386 L 659,387 L 658,388 L 658,389 L 656,391 L 655,394 L 652,397 L 652,398 L 650,400 L 650,401 L 647,404 L 647,405 L 629,423 L 628,423 L 623,428 L 622,428 L 620,430 L 619,430 L 616,433 L 615,433 L 613,435 L 610,436 L 608,438 L 607,438 L 606,439 L 605,439 L 604,440 L 603,440 L 602,441 L 601,441 L 600,442 L 599,442 L 594,445 L 592,445 L 589,447 L 587,447 L 586,448 L 584,448 L 583,449 L 581,449 L 580,450 L 578,450 L 577,451 L 574,451 L 573,452 L 570,452 L 569,453 L 566,453 L 565,454 L 559,454 L 558,455 L 550,455 L 549,456 L 185,456 L 184,457 L 183,456 L 166,456 L 165,455 L 159,455 L 158,454 L 154,454 L 153,453 L 150,453 L 149,452 L 147,452 L 146,451 L 143,451 L 142,450 L 140,450 L 139,449 L 137,449 L 132,446 L 130,446 L 129,445 L 128,445 L 127,444 L 126,444 L 125,443 L 124,443 L 123,442 L 122,442 L 121,441 L 118,440 L 116,438 L 113,437 L 111,435 L 110,435 L 108,433 L 107,433 L 104,430 L 103,430 L 98,425 L 97,425 L 82,410 L 82,409 L 78,405 L 78,404 L 75,401 L 75,400 L 71,395 L 71,394 L 70,393 L 69,390 L 67,388 L 67,386 L 66,385 L 66,384 L 65,383 L 65,382 L 62,377 L 62,375 L 61,374 L 61,372 L 59,369 L 59,366 L 58,365 L 58,363 L 57,362 L 57,359 L 56,358 L 56,354 L 55,353 L 55,347 L 54,346 Z"/> <path fill="currentColor" d="M 331,352 L 325,358 L 325,360 L 324,361 L 324,371 L 325,372 L 325,373 L 326,374 L 327,377 L 329,379 L 329,380 L 331,382 L 331,383 L 333,385 L 333,386 L 337,391 L 337,392 L 338,393 L 338,394 L 340,396 L 341,399 L 343,401 L 343,402 L 345,404 L 345,405 L 347,407 L 347,408 L 349,410 L 349,411 L 351,413 L 351,414 L 355,418 L 356,418 L 359,420 L 361,420 L 362,421 L 367,421 L 368,420 L 370,420 L 371,419 L 372,419 L 378,413 L 378,412 L 380,410 L 381,407 L 383,405 L 383,404 L 385,402 L 385,401 L 387,399 L 387,398 L 389,396 L 389,395 L 391,393 L 391,392 L 393,390 L 393,389 L 395,387 L 395,386 L 397,384 L 397,383 L 401,378 L 402,375 L 404,373 L 404,371 L 405,370 L 405,361 L 404,360 L 404,358 L 401,355 L 401,354 L 400,354 L 398,352 L 397,352 L 394,350 L 335,350 L 334,351 Z"/> <g fill="currentColor"><circle cx="203" cy="326" r="46"/><circle cx="187" cy="310" r="13" fill="#fff" opacity=".9"/><circle cx="526" cy="326" r="46"/><circle cx="542" cy="310" r="13" fill="#fff" opacity=".9"/></g></g> </g> </g> </svg></span>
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
.ai-composer textarea{flex:1;resize:none;font:inherit;font-size:13px;color:var(--ink);background:#fff;border:1px solid var(--rule-strong);border-radius:11px;padding:8px 11px;line-height:1.5;max-height:92px;font-family:inherit}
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
      + '<svg viewBox="5.5 36.5 236 190" fill="none" aria-hidden="true"> <g transform="translate(12.0000 38.4975) scale(0.294416)"> <g transform="translate(29.3200 0) scale(0.920 1)"> <g fill="currentColor"><path d="M 114.0,120.0 L 159.2,58.1 Q 168.0,46.0 176.8,58.1 L 222.0,120.0 Z"/><path d="M 619,120.0 L 573.8,58.1 Q 565,46.0 556.2,58.1 L 511,120.0 Z"/></g></g> <path fill="currentColor" d="M 10,240 L 10,243 L 9,244 L 9,247 L 8,248 L 8,252 L 7,253 L 7,257 L 6,258 L 6,264 L 5,265 L 5,275 L 4,276 L 4,372 L 5,373 L 5,381 L 6,382 L 6,386 L 7,387 L 7,391 L 8,392 L 8,395 L 9,396 L 9,398 L 10,399 L 10,402 L 11,403 L 11,405 L 12,406 L 12,408 L 14,411 L 14,413 L 16,416 L 16,418 L 17,419 L 17,420 L 18,421 L 18,422 L 19,423 L 19,424 L 20,425 L 20,426 L 21,427 L 21,428 L 22,429 L 22,430 L 23,431 L 23,432 L 24,433 L 24,434 L 25,435 L 25,436 L 26,437 L 27,440 L 29,442 L 30,445 L 32,447 L 32,448 L 34,450 L 34,451 L 36,453 L 36,454 L 38,456 L 38,457 L 42,461 L 42,462 L 46,466 L 46,467 L 62,483 L 63,483 L 72,491 L 73,491 L 75,493 L 76,493 L 78,495 L 79,495 L 81,497 L 82,497 L 87,501 L 88,501 L 89,502 L 92,503 L 94,505 L 95,505 L 96,506 L 97,506 L 98,507 L 99,507 L 100,508 L 101,508 L 106,511 L 108,511 L 111,513 L 113,513 L 116,515 L 118,515 L 119,516 L 121,516 L 122,517 L 124,517 L 125,518 L 127,518 L 128,519 L 131,519 L 132,520 L 135,520 L 136,521 L 140,521 L 141,522 L 144,522 L 145,523 L 150,523 L 151,524 L 159,524 L 160,525 L 171,525 L 172,526 L 196,526 L 197,527 L 197,586 L 198,587 L 198,590 L 199,591 L 200,594 L 206,600 L 207,600 L 210,602 L 212,602 L 213,603 L 221,603 L 222,602 L 225,602 L 226,601 L 227,601 L 229,599 L 230,599 L 233,596 L 234,596 L 237,593 L 238,593 L 241,590 L 242,590 L 246,586 L 247,586 L 254,580 L 255,580 L 257,578 L 258,578 L 261,575 L 262,575 L 265,572 L 266,572 L 270,568 L 271,568 L 273,566 L 274,566 L 277,563 L 278,563 L 285,557 L 286,557 L 288,555 L 289,555 L 292,552 L 293,552 L 296,549 L 297,549 L 300,546 L 301,546 L 304,543 L 305,543 L 308,540 L 309,540 L 312,537 L 313,537 L 316,534 L 317,534 L 320,531 L 321,531 L 323,529 L 324,529 L 327,526 L 328,526 L 329,525 L 577,525 L 578,524 L 585,524 L 586,523 L 591,523 L 592,522 L 595,522 L 596,521 L 600,521 L 601,520 L 604,520 L 605,519 L 607,519 L 608,518 L 610,518 L 611,517 L 613,517 L 616,515 L 618,515 L 619,514 L 621,514 L 624,512 L 626,512 L 627,511 L 628,511 L 629,510 L 630,510 L 631,509 L 632,509 L 633,508 L 634,508 L 635,507 L 636,507 L 637,506 L 640,505 L 642,503 L 643,503 L 644,502 L 645,502 L 647,500 L 650,499 L 652,497 L 653,497 L 655,495 L 656,495 L 658,493 L 659,493 L 662,490 L 663,490 L 667,486 L 668,486 L 674,480 L 675,480 L 685,470 L 685,469 L 692,462 L 692,461 L 696,457 L 696,456 L 698,454 L 698,453 L 701,450 L 702,447 L 706,442 L 706,441 L 707,440 L 707,439 L 708,438 L 709,435 L 711,433 L 711,432 L 713,429 L 713,427 L 714,426 L 714,425 L 717,420 L 717,418 L 718,417 L 718,415 L 720,412 L 720,410 L 721,409 L 721,407 L 722,406 L 722,404 L 723,403 L 723,400 L 724,399 L 724,396 L 725,395 L 725,391 L 726,390 L 726,386 L 727,385 L 727,379 L 728,378 L 728,360 L 729,359 L 728,358 L 728,355 L 729,354 L 729,346 L 728,345 L 729,344 L 729,341 L 728,340 L 729,339 L 728,338 L 728,329 L 729,328 L 729,326 L 728,325 L 728,321 L 729,320 L 729,317 L 728,316 L 728,310 L 729,309 L 728,308 L 729,307 L 728,306 L 728,305 L 729,304 L 729,298 L 728,297 L 728,278 L 727,277 L 727,271 L 726,270 L 726,264 L 725,263 L 725,259 L 724,258 L 724,254 L 723,253 L 723,250 L 722,249 L 722,247 L 721,246 L 721,244 L 720,243 L 720,241 L 719,240 L 719,238 L 717,235 L 717,233 L 716,232 L 716,230 L 713,225 L 713,223 L 712,222 L 712,221 L 709,216 L 709,214 L 708,213 L 708,212 L 707,211 L 707,210 L 706,209 L 706,208 L 705,207 L 705,206 L 704,205 L 704,204 L 703,203 L 702,200 L 700,198 L 700,197 L 699,196 L 698,193 L 696,191 L 695,188 L 693,186 L 693,185 L 691,183 L 691,182 L 689,180 L 689,179 L 683,172 L 683,171 L 677,165 L 677,164 L 658,145 L 657,145 L 648,137 L 647,137 L 640,131 L 639,131 L 637,129 L 636,129 L 634,127 L 633,127 L 628,123 L 627,123 L 626,122 L 623,121 L 621,119 L 620,119 L 619,118 L 616,117 L 614,115 L 612,115 L 611,114 L 610,114 L 609,113 L 608,113 L 607,112 L 606,112 L 601,109 L 599,109 L 596,107 L 594,107 L 593,106 L 591,106 L 588,104 L 586,104 L 585,103 L 583,103 L 582,102 L 579,102 L 578,101 L 575,101 L 574,100 L 572,100 L 571,99 L 567,99 L 566,98 L 562,98 L 561,97 L 555,97 L 554,96 L 547,96 L 546,95 L 538,95 L 537,94 L 197,94 L 196,95 L 185,95 L 184,96 L 176,96 L 175,97 L 170,97 L 169,98 L 165,98 L 164,99 L 160,99 L 159,100 L 156,100 L 155,101 L 153,101 L 152,102 L 149,102 L 148,103 L 146,103 L 145,104 L 143,104 L 142,105 L 140,105 L 139,106 L 137,106 L 136,107 L 135,107 L 134,108 L 132,108 L 129,110 L 127,110 L 126,111 L 125,111 L 120,114 L 118,114 L 117,115 L 114,116 L 112,118 L 111,118 L 110,119 L 109,119 L 108,120 L 105,121 L 103,123 L 100,124 L 98,126 L 97,126 L 95,128 L 94,128 L 92,130 L 91,130 L 88,133 L 87,133 L 84,136 L 83,136 L 80,139 L 79,139 L 73,145 L 72,145 L 62,155 L 61,155 L 61,156 L 60,157 L 59,157 L 59,158 L 50,167 L 50,168 L 45,173 L 45,174 L 42,177 L 42,178 L 40,180 L 40,181 L 37,184 L 37,185 L 35,187 L 34,190 L 30,195 L 29,198 L 27,200 L 27,201 L 26,202 L 26,203 L 25,204 L 25,205 L 24,206 L 24,207 L 23,208 L 23,209 L 22,210 L 22,211 L 21,212 L 21,213 L 18,218 L 18,220 L 16,223 L 16,225 L 14,228 L 14,230 L 13,231 L 13,233 L 12,234 L 12,236 L 11,237 L 11,239 Z"/> <g transform="translate(2 0)"><path fill="#fff" d="M 54,318 L 55,317 L 55,311 L 56,310 L 56,305 L 57,304 L 57,301 L 58,300 L 58,298 L 59,297 L 59,295 L 60,294 L 60,292 L 61,291 L 61,289 L 62,288 L 62,286 L 65,281 L 65,279 L 66,278 L 66,277 L 67,276 L 67,275 L 68,274 L 68,273 L 69,272 L 70,269 L 72,267 L 73,264 L 75,262 L 76,259 L 78,257 L 78,256 L 82,252 L 82,251 L 85,248 L 85,247 L 101,231 L 102,231 L 106,227 L 107,227 L 110,224 L 111,224 L 113,222 L 114,222 L 116,220 L 117,220 L 122,216 L 123,216 L 124,215 L 125,215 L 126,214 L 127,214 L 128,213 L 129,213 L 130,212 L 131,212 L 132,211 L 133,211 L 134,210 L 135,210 L 140,207 L 142,207 L 145,205 L 147,205 L 148,204 L 150,204 L 153,202 L 155,202 L 156,201 L 159,201 L 160,200 L 162,200 L 163,199 L 166,199 L 167,198 L 170,198 L 171,197 L 175,197 L 176,196 L 181,196 L 182,195 L 190,195 L 191,194 L 234,194 L 235,195 L 243,195 L 244,196 L 249,196 L 250,197 L 254,197 L 255,198 L 258,198 L 259,199 L 262,199 L 263,200 L 266,200 L 267,201 L 269,201 L 270,202 L 272,202 L 275,204 L 277,204 L 278,205 L 280,205 L 283,207 L 285,207 L 286,208 L 287,208 L 288,209 L 289,209 L 290,210 L 291,210 L 292,211 L 293,211 L 294,212 L 295,212 L 296,213 L 297,213 L 298,214 L 299,214 L 300,215 L 301,215 L 302,216 L 303,216 L 304,217 L 307,218 L 309,220 L 312,221 L 314,223 L 315,223 L 317,225 L 318,225 L 320,227 L 321,227 L 324,230 L 325,230 L 327,232 L 328,232 L 333,237 L 334,237 L 340,243 L 341,243 L 353,255 L 353,256 L 359,262 L 359,263 L 363,267 L 363,268 L 366,271 L 366,272 L 367,273 L 368,273 L 368,272 L 371,269 L 371,268 L 375,264 L 375,263 L 396,242 L 397,242 L 401,238 L 402,238 L 409,232 L 410,232 L 412,230 L 413,230 L 418,226 L 421,225 L 423,223 L 424,223 L 425,222 L 426,222 L 427,221 L 428,221 L 429,220 L 432,219 L 434,217 L 435,217 L 436,216 L 437,216 L 438,215 L 439,215 L 444,212 L 446,212 L 451,209 L 453,209 L 456,207 L 458,207 L 461,205 L 463,205 L 464,204 L 466,204 L 467,203 L 469,203 L 470,202 L 472,202 L 473,201 L 476,201 L 477,200 L 480,200 L 481,199 L 484,199 L 485,198 L 488,198 L 489,197 L 494,197 L 495,196 L 500,196 L 501,195 L 509,195 L 510,194 L 556,194 L 557,195 L 564,195 L 565,196 L 569,196 L 570,197 L 574,197 L 575,198 L 578,198 L 579,199 L 581,199 L 582,200 L 584,200 L 585,201 L 587,201 L 590,203 L 592,203 L 593,204 L 594,204 L 595,205 L 596,205 L 597,206 L 598,206 L 599,207 L 600,207 L 601,208 L 602,208 L 603,209 L 606,210 L 608,212 L 611,213 L 613,215 L 614,215 L 616,217 L 617,217 L 620,220 L 621,220 L 625,224 L 626,224 L 643,241 L 643,242 L 646,245 L 646,246 L 650,250 L 650,251 L 654,256 L 655,259 L 657,261 L 657,262 L 658,263 L 658,264 L 659,265 L 659,266 L 660,267 L 660,268 L 661,269 L 661,270 L 662,271 L 662,272 L 665,277 L 665,279 L 667,282 L 667,284 L 668,285 L 668,287 L 669,288 L 669,290 L 670,291 L 670,294 L 671,295 L 671,298 L 672,299 L 672,303 L 673,304 L 673,309 L 674,310 L 674,321 L 675,322 L 675,333 L 674,334 L 674,344 L 673,345 L 673,350 L 672,351 L 672,355 L 671,356 L 671,359 L 670,360 L 670,362 L 669,363 L 669,365 L 668,366 L 668,368 L 666,371 L 666,373 L 664,376 L 664,378 L 663,379 L 663,380 L 661,382 L 661,384 L 659,386 L 659,387 L 658,388 L 658,389 L 656,391 L 655,394 L 652,397 L 652,398 L 650,400 L 650,401 L 647,404 L 647,405 L 629,423 L 628,423 L 623,428 L 622,428 L 620,430 L 619,430 L 616,433 L 615,433 L 613,435 L 610,436 L 608,438 L 607,438 L 606,439 L 605,439 L 604,440 L 603,440 L 602,441 L 601,441 L 600,442 L 599,442 L 594,445 L 592,445 L 589,447 L 587,447 L 586,448 L 584,448 L 583,449 L 581,449 L 580,450 L 578,450 L 577,451 L 574,451 L 573,452 L 570,452 L 569,453 L 566,453 L 565,454 L 559,454 L 558,455 L 550,455 L 549,456 L 185,456 L 184,457 L 183,456 L 166,456 L 165,455 L 159,455 L 158,454 L 154,454 L 153,453 L 150,453 L 149,452 L 147,452 L 146,451 L 143,451 L 142,450 L 140,450 L 139,449 L 137,449 L 132,446 L 130,446 L 129,445 L 128,445 L 127,444 L 126,444 L 125,443 L 124,443 L 123,442 L 122,442 L 121,441 L 118,440 L 116,438 L 113,437 L 111,435 L 110,435 L 108,433 L 107,433 L 104,430 L 103,430 L 98,425 L 97,425 L 82,410 L 82,409 L 78,405 L 78,404 L 75,401 L 75,400 L 71,395 L 71,394 L 70,393 L 69,390 L 67,388 L 67,386 L 66,385 L 66,384 L 65,383 L 65,382 L 62,377 L 62,375 L 61,374 L 61,372 L 59,369 L 59,366 L 58,365 L 58,363 L 57,362 L 57,359 L 56,358 L 56,354 L 55,353 L 55,347 L 54,346 Z"/> <path fill="currentColor" d="M 331,352 L 325,358 L 325,360 L 324,361 L 324,371 L 325,372 L 325,373 L 326,374 L 327,377 L 329,379 L 329,380 L 331,382 L 331,383 L 333,385 L 333,386 L 337,391 L 337,392 L 338,393 L 338,394 L 340,396 L 341,399 L 343,401 L 343,402 L 345,404 L 345,405 L 347,407 L 347,408 L 349,410 L 349,411 L 351,413 L 351,414 L 355,418 L 356,418 L 359,420 L 361,420 L 362,421 L 367,421 L 368,420 L 370,420 L 371,419 L 372,419 L 378,413 L 378,412 L 380,410 L 381,407 L 383,405 L 383,404 L 385,402 L 385,401 L 387,399 L 387,398 L 389,396 L 389,395 L 391,393 L 391,392 L 393,390 L 393,389 L 395,387 L 395,386 L 397,384 L 397,383 L 401,378 L 402,375 L 404,373 L 404,371 L 405,370 L 405,361 L 404,360 L 404,358 L 401,355 L 401,354 L 400,354 L 398,352 L 397,352 L 394,350 L 335,350 L 334,351 Z"/> <g fill="currentColor"><circle cx="203" cy="326" r="46"/><circle cx="187" cy="310" r="13" fill="#fff" opacity=".9"/><circle cx="526" cy="326" r="46"/><circle cx="542" cy="310" r="13" fill="#fff" opacity=".9"/></g></g> </g> </g> </svg></span>'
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
    input.style.height = Math.min(input.scrollHeight, 92) + 'px';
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
