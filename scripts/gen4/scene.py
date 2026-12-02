exec(open('/home/claude/gen4/room.py').read())

SK, SKD = "#f1c7a5", "#e2ae8c"
HAIR, HAIRL, HAIRD = "#e8c77a", "#f3dc9a", "#c9a45c"
TOP, TOPD, TOPL = "#8c6b8f", "#765877", "#9c7d9f"   # lavender hoodie
JEANS, JEANSD = "#3d4463", "#323856"
BAG, BAGL = "#b5694e", "#c47a5c"                     # terracotta beanbag

a('<g transform="translate(468 985) scale(1.12) translate(-450 -985)">')
# beanbag: a slumped, squishy blob that rises behind her back and dips where she sits
a(f'<path d="M 252 982 C 226 966, 222 914, 240 872 C 254 832, 284 786, 330 766 C 362 752, 392 762, 398 792 C 404 812, 440 826, 486 832 C 536 840, 590 858, 614 892 C 636 924, 630 966, 600 982 C 560 992, 300 992, 252 982 Z" fill="{BAG}"></path>')
a(f'<path d="M 262 900 C 270 846, 300 796, 340 780 C 366 770, 384 782, 386 800 C 352 806, 316 840, 300 900 C 292 930, 270 940, 262 900 Z" fill="{BAGL}"></path>')
a(f'<path d="M 470 846 C 520 846, 572 862, 598 888 C 570 878, 520 866, 470 862 Z" fill="{BAGL}"></path>')
a('<path d="M 300 952 C 330 930, 372 924, 404 934" stroke="#9a5940" stroke-width="5" fill="none" stroke-linecap="round"></path>')
a('<path d="M 520 958 C 548 940, 578 936, 600 944" stroke="#9a5940" stroke-width="5" fill="none" stroke-linecap="round"></path>')
a('<path d="M 258 860 C 270 868, 278 884, 276 900" stroke="#9a5940" stroke-width="4" fill="none" stroke-linecap="round"></path>')
# far leg (darker), then near leg: thigh up to the knee, shin down to the foot
a(f'<path d="M 400 812 L 528 700 L 552 858" stroke="{JEANSD}" stroke-width="40" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
a(f'<path d="M 414 818 L 542 692 L 566 856" stroke="{JEANS}" stroke-width="44" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
a('<path d="M 540 852 L 594 852 C 608 852, 612 872, 598 874 L 540 874 Z" fill="#eef1f7"></path>')

# neck
a(f'<rect x="420" y="560" width="26" height="50" fill="{SKD}"></rect>')
# torso, sitting and leaning slightly forward
a(f'<path d="M 360 830 L 372 638 C 374 614, 390 600, 412 600 L 438 600 C 460 602, 470 618, 470 640 L 458 800 C 456 824, 444 836, 420 838 Z" fill="{TOP}"></path>')
a(f'<path d="M 372 650 C 368 624, 384 608, 406 610 C 394 622, 390 636, 394 652 Z" fill="{TOPD}"></path>')

# front lip of the beanbag: rises around her hips so she sinks into the dip
a(f'<path d="M 292 960 C 286 880, 318 812, 372 800 C 414 792, 446 806, 476 822 C 520 844, 566 862, 596 900 C 610 930, 600 960, 580 970 Z" fill="{BAG}"></path>')
a(f'<path d="M 318 846 C 334 818, 360 806, 388 806 C 420 806, 446 818, 470 832" stroke="{BAGL}" stroke-width="10" fill="none" stroke-linecap="round"></path>')
a('<path d="M 350 900 C 380 884, 420 884, 446 896" stroke="#9a5940" stroke-width="5" fill="none" stroke-linecap="round"></path>')

# head: the reference head, lowered onto the sitting body and bowed toward the bird
a('<g transform="translate(-8 245) rotate(18 440 345)">')
a(f'<circle cx="440" cy="300" r="49" fill="{SK}"></circle>')
a(f'<path d="M 470 258 C 446 238, 404 240, 388 268 C 376 290, 382 318, 376 346 C 370 372, 386 388, 374 412 C 364 434, 380 452, 394 444 C 400 462, 420 462, 424 446 C 436 456, 450 446, 444 430 C 438 410, 430 392, 432 370 C 432 350, 426 330, 430 310 C 436 290, 452 278, 474 276 Z" fill="{HAIR}"></path>')
a(f'<path d="M 398 300 C 392 330, 402 360, 392 390 C 386 410, 396 424, 404 430" stroke="{HAIRD}" stroke-width="5" fill="none" stroke-linecap="round"></path>')
a(f'<path d="M 414 286 C 410 316, 420 346, 414 376 C 410 396, 420 410, 426 420" stroke="{HAIRL}" stroke-width="5" fill="none" stroke-linecap="round"></path>')
a(f'<path d="M 404 268 C 420 246, 466 244, 486 272 C 476 268, 466 270, 458 278 C 452 270, 436 272, 426 284 C 420 278, 412 276, 404 280 Z" fill="{HAIR}"></path>')
a(f'<path d="M 430 262 C 448 254, 468 258, 480 270" stroke="{HAIRL}" stroke-width="4" fill="none" stroke-linecap="round"></path>')
a(f'<path d="M 486 294 C 496 302, 500 312, 494 318 C 491 321, 486 321, 483 318 Z" fill="{SK}"></path>')
# soft, sad brow: the inner (front) end lifts
a(f'<path d="M 462 288 Q 472 286 484 280" stroke="{HAIRD}" stroke-width="3.5" fill="none" stroke-linecap="round"></path>')
# eye half-lowered, looking at the bird
a('<circle cx="474" cy="303" r="4.5" fill="#4f8ed0"></circle><circle cx="475" cy="305" r="2.2" fill="#2b2e35"></circle><circle cx="476" cy="303.6" r="1.1" fill="#ffffff"></circle>')
a(f'<path d="M 468 300 Q 474 297.5 480 300" stroke="#2b2e35" stroke-width="2.2" fill="none" stroke-linecap="round"></path>')
a(f'<path d="M 468 300 Q 474 298 480 300 L 480 301 Q 474 299.5 468 301 Z" fill="{SK}"></path>')
# tear
a('<path d="M 471 312 C 475 319, 477 325, 471 327 C 465 325, 467 319, 471 312 Z" fill="#8fc7ee"></path>')
a('<ellipse cx="464" cy="319" rx="8" ry="4.5" fill="#f2a7a0" opacity="0.6"></ellipse>')
# mouth: small, softening (not a frown)
a('<path d="M 476 333 Q 482 335 488 333" stroke="#c0705a" stroke-width="3" fill="none" stroke-linecap="round"></path>')
a('</g>')

# near arm wrapped around her shins
a(f'<path d="M 430 616 L 474 724 L 574 768" stroke="{TOPL}" stroke-width="28" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
a(f'<ellipse cx="582" cy="772" rx="15" ry="11" fill="{SK}"></ellipse>')

# the cockatiel on her knee, facing left (mirrored), leaning in to touch her forehead
BIRD = '''<g transform="translate(540 670) scale(-0.5 0.5) translate(-276 -905)">
<g transform="rotate(10 276 905)">
<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"></path>
<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"></path>
<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"></ellipse>
<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"></ellipse>
<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"></path>
<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"></path>
<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>
<ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>
</g>
<g transform="translate(HX HY) rotate(HR 310 645)">
<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"></path>
<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"></path>
<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"></path>
<circle cx="310" cy="645" r="62" fill="#f4f4f2"></circle>
<path d="M 318 644 Q 334 628 350 644" stroke="#2b2e35" stroke-width="5" fill="none" stroke-linecap="round"></path>
<ellipse cx="330" cy="668" rx="13" ry="8" fill="#f2a7a0" opacity="0.7"></ellipse>
<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"></path>
<path d="M 360 664 Q 352 668 345 660" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round"></path>
</g>
</g>'''
import os
HX, HY, HR = os.environ.get('HX', '-16'), os.environ.get('HY', '-4'), os.environ.get('HR', '40')
a(BIRD.replace('HX', HX).replace('HY', HY).replace('HR', HR))

# one big heart above the two of them
a(heart(498, 366, 6.0))
a('</g>')

open('/home/claude/gen4/inner.svg', 'w').write("\n".join(P))
