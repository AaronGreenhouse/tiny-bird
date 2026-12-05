# Tiny bird: reference drawings

Part of the `cockatiel-series` skill ("Tiny bird" series). These are the SVG groups to paste and reuse (the cockatiel, the man, the girl, the mother, the older brother, the sister, the boy and the home office computer). Never redraw a character from scratch; take its group from here, then move, scale, rotate or repose it with transforms. The written rules for each character (colours, proportions, expressions) are in SKILL.md.

## The cockatiel, side view (default)

Reference drawing: the bird asleep, sitting with its feet at about y=905, in a 1080x1080 viewBox. Reuse this group and move or scale it with a `transform` on the `<g>`. Do not redraw the bird from scratch.

```svg
<g id="cockatiel">
<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"/>
<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"/>
<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"/>
<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"/>
<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"/>
<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"/>
<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"/>
<ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"/>
<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"/>
<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"/>
<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"/>
<circle cx="310" cy="645" r="62" fill="#f4f4f2"/>
<path d="M 314 640 Q 330 652 346 640" stroke="#2b2e35" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"/>
</g>
```

New poses (flying, walking, eating and so on) are fine. Keep the same parts, colours and head-to-body proportion (head radius is about half the body's width), and keep the crest as three swept-back feathers.

## The cockatiel, head-on view (from canonical image #5)

She is drawn in side profile by default. When a pose needs her facing the viewer (a territorial display, for example), use this front-view drawing. It's drawn around her feet at (0, 0), with y going up as negative, at scale 1.0. Place it with `translate(FX FY) scale(S)`.

- Both eyes show. Her crest stands straight up.
- Her white wing patch and long tail are hidden in this view; leave them out rather than forcing them in. White patches here read as blobs or tusks, and tail tips read as grey scraps.
- The version below has wings raised in a heart/V with crossed tips, her head low and her beak open in a shriek. For calmer moods, fold the wings down at her sides, raise the head, and close the beak by keeping only the upper beak.

```svg
<g id="cockatiel-front">
<path d="M 40 -230 C 150 -230, 190 -380, 110 -480 C 70 -530, 20 -565, -25 -582 C 10 -540, 40 -470, 40 -380 C 40 -320, 30 -270, 10 -240 Z" fill="#62666f"/>
<path d="M -40 -230 C -150 -230, -190 -380, -110 -480 C -70 -530, -20 -565, 25 -582 C -10 -540, -40 -470, -40 -380 C -40 -320, -30 -270, -10 -240 Z" fill="#6e737c"/>
<path d="M -120 -290 C -138 -360, -122 -430, -84 -480 M -92 -270 C -104 -340, -92 -410, -60 -460" stroke="#5a5e66" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="M 120 -290 C 138 -360, 122 -430, 84 -480 M 92 -270 C 104 -340, 92 -410, 60 -460" stroke="#51555d" stroke-width="4" fill="none" stroke-linecap="round"/>
<ellipse cx="0" cy="-150" rx="124" ry="150" fill="#8a8f98"/>
<ellipse cx="0" cy="-118" rx="78" ry="112" fill="#a7abb3"/>
<rect x="-69" y="-26" width="14" height="22" fill="#b9a7a0"/>
<ellipse cx="-62" cy="-4" rx="30" ry="10" fill="#b9a7a0"/>
<path d="M -84 -2 L -92 8 M -62 0 L -62 10 M -40 -2 L -32 8" stroke="#8f7d77" stroke-width="5" stroke-linecap="round"/>
<rect x="55" y="-26" width="14" height="22" fill="#b9a7a0"/>
<ellipse cx="62" cy="-4" rx="30" ry="10" fill="#b9a7a0"/>
<path d="M 40 -2 L 32 8 M 62 0 L 62 10 M 84 -2 L 92 8" stroke="#8f7d77" stroke-width="5" stroke-linecap="round"/>
<path d="M -14 -186 C -26 -230, -40 -270, -60 -300 C -32 -276, -12 -240, 0 -190 Z" fill="#c3c6cb"/>
<path d="M 14 -186 C 26 -230, 40 -270, 58 -296 C 30 -274, 12 -240, 0 -190 Z" fill="#d4d6d9"/>
<path d="M -9 -190 C -8 -240, -4 -290, 0 -330 C 6 -290, 10 -240, 9 -190 Z" fill="#ecece8"/>
<circle cx="0" cy="-95" r="100" fill="#f4f4f2"/>
<circle cx="-50" cy="-118" r="12" fill="#2b2e35"/><circle cx="-45" cy="-122" r="4" fill="#ffffff"/>
<circle cx="50" cy="-118" r="12" fill="#2b2e35"/><circle cx="55" cy="-122" r="4" fill="#ffffff"/>
<ellipse cx="0" cy="-26" rx="30" ry="38" fill="#4a2f35"/>
<ellipse cx="0" cy="-8" rx="14" ry="10" fill="#d98b95"/>
<path d="M -28 -14 C -24 18, 24 18, 28 -14 C 14 2, -14 2, -28 -14 Z" fill="#8a807c"/>
<path d="M -30 -92 C -28 -70, -15 -48, 0 -36 C 15 -48, 28 -70, 30 -92 C 15 -101, -15 -101, -30 -92 Z" fill="#9a8f8c"/>
<circle cx="-8" cy="-88" r="2.6" fill="#6e6460"/><circle cx="8" cy="-88" r="2.6" fill="#6e6460"/>
</g>
```

## The girl

Reference drawing: her standing facing right in a terracotta hoodie and jeans, holding her near forearm out level as a perch and reaching across with her far arm to scratch the bird's head. It is drawn in a 1080x1080 viewBox and wrapped in `translate(468 985) scale(1.12) translate(-450 -985)` (anchored at her feet) in canonical image #3. Reuse the head group as-is; repose the arms and change the outfit freely.

```svg
<g id="girl">
<path d="M 412 600 L 446 600 L 440 790 L 444 962 L 418 962 L 412 790 Z" fill="#323856"/>
<path d="M 440 600 L 488 600 L 480 790 L 482 962 L 452 962 L 448 790 Z" fill="#3d4463"/>
<path d="M 414 958 L 458 958 C 470 958, 474 976, 462 980 L 414 980 Z" fill="#c9d1ea"/>
<path d="M 450 958 L 504 958 C 516 958, 520 976, 508 980 L 450 980 Z" fill="#eef1f7"/>
<rect x="426" y="336" width="28" height="48" fill="#e2ae8c"/>
<!-- far arm (scratching): drawn before the torso -->
<path d="M 450 400 L 506 460 L 586 418" stroke="#9a5940" stroke-width="26" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M 400 604 L 396 424 C 396 396, 410 380, 434 378 L 456 378 C 478 380, 490 396, 492 422 L 500 530 C 502 570, 498 598, 492 604 Z" fill="#b5694e"/>
<rect x="396" y="590" width="104" height="16" rx="6" fill="#9a5940"/>
<path d="M 470 390 L 474 440 M 480 392 L 486 436" stroke="#eef1f7" stroke-width="3" stroke-linecap="round"/>
<path d="M 396 410 C 392 384, 408 370, 430 372 C 418 384, 414 398, 418 414 Z" fill="#9a5940"/>
<g id="girl-head" transform="rotate(10 440 345)">
<circle cx="440" cy="300" r="49" fill="#f1c7a5"/>
<path d="M 470 258 C 446 238, 404 240, 388 268 C 376 290, 382 318, 376 346 C 370 372, 386 388, 374 412 C 364 434, 380 452, 394 444 C 400 462, 420 462, 424 446 C 436 456, 450 446, 444 430 C 438 410, 430 392, 432 370 C 432 350, 426 330, 430 310 C 436 290, 452 278, 474 276 Z" fill="#e8c77a"/>
<path d="M 398 300 C 392 330, 402 360, 392 390 C 386 410, 396 424, 404 430" stroke="#c9a45c" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M 414 286 C 410 316, 420 346, 414 376 C 410 396, 420 410, 426 420" stroke="#f3dc9a" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M 404 268 C 420 246, 466 244, 486 272 C 476 268, 466 270, 458 278 C 452 270, 436 272, 426 284 C 420 278, 412 276, 404 280 Z" fill="#e8c77a"/>
<path d="M 430 262 C 448 254, 468 258, 480 270" stroke="#f3dc9a" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="M 486 294 C 496 302, 500 312, 494 318 C 491 321, 486 321, 483 318 Z" fill="#f1c7a5"/>
<path d="M 462 284 Q 472 278 484 283" stroke="#c9a45c" stroke-width="3.5" fill="none" stroke-linecap="round"/>
<circle cx="474" cy="302" r="4.5" fill="#4f8ed0"/><circle cx="475" cy="304" r="2.2" fill="#2b2e35"/><circle cx="476" cy="302.6" r="1.1" fill="#ffffff"/>
<path d="M 468 298 Q 474 295 480 298" stroke="#2b2e35" stroke-width="2" fill="none" stroke-linecap="round"/>
<ellipse cx="466" cy="318" rx="8" ry="4.5" fill="#f2a7a0" opacity="0.55"/>
<path d="M 474 331 Q 481 337 489 330" stroke="#c0705a" stroke-width="3" fill="none" stroke-linecap="round"/>
</g>
<!-- near arm (perch) -->
<path d="M 452 404 L 462 522 L 612 546" stroke="#c47a5c" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M 596 532 L 594 560" stroke="#9a5940" stroke-width="8" stroke-linecap="round"/>
<ellipse cx="626" cy="550" rx="17" ry="12" fill="#f1c7a5"/>
<path d="M 636 556 C 646 560, 650 552, 642 546" fill="#e2ae8c"/>
<!-- draw the bird here, then the scratching hand on top -->
<ellipse cx="594" cy="414" rx="16" ry="12" fill="#f1c7a5"/>
<ellipse cx="586" cy="427" rx="5.5" ry="9" fill="#f1c7a5"/>
<ellipse cx="597" cy="431" rx="5.5" ry="9" fill="#f1c7a5"/>
<ellipse cx="608" cy="428" rx="5.5" ry="9" fill="#f1c7a5"/>
</g>
```

## The man

Reference drawing: him seated at a desk facing right, hand on a keyboard at about (598, 708) in a 1080x1080 viewBox. Reuse it and move it with a `transform` on a wrapping `<g>`; for other poses (standing, holding the bird) keep the same head group and proportions.

```svg
<g id="human">
<path d="M 350 798 L 498 802 C 520 804, 530 820, 528 842 L 350 842 C 340 842, 338 798, 350 798 Z" fill="#3d4463"/>
<path d="M 494 830 L 528 830 L 526 962 L 496 962 Z" fill="#3d4463"/>
<path d="M 490 958 L 544 958 C 558 958, 562 976, 550 978 L 490 978 Z" fill="#2b2e35"/>
<path d="M 398 560 L 432 560 L 434 600 L 396 600 Z" fill="#d9a27c"/>
<path d="M 350 814 L 356 630 C 356 608, 370 596, 390 596 L 414 596 C 436 598, 446 612, 448 634 L 452 740 L 446 814 Z" fill="#4f6b5c"/>
<path d="M 392 592 C 402 602, 426 604, 440 594 L 438 600 C 426 610, 404 608, 392 600 Z" fill="#eef1f7"/>
<g transform="translate(428 524)">
<circle cx="0" cy="0" r="54" fill="#d9a27c"/>
<path d="M 47 -14 C 56 -6, 64 6, 60 13 C 57 17, 51 17, 47 15 Z" fill="#d9a27c"/>
<path d="M 51 13 C 54 15, 57 15, 59 12" stroke="#b9805c" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<path d="M 46 -24 C 40 -56, -10 -68, -42 -48 C -62 -32, -62 14, -50 36 C -44 46, -30 46, -24 36 C -20 20, -18 6, -14 -8 C -6 -22, 18 -26, 46 -24 Z" fill="#3a2a22"/>
<path d="M -40 -44 Q -49 -60 -43 -69 Q -33 -63 -24 -58 Q -24 -74 -12 -81 Q -5 -71 -2 -62 Q 8 -76 22 -77 Q 21 -67 20 -58 Q 34 -64 44 -61 Q 43 -51 40 -44 Q 48 -40 50 -38 Q 46 -32 40 -30 Z" fill="#3a2a22"/>
<path d="M -54 -24 Q -66 -29 -70 -23 Q -65 -13 -60 -6 Q -69 4 -66 11 Q -58 14 -54 16 Z" fill="#3a2a22"/>
<ellipse cx="0" cy="6" rx="9" ry="13" fill="#c98f6a"/>
<path d="M 2 0 C -3 4, -3 10, 2 13" stroke="#a86f50" stroke-width="2" fill="none" stroke-linecap="round"/>
<path d="M 30 -16 Q 40 -23 51 -19" stroke="#3a2a22" stroke-width="3.5" fill="none" stroke-linecap="round"/>
<circle cx="42" cy="-2" r="3.5" fill="#2b2e35"/>
<path d="M 38 32 Q 45 37 52 32" stroke="#a86f50" stroke-width="3" fill="none" stroke-linecap="round"/>
</g>
<path d="M 388 602 C 408 598, 422 610, 424 630 L 430 700 L 404 706 L 378 632 C 375 616, 378 604, 388 602 Z" fill="#435c4f"/>
<!-- draw the desk here, then the forearm and hand on top of it -->
<path d="M 404 690 L 586 700 L 588 722 L 400 714 Z" fill="#435c4f"/>
<ellipse cx="598" cy="708" rx="18" ry="9" fill="#d9a27c"/>
</g>
```

## The home office computer

Reference drawing of the computer (1080x1080 viewBox), to reuse and move with a `transform`:

```svg
<g id="computer">
<path d="M 760 668 L 820 668 L 832 712 L 748 712 Z" fill="#a7abb3"/>
<rect x="736" y="708" width="108" height="7" rx="3" fill="#c9d1ea"/>
<rect x="590" y="380" width="400" height="290" rx="12" fill="#eef1f7"/>
<path d="M 590 620 L 990 620 L 990 658 C 990 665, 984 670, 977 670 L 603 670 C 596 670, 590 665, 590 658 Z" fill="#6b7fa8"/>
<rect x="602" y="392" width="376" height="216" rx="3" fill="#1b1f30"/>
<rect x="602" y="392" width="56" height="216" fill="#22283b"/>
<!-- code lines: rows of 4 px tall rounded bars, 14 px apart, starting at x 676, y 408 -->
</g>
```

## The family, standing (from the family lineup)

Reference drawings of all six people standing in true side profile, facing right, at their approved heights. They come from the family lineup artboard ("Tiny bird. The family. (character lineup)", `canvas/FamilyLineup.dc.html`), made by `scripts/lineup/scene.py`. Each group is drawn with the feet at (0, 0) and y going up as negative, at the series scale (6 ft = 810 px). Place one with `translate(X FLOOR_Y)` and scale it with the scene if needed. Keep each character's head over the shoulders, with the neck centred on the torso top. Pushing the head forward of the torso is what made the man look hump-backed.

| Character | Height | Head radius | Standing height in px |
|---|---|---|---|
| The man | 6 ft 0 in | 54 | 810 |
| The older brother | 6 ft 0 in | 54 | 810 |
| The girl | 5 ft 5 in | 49 | 731 |
| The sister | 5 ft 2 in | 47 | 697 |
| The boy | 5 ft 2 in | 49 | 697 |
| The mother | 5 ft 0 in | 46 | 675 |

To repose or re-dress someone, change `person()` in `scripts/lineup/scene.py` and rerun it (`python3 lineup/scene.py`, then `python3 lineup/render.py out.png`); `arm()` sets the hanging arm. The cockatiel in the lineup sits on the girl's shoulder at the series person scale: the side-view group at `scale(0.5)` with her feet on the back of the shoulder.

### The man, standing (default outfit)

```svg
<g id="man-standing"><path d="M -46.0 -390.5 L 4.0 -390.5 L -2.0 -12.0 L -34.0 -12.0 Z" fill="#323856"/><path d="M -20.0 -390.5 L 46.0 -390.5 L 30.0 -12.0 L -2.0 -12.0 Z" fill="#3d4463"/><path d="M -38.0 -14.0 L -6.3 -14.0 C 11.0 -14.0, 14.8 0, 5.2 0 L -38.0 0 Z" fill="#24272d"/><path d="M -6.0 -14.0 L 25.7 -14.0 C 43.0 -14.0, 46.8 0, 37.2 0 L -6.0 0 Z" fill="#2b2e35"/><rect x="-15.0" y="-725.5" width="34.0" height="46.0" fill="#d9a27c"/><path d="M -46.0 -360.5 C -48.0 -440.5, -54.0 -553.5, -52.0 -623.5 C -51.0 -653.5, -46.0 -669.5, -34.0 -675.5 C -24.0 -680.5, -16.0 -683.5, -8.0 -683.5 L 12.0 -683.5 C 22.0 -682.5, 34.0 -677.5, 42.0 -669.5 C 52.0 -657.5, 56.0 -623.5, 54.0 -587.5 C 52.0 -543.5, 44.0 -430.5, 46.0 -360.5 Z" fill="#4f6b5c"/><rect x="-48.0" y="-372.5" width="96.0" height="14.0" rx="5" fill="#435c4f"/><path d="M -16.0 -687.5 C -6.0 -677.5, 12.0 -677.5, 20.0 -685.5 L 18.0 -679.5 C 8.0 -671.5, -8.0 -673.5, -16.0 -680.5 Z" fill="#eef1f7"/><g transform="translate(8.0 -755.5) scale(1.000)"><circle cx="0" cy="0" r="54" fill="#d9a27c"/>
<path d="M 47 -14 C 56 -6, 64 6, 60 13 C 57 17, 51 17, 47 15 Z" fill="#d9a27c"/>
<path d="M 51 13 C 54 15, 57 15, 59 12" stroke="#b9805c" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<path d="M 46 -24 C 40 -56, -10 -68, -42 -48 C -62 -32, -62 14, -50 36 C -44 46, -30 46, -24 36 C -20 20, -18 6, -14 -8 C -6 -22, 18 -26, 46 -24 Z" fill="#3a2a22"/>
<path d="M -40 -44 Q -49 -60 -43 -69 Q -33 -63 -24 -58 Q -24 -74 -12 -81 Q -5 -71 -2 -62 Q 8 -76 22 -77 Q 21 -67 20 -58 Q 34 -64 44 -61 Q 43 -51 40 -44 Q 48 -40 50 -38 Q 46 -32 40 -30 Z" fill="#3a2a22"/>
<path d="M -54 -24 Q -66 -29 -70 -23 Q -65 -13 -60 -6 Q -69 4 -66 11 Q -58 14 -54 16 Z" fill="#3a2a22"/>
<ellipse cx="0" cy="6" rx="9" ry="13" fill="#c98f6a"/>
<path d="M 2 0 C -3 4, -3 10, 2 13" stroke="#a86f50" stroke-width="2" fill="none" stroke-linecap="round"/>
<path d="M 30 -16 Q 40 -23 51 -19" stroke="#3a2a22" stroke-width="3.5" fill="none" stroke-linecap="round"/>
<circle cx="42" cy="-2" r="3.5" fill="#2b2e35"/>
<path d="M 38 32 Q 45 37 52 32" stroke="#a86f50" stroke-width="3" fill="none" stroke-linecap="round"/></g><path d="M 0 -667.4688524590164 L -8.0 -497.82334426229505 L 8.0 -392.59239344262295" stroke="#435c4f" stroke-width="28.0" fill="none" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="11.0" cy="-378.6" rx="10.0" ry="15.0" fill="#d9a27c"/>
</g>
```

### The mother, standing (terracotta sweater, slim charcoal pants, rectangular glasses)

```svg
<g id="mother-standing"><path d="M -39.2 -323.0 L 0.0 -323.0 L -6.8 -8.5 L -23.9 -8.5 Z" fill="#262a3b"/><path d="M -11.9 -323.0 L 34.1 -323.0 L 17.0 -8.5 L -1.7 -8.5 Z" fill="#2f3347"/><path d="M -25.6 -376.7 C -64.7 -359.6, -71.6 -300.0, -39.2 -277.9 L 0.0 -274.4 C 25.6 -283.0, 42.6 -303.4, 39.2 -325.6 L 23.9 -368.2 Z" fill="#2f3347"/><path d="M -25.6 -9.4 L -0.8 -9.4 C 12.7 -9.4, 15.7 0, 8.2 0 L -25.6 0 Z" fill="#4a3a30"/><path d="M -3.4 -9.4 L 21.3 -9.4 C 34.8 -9.4, 37.8 0, 30.3 0 L -3.4 0 Z" fill="#5b4636"/><rect x="-12.8" y="-603.0" width="25.6" height="39.2" fill="#e2ae8c"/><path d="M -56.2 -320.4 C -61.3 -351.1, -34.1 -376.7, -32.4 -471.8 C -35.8 -504.2, -44.3 -546.8, -37.5 -560.4 C -32.4 -567.2, -25.6 -567.2, -18.7 -567.2 L 17.0 -567.2 C 29.0 -565.5, 34.1 -553.6, 35.8 -538.3 C 68.1 -528.0, 75.0 -478.6, 40.9 -461.6 C 25.6 -453.1, 23.9 -364.7, 40.9 -320.4 Z" fill="#b5694e"/><path d="M -57.1 -330.7 L 41.7 -330.7 L 41.7 -318.7 L -56.2 -318.7 Z" fill="#9a5940"/><path d="M -12.8 -568.9 C -4.3 -555.3, 9.4 -555.3, 14.5 -565.5" stroke="#9a5940" stroke-width="4.3" fill="none" stroke-linecap="round"/><g transform="translate(6.8 -628.6) scale(0.939)"><g transform="translate(-440 -300)"><circle cx="440" cy="300" r="49" fill="#f1c7a5"/><path d="M   470.0 258.0 C   446.0 238.0,   404.0 240.0,   388.0 268.0 C   376.0 290.0,   376.2 318.0,   369.6 350.8 C   363.0 384.6,   380.6 405.4,   367.4 436.6 C   356.4 465.2,   374.0 488.6,   389.4 478.2 C   396.0 501.6,   418.0 501.6,   422.4 480.8 C   435.6 493.8,   450.0 480.8,   444.0 460.0 C   437.8 434.0,   429.0 410.6,   431.2 382.0 C   431.2 356.0,   424.6 330.0,   429.0 310.0 C   436.0 290.0,   452.0 278.0,   474.0 276.0 Z" fill="#6e4a30"/><path d="M  398.0 300.0 C  392.0 330.0,  402.0 369.0,  392.0 408.0 C  386.0 434.0,  396.0 452.2,  404.0 460.0" stroke="#523622" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M  414.0 286.0 C  410.0 316.0,  420.0 350.8,  414.0 389.8 C  410.0 415.8,  420.0 434.0,  426.0 447.0" stroke="#8f6646" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M 404 268 C 420 246, 466 244, 486 272 C 476 268, 466 270, 458 278 C 452 270, 436 272, 426 284 C 420 278, 412 276, 404 280 Z" fill="#6e4a30"/><path d="M 430 262 C 448 254, 468 258, 480 270" stroke="#8f6646" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M 486 294 C 496 302, 500 312, 494 318 C 491 321, 486 321, 483 318 Z" fill="#f1c7a5"/><path d="M 462 284 Q 472 278 484 283" stroke="#523622" stroke-width="3.5" fill="none" stroke-linecap="round"/><circle cx="474" cy="302" r="4.5" fill="#8a7d3c"/><circle cx="475" cy="304" r="2.2" fill="#2b2e35"/><circle cx="476" cy="302.6" r="1.1" fill="#ffffff"/><path d="M 468 298 Q 474 295 480 298" stroke="#2b2e35" stroke-width="2" fill="none" stroke-linecap="round"/><ellipse cx="466" cy="318" rx="8" ry="4.5" fill="#f2a7a0" opacity="0.55"/><path d="M 474 331 Q 481 337 489 330" stroke="#c0705a" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M 465 297 L 434 293" stroke="#3b2a24" stroke-width="3.5" fill="none" stroke-linecap="round"/><rect x="463" y="292" width="27" height="17" rx="3.5" fill="#ffffff" fill-opacity="0.22" stroke="#3b2a24" stroke-width="3.2"/><path d="M 463.5 292.5 L 489.5 292.5" stroke="#3b2a24" stroke-width="5" stroke-linecap="round"/></g></g><path d="M -3.4074074074074074 -550.1870066788099 L -6.814814814814815 -414.8527868852459 L 6.814814814814815 -327.16032786885245" stroke="#9a5940" stroke-width="23.0" fill="none" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="9.4" cy="-315.2" rx="8.5" ry="12.8" fill="#f1c7a5"/>
</g>
```

### The girl, standing (matched outfit: slate-blue top, navy jeans, tan belt, shoes and hair clip)

```svg
<g id="girl-standing"><path d="M -36.3 -343.5 L 1.8 -343.5 L -3.6 -10.9 L -27.2 -10.9 Z" fill="#323856"/><path d="M -14.5 -343.5 L 38.1 -343.5 L 21.8 -10.9 L -1.8 -10.9 Z" fill="#3d4463"/><path d="M -39.9 -374.3 C -43.6 -352.5, -39.9 -325.3, -29.0 -321.7 L 36.3 -325.3 L 39.9 -374.3 Z" fill="#3d4463"/><path d="M -30.9 -14.5 L -2.1 -14.5 C 13.6 -14.5, 17.1 0, 8.3 0 L -30.9 0 Z" fill="#ad8a46"/><path d="M -3.6 -14.5 L 25.1 -14.5 C 40.8 -14.5, 44.3 0, 35.6 0 L -3.6 0 Z" fill="#c9a45c"/><rect x="-13.6" y="-654.5" width="27.2" height="41.7" fill="#e2ae8c"/><path d="M -38.1 -370.7 C -34.5 -416.1, -45.4 -452.4, -45.4 -580.1 C -45.4 -609.2, -30.9 -616.4, -12.7 -616.4 L 12.7 -616.4 C 30.9 -614.6, 39.9 -598.3, 41.7 -571.1 C 41.7 -534.8, 34.5 -425.1, 38.1 -370.7 Z" fill="#6b7fa8"/><path d="M -11.8 -618.3 C -2.7 -605.5, 10.0 -605.5, 15.4 -615.5" stroke="#5b6e96" stroke-width="3.6" fill="none" stroke-linecap="round"/><rect x="-39.9" y="-379.8" width="79.9" height="10.9" rx="4" fill="#c9a45c"/><rect x="16.3" y="-381.6" width="12.7" height="14.5" rx="3" fill="none" stroke="#e9d9a8" stroke-width="2.7"/><g transform="translate(7.3 -681.8) scale(1.000)"><g transform="translate(-440 -300)"><circle cx="440" cy="300" r="49" fill="#f1c7a5"/><path d="M 470 258 C 446 238, 404 240, 388 268 C 376 290, 382 318, 376 346 C 370 372, 386 388, 374 412 C 364 434, 380 452, 394 444 C 400 462, 420 462, 424 446 C 436 456, 450 446, 444 430 C 438 410, 430 392, 432 370 C 432 350, 426 330, 430 310 C 436 290, 452 278, 474 276 Z" fill="#e8c77a"/><path d="M 398 300 C 392 330, 402 360, 392 390 C 386 410, 396 424, 404 430" stroke="#c9a45c" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M 414 286 C 410 316, 420 346, 414 376 C 410 396, 420 410, 426 420" stroke="#f3dc9a" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M 404 268 C 420 246, 466 244, 486 272 C 476 268, 466 270, 458 278 C 452 270, 436 272, 426 284 C 420 278, 412 276, 404 280 Z" fill="#e8c77a"/><path d="M 430 262 C 448 254, 468 258, 480 270" stroke="#f3dc9a" stroke-width="4" fill="none" stroke-linecap="round"/><rect x="420" y="262" width="18" height="7" rx="3.5" fill="#c9a45c" transform="rotate(-28 429 265)"/><path d="M 486 294 C 496 302, 500 312, 494 318 C 491 321, 486 321, 483 318 Z" fill="#f1c7a5"/><path d="M 462 284 Q 472 278 484 283" stroke="#c9a45c" stroke-width="3.5" fill="none" stroke-linecap="round"/><circle cx="474" cy="302" r="4.5" fill="#4f8ed0"/><circle cx="475" cy="304" r="2.2" fill="#2b2e35"/><circle cx="476" cy="302.6" r="1.1" fill="#ffffff"/><path d="M 468 298 Q 474 295 480 298" stroke="#2b2e35" stroke-width="2" fill="none" stroke-linecap="round"/><ellipse cx="466" cy="318" rx="8" ry="4.5" fill="#f2a7a0" opacity="0.55"/><path d="M 474 331 Q 481 337 489 330" stroke="#c0705a" stroke-width="3" fill="none" stroke-linecap="round"/></g></g><path d="M -1.8148148148148149 -600.1038251366119 L -7.2592592592592595 -449.42385245901636 L 7.2592592592592595 -354.42368852459015" stroke="#5b6e96" stroke-width="23.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="10.0" cy="-341.7" rx="9.1" ry="13.6" fill="#f1c7a5"/>

</g>
```

### The sister, standing (oversized plum sweatshirt, baggy joggers)

```svg
<g id="sister-standing"><path d="M -43.5 -327.6 L 3.5 -327.6 L 0.0 -8.7 C -8.7 -20.9, -34.8 -20.9, -40.0 -8.7 Z" fill="#6b7790"/><path d="M -17.4 -327.6 L 43.5 -327.6 L 34.8 -8.7 C 26.1 -20.9, -3.5 -20.9, -10.4 -8.7 Z" fill="#7d8aa6"/><path d="M 12.2 -153.3 Q 20.9 -139.4 26.1 -167.3" stroke="#6b7790" stroke-width="2.6" fill="none" stroke-linecap="round"/><path d="M 5.2 -83.6 Q 15.7 -69.7 24.4 -90.6" stroke="#6b7790" stroke-width="2.6" fill="none" stroke-linecap="round"/><path d="M -36.6 -15.7 L -6.7 -15.7 C 9.6 -15.7, 13.2 0, 4.2 0 L -36.6 0 Z" fill="#c9d1ea"/><path d="M -7.0 -15.7 L 22.9 -15.7 C 39.2 -15.7, 42.8 0, 33.8 0 L -7.0 0 Z" fill="#eef1f7"/><rect x="-13.1" y="-623.9" width="27.9" height="40.0" fill="#e2ae8c"/><path d="M -54.0 -289.3 C -59.2 -379.8, -57.4 -509.0, -54.0 -556.0 C -50.5 -583.9, -34.8 -590.9, -13.9 -590.9 L 13.9 -590.9 C 36.6 -589.1, 48.7 -570.0, 52.2 -543.9 C 55.7 -491.6, 57.4 -362.4, 54.0 -289.3 Z" fill="#8c6b8f"/><rect x="-54.0" y="-301.5" width="107.9" height="15.7" rx="7" fill="#7a5c7d"/><path d="M -14.8 -592.6 C -4.4 -580.4, 11.3 -580.4, 18.3 -590.9" stroke="#7a5c7d" stroke-width="6.1" fill="none" stroke-linecap="round"/><g transform="translate(7.0 -650.0) scale(0.959)"><g transform="translate(-440 -300)"><circle cx="440" cy="300" r="49" fill="#f1c7a5"/><ellipse cx="452" cy="314" rx="42" ry="38" fill="#f1c7a5"/><path d="M 470 258 C 446 238, 404 240, 388 268 C 376 290, 382 318, 376 346 C 370 372, 386 388, 374 412 C 364 434, 380 452, 394 444 C 400 462, 420 462, 424 446 C 436 456, 450 446, 444 430 C 438 410, 430 392, 432 370 C 432 350, 426 330, 430 310 C 436 290, 452 278, 474 276 Z" fill="#7a5236"/><path d="M 398 300 C 392 330, 402 360, 392 390 C 386 410, 396 424, 404 430" stroke="#5a3c27" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M 414 286 C 410 316, 420 346, 414 376 C 410 396, 420 410, 426 420" stroke="#9a6e4c" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M 404 268 C 420 246, 466 244, 486 272 C 476 268, 466 270, 458 278 C 452 270, 436 272, 426 284 C 420 278, 412 276, 404 280 Z" fill="#7a5236"/><path d="M 430 262 C 448 254, 468 258, 480 270" stroke="#9a6e4c" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M 486 294 C 496 302, 500 312, 494 318 C 491 321, 486 321, 483 318 Z" fill="#f1c7a5"/><path d="M 462 284 Q 472 278 484 283" stroke="#5a3c27" stroke-width="3.5" fill="none" stroke-linecap="round"/><circle cx="474" cy="302" r="4.5" fill="#7a4e2c"/><circle cx="475" cy="304" r="2.2" fill="#2b2e35"/><circle cx="476" cy="302.6" r="1.1" fill="#ffffff"/><path d="M 468 298 Q 474 295 480 298" stroke="#2b2e35" stroke-width="2" fill="none" stroke-linecap="round"/><ellipse cx="464" cy="322" rx="10" ry="6" fill="#f2a7a0" opacity="0.6"/><path d="M 474 331 Q 481 337 489 330" stroke="#c0705a" stroke-width="3" fill="none" stroke-linecap="round"/></g></g><path d="M -3.4814814814814814 -569.9685488767456 L -6.962962962962963 -428.68121311475403 L 6.962962962962963 -338.0656721311475" stroke="#775a7a" stroke-width="34.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M 1.7 -339.8 L 8.7 -332.8" stroke="#7a5c7d" stroke-width="36.6" stroke-linecap="round"/><ellipse cx="9.6" cy="-322.4" rx="8.7" ry="13.1" fill="#f1c7a5"/>
</g>
```

### The boy, standing (yellow T-shirt, blue shorts; colours vary). His buzz cut uses a clipPath with id `buzzClip`: rename the id if you place two copies.

```svg
<g id="brother-standing"><path d="M -27.2 -202.1 L -7.3 -202.1 L -9.1 -10.9 L -25.4 -10.9 Z" fill="#e2ae8c"/><path d="M 1.8 -202.1 L 21.8 -202.1 L 16.3 -10.9 L 0.0 -10.9 Z" fill="#f1c7a5"/><rect x="-27.2" y="-52.6" width="20.0" height="41.7" fill="#d8dde8"/><rect x="-0.9" y="-52.6" width="19.1" height="41.7" fill="#ffffff"/><path d="M -32.7 -16.3 L -2.7 -16.3 C 13.6 -16.3, 17.2 0, 8.2 0 L -32.7 0 Z" fill="#a83a33"/><path d="M -5.4 -16.3 L 24.5 -16.3 C 40.8 -16.3, 44.5 0, 35.4 0 L -5.4 0 Z" fill="#c9473a"/><path d="M -3.6 -15.4 L 27.2 -15.4" stroke="#eef1f7" stroke-width="3.6"/><path d="M -39.9 -317.6 L -38.1 -207.6 L -3.6 -205.8 L -1.8 -317.6 Z" fill="#5b6e96"/><path d="M -21.8 -354.8 L -16.3 -205.8 L 29.0 -207.6 L 38.1 -354.8 Z" fill="#6b7fa8"/><path d="M -39.9 -354.8 L 38.1 -354.8 L 38.1 -309.5 L -39.9 -309.5 Z" fill="#6b7fa8"/><rect x="-13.6" y="-620.8" width="27.2" height="41.7" fill="#e2ae8c"/><path d="M -39.9 -324.0 C -41.7 -382.1, -45.4 -473.8, -43.6 -531.9 C -42.6 -557.3, -38.1 -570.0, -29.0 -575.5 C -20.0 -580.0, -12.7 -582.7, -7.3 -582.7 L 10.9 -582.7 C 20.0 -581.8, 29.0 -577.3, 34.5 -570.0 C 41.7 -559.1, 45.4 -531.9, 43.6 -501.0 C 41.7 -464.7, 38.1 -373.0, 39.9 -324.0 Z" fill="#f2b632"/><path d="M -42.6 -482.9 L 40.8 -482.9" stroke="#eef1f7" stroke-width="10.9"/><path d="M -13.6 -584.5 C -4.5 -571.8, 10.0 -571.8, 15.4 -581.8" stroke="#d99e22" stroke-width="5.4" fill="none" stroke-linecap="round"/><g transform="translate(7.3 -648.0) scale(0.907)"><defs><clipPath id="buzzClip"><circle cx="0" cy="0" r="56.5"/></clipPath></defs>
<circle cx="0" cy="0" r="54" fill="#f1c7a5"/>
<path d="M 47 -14 C 56 -6, 64 6, 60 13 C 57 17, 51 17, 47 15 Z" fill="#f1c7a5"/>
<path d="M 51 13 C 54 15, 57 15, 59 12" stroke="#d6967a" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<g clip-path="url(#buzzClip)">
<path d="M 42 -38 C 30 -42, 18 -38, 12 -28 C 8 -22, 8 -16, 4 -12 C -6 -10, -14 -6, -15 6 C -16 22, -22 34, -34 46 L -90 60 L -90 -90 L 70 -90 Z" fill="#b8925e"/>
<path d="M 30 -50 C 6 -58, -24 -52, -42 -30" stroke="#cfae7a" stroke-width="4" fill="none" stroke-linecap="round"/>
</g>
<ellipse cx="0" cy="6" rx="9" ry="13" fill="#e2ae8c"/>
<path d="M 2 0 C -3 4, -3 10, 2 13" stroke="#d6967a" stroke-width="2" fill="none" stroke-linecap="round"/>
<path d="M 30 -18 Q 40 -25 51 -21" stroke="#a37e4e" stroke-width="3.5" fill="none" stroke-linecap="round"/>
<circle cx="41" cy="-3" r="4" fill="#2e2420"/><circle cx="42.5" cy="-4.5" r="1.3" fill="#ffffff"/>
<path d="M 36 -8 Q 41 -11 47 -8" stroke="#2b2e35" stroke-width="1.8" fill="none" stroke-linecap="round"/>
<ellipse cx="30" cy="16" rx="9" ry="5.5" fill="#f2a7a0" opacity="0.6"/>
<path d="M 26 24 Q 36 40 46 25 Q 36 28.5 26 24 Z" fill="#a84d45"/>
<path d="M 27.5 24.8 Q 36 28.2 44.6 25.6 L 43.6 28.2 Q 36 31 28.6 27.4 Z" fill="#ffffff"/>
<path d="M 23 22 Q 24 26 27 26" stroke="#d6967a" stroke-width="2" fill="none" stroke-linecap="round"/></g><path d="M 0 -568.1907710989677 L -7.2592592592592595 -428.68121311475403 L 7.2592592592592595 -338.0656721311475" stroke="#f1c7a5" stroke-width="18.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M 0 -568.1907710989677 L -3.0 -509.6" stroke="#d99e22" stroke-width="26.4" fill="none" stroke-linecap="butt"/><circle cx="0" cy="-568.1907710989677" r="13.2" fill="#d99e22"/><ellipse cx="10.0" cy="-325.4" rx="9.1" ry="13.6" fill="#f1c7a5"/>
</g>
```

### The older brother, standing (fitted terracotta T-shirt, jeans, brown boots; colours vary). His face clip uses a clipPath with id `elderFace`: rename the id if you place two copies. Made by `person('elder', ...)` and `elder_head()` in `scripts/lineup/scene.py`. He ignores the bird, so in any picture with her, every representation of him (including photos of him on the wall) faces away from her: mirror him if needed.

```svg
<g id="older-brother-standing"><path d="M -44.0 -390.5 L 6.0 -390.5 L 0.0 -16.0 L -36.0 -16.0 Z" fill="#3f4e70"/><path d="M -20.0 -390.5 L 46.0 -390.5 L 32.0 -16.0 L -2.0 -16.0 Z" fill="#4c5d82"/><path d="M -46.0 -420.5 L 46.0 -420.5 L 48.0 -364.5 L -46.0 -364.5 Z" fill="#4c5d82"/><path d="M -40.0 -22.0 L -7.0 -22.0 C 11.0 -22.0, 15.0 0, 5.0 0 L -40.0 0 Z" fill="#4a3a30"/><path d="M -6.0 -22.0 L 27.0 -22.0 C 45.0 -22.0, 49.0 0, 39.0 0 L -6.0 0 Z" fill="#5b4636"/><rect x="-17.0" y="-727.5" width="36.0" height="48.0" fill="#e2ae8c"/><path d="M -43.0 -416.5 C -45.0 -470.5, -55.0 -543.5, -55.0 -621.5 C -54.0 -653.5, -49.0 -669.5, -37.0 -675.5 C -27.0 -680.5, -18.0 -683.5, -10.0 -683.5 L 14.0 -683.5 C 24.0 -682.5, 37.0 -677.5, 45.0 -669.5 C 55.0 -657.5, 58.0 -623.5, 57.0 -587.5 C 55.0 -543.5, 44.0 -470.5, 45.0 -416.5 Z" fill="#c9673f"/><path d="M -43.0 -418.5 L 45.0 -418.5" stroke="#b0582f" stroke-width="6.0"/><rect x="-46.0" y="-414.5" width="94.0" height="11.0" rx="4" fill="#3b2a24"/><path d="M -18.0 -687.5 C -6.0 -673.5, 14.0 -673.5, 22.0 -685.5" stroke="#b0582f" stroke-width="6.0" fill="none" stroke-linecap="round"/><g transform="translate(8.0 -755.5) scale(1.000)"><defs><clipPath id="elderFace"><circle cx="0" cy="0" r="54"/></clipPath></defs>
<circle cx="0" cy="0" r="54" fill="#f1c7a5"/>
<path d="M 47 -14 C 56 -6, 64 6, 60 13 C 57 17, 51 17, 47 15 Z" fill="#f1c7a5"/>
<g clip-path="url(#elderFace)">
<path d="M 6 16 C 8 30, 8 44, 4 60 L 70 60 L 70 21 C 62 19, 56 19, 50 22 C 44 24, 34 22, 26 18 C 18 15, 12 14, 6 16 Z" fill="#7a5a48" opacity="0.24"/>
</g>
<path d="M 51 13 C 54 15, 57 15, 59 12" stroke="#d6967a" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<path d="M 46 -26 C 40 -56, -10 -68, -42 -48 C -62 -32, -64 14, -52 38 C -46 46, -30 44, -24 34 C -20 20, -18 6, -14 -8 C -6 -22, 18 -28, 46 -26 Z" fill="#6b4a32"/>
<circle cx="27.6" cy="-38.0" r="10" fill="#6b4a32"/><circle cx="15.5" cy="-47.6" r="11" fill="#6b4a32"/><circle cx="0.0" cy="-51.0" r="12" fill="#6b4a32"/><circle cx="-17.4" cy="-47.9" r="12" fill="#6b4a32"/><circle cx="-32.1" cy="-38.3" r="12" fill="#6b4a32"/><circle cx="-42.4" cy="-24.5" r="12" fill="#6b4a32"/><circle cx="-47.3" cy="-8.3" r="11" fill="#6b4a32"/><circle cx="-46.3" cy="8.2" r="11" fill="#6b4a32"/><circle cx="-39.7" cy="21.1" r="10" fill="#6b4a32"/><circle cx="-29.5" cy="28.5" r="9" fill="#6b4a32"/><circle cx="39" cy="-33" r="8" fill="#6b4a32"/>
<path d="M 10.1 -47.5 q 6 -9 12 0" stroke="#86603f" stroke-width="3.2" fill="none" stroke-linecap="round"/><path d="M -15.4 -51.2 q 6 -9 12 0" stroke="#86603f" stroke-width="3.2" fill="none" stroke-linecap="round"/><path d="M -38.6 -39.8 q 6 -9 12 0" stroke="#86603f" stroke-width="3.2" fill="none" stroke-linecap="round"/><path d="M -53.5 -19.2 q 6 -9 12 0" stroke="#86603f" stroke-width="3.2" fill="none" stroke-linecap="round"/><path d="M -54.9 5.4 q 6 -9 12 0" stroke="#86603f" stroke-width="3.2" fill="none" stroke-linecap="round"/><path d="M -44.2 25.8 q 6 -9 12 0" stroke="#86603f" stroke-width="3.2" fill="none" stroke-linecap="round"/><path d="M -25 -28 q 5 -8 10 0" stroke="#523826" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M 1 -34 q 5 -8 10 0" stroke="#523826" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M -39 -6 q 5 -8 10 0" stroke="#523826" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M 19 -38 q 5 -8 10 0" stroke="#523826" stroke-width="3" fill="none" stroke-linecap="round"/>
<ellipse cx="0" cy="6" rx="9" ry="13" fill="#e2ae8c"/>
<path d="M 2 0 C -3 4, -3 10, 2 13" stroke="#d6967a" stroke-width="2" fill="none" stroke-linecap="round"/>
<path d="M 29 -17 Q 40 -25 52 -20" stroke="#523826" stroke-width="4.5" fill="none" stroke-linecap="round"/>
<circle cx="42" cy="-2" r="4" fill="#141212"/><circle cx="43.4" cy="-3.4" r="1.3" fill="#ffffff"/>
<path d="M 37 31 Q 45 37 53 31" stroke="#b5705a" stroke-width="3" fill="none" stroke-linecap="round"/></g><path d="M -2.0 -653.5 L -10.0 -497.8 L 8.0 -392.6" stroke="#f1c7a5" stroke-width="29.0" fill="none" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="-2.4" cy="-567.9" rx="16.0" ry="36.0" fill="#f1c7a5"/><path d="M -2.0 -653.5 L -4.9 -597.4" stroke="#b0582f" stroke-width="39.0" fill="none" stroke-linecap="butt"/><circle cx="-2.0" cy="-653.5" r="19.5" fill="#b0582f"/><path d="M -26.9 -596.4 L 17.1 -598.4" stroke="#c9673f" stroke-width="5.0"/><ellipse cx="11.0" cy="-376.6" rx="12.0" ry="16.0" fill="#f1c7a5"/></g>
```

## Outfit and accessory examples (variant sheets)

`scripts/lineup/variants.py` draws seven example sheets, also on the canvas: "The man. Four looks.", "The mother. Four looks.", "The older brother. Four looks.", "The girl. Four looks.", "The sister. Four looks.", "The boy. Four looks." and "The bird. Four moods.". `person(kind, height, head_radius, o)` in `scene.py` takes an outfit dict `o` that overrides each character's clothing colours (keys such as `top`, `sleeve`/`topd`, `pants`/`pant`/`jean`, `shoes`, `stripe`, `collar`), the older brother's `tee`/`teed`, `jean`/`jeand` and `boot`/`bootd`, plus `short=True` (the man's short sleeves) and `scarf` (a knitted scarf in any colour). The `V` table in `variants.py` holds the 24 example outfits, and `ACC` holds the bird's accessory shapes in her own drawing frame (head centre 310, 645): round reading glasses, a bobble hat with a striped scarf (her crest is redrawn over the hat so it pokes through), a party hat, and a bow tie at the throat. These are examples to reuse or adapt, not the only allowed outfits.

