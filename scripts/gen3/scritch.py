import random
random.seed(3)
P = []
a = P.append

def heart(cx, cy, s, col="#e0525a"):
    return (f'<path d="M {cx} {cy+8*s:.1f} C {cx-14*s:.1f} {cy-2*s:.1f}, {cx-10*s:.1f} {cy-16*s:.1f}, {cx} {cy-7*s:.1f} '
            f'C {cx+10*s:.1f} {cy-16*s:.1f}, {cx+14*s:.1f} {cy-2*s:.1f}, {cx} {cy+8*s:.1f} Z" fill="{col}"></path>')

a('<defs><radialGradient id="gGlow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffd98a" stop-opacity="0.24"></stop><stop offset="1" stop-color="#ffd98a" stop-opacity="0"></stop></radialGradient>'
  '<clipPath id="gWin"><rect x="196" y="86" width="668" height="458"></rect></clipPath></defs>')

# floor
a('<rect x="0" y="990" width="1080" height="90" fill="#b08a66"></rect>')
a('<rect x="0" y="984" width="1080" height="8" fill="#e6dfd2"></rect>')
a('<path d="M 560 992 L 980 992 L 1080 1080 L 700 1080 Z" fill="#fff3d6" opacity="0.35"></path>')
a('<ellipse cx="500" cy="1000" rx="250" ry="22" fill="#8c6b8f"></ellipse>')
a('<ellipse cx="500" cy="1000" rx="210" ry="15" fill="#a383a6"></ellipse>')

# big window
a('<rect x="180" y="70" width="700" height="490" rx="8" fill="#f4f1ea"></rect>')
a('<g clip-path="url(#gWin)">')
a('<rect x="196" y="86" width="668" height="458" fill="#8fc7ee"></rect>')
a('<circle cx="236" cy="128" r="28" fill="#fff3c4"></circle>')
for (x, w) in [(260, 16), (420, 18), (600, 16), (770, 18)]:
    a(f'<rect x="{x-w//2}" y="300" width="{w}" height="250" fill="#6b5240"></rect>')
for (x, y, r, c) in [(230, 300, 80, "#5e8a5a"), (330, 250, 90, "#6f9a6a"), (450, 290, 96, "#5e8a5a"), (560, 240, 84, "#6f9a6a"), (680, 280, 100, "#5e8a5a"), (800, 230, 86, "#6f9a6a"), (870, 320, 80, "#5e8a5a"),
                     (260, 410, 90, "#6f9a6a"), (400, 420, 96, "#7fae74"), (560, 400, 100, "#6f9a6a"), (720, 420, 96, "#7fae74"), (860, 430, 90, "#6f9a6a")]:
    a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"></circle>')
a('<rect x="196" y="500" width="668" height="44" fill="#5e8a5a"></rect>')
a('</g>')
a('<rect x="524" y="86" width="12" height="458" fill="#f4f1ea"></rect>')
a('<rect x="196" y="86" width="668" height="22" fill="#e6dfd2"></rect>')
a('<rect x="196" y="104" width="668" height="6" rx="3" fill="#c9c0b2"></rect>')
a('<rect x="166" y="46" width="728" height="34" rx="17" fill="#eef1f7"></rect>')
a('<rect x="166" y="72" width="728" height="8" rx="4" fill="#d8d2c6"></rect>')
a('<path d="M 846 110 L 846 170" stroke="#a7abb3" stroke-width="2"></path>')
a('<circle cx="846" cy="178" r="7" fill="none" stroke="#a7abb3" stroke-width="3"></circle>')
a('<rect x="196" y="310" width="668" height="10" fill="#f4f1ea"></rect>')
a('<rect x="166" y="556" width="728" height="16" rx="4" fill="#e6dfd2"></rect>')
# posters
a('<rect x="972" y="250" width="90" height="120" fill="#4f6b5c"></rect><circle cx="1017" cy="300" r="24" fill="#f2b632"></circle><path d="M 980 360 L 1010 322 L 1030 344 L 1044 330 L 1056 360 Z" fill="#3a5546"></path>')
a('<rect x="972" y="400" width="90" height="70" fill="#b5694e"></rect><rect x="984" y="414" width="66" height="8" rx="4" fill="#eef1f7"></rect><rect x="984" y="430" width="44" height="8" rx="4" fill="#eef1f7"></rect>')

# warm glow (lamp off-frame) around girl and bird


# cage on a stand, in front of the window (left)
cx0, cy0, cw, ch = 40, 300, 250, 410
a(f'<rect x="{cx0+105}" y="{cy0+ch+20}" width="40" height="{985-(cy0+ch+20)-18}" fill="#2b2e35"></rect>')
a(f'<path d="M {cx0+40} 985 L {cx0+210} 985 L {cx0+190} 965 L {cx0+60} 965 Z" fill="#2b2e35"></path>')
a(f'<rect x="{cx0-6}" y="{cy0+ch}" width="{cw+12}" height="28" rx="6" fill="#4a5275"></rect>')
a(f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" fill="#ffffff" opacity="0.18"></rect>')
# perches (behind bars)
for (x1, x2, y) in [(cx0+10, cx0+150, cy0+110), (cx0+100, cx0+cw-10, cy0+210), (cx0+10, cx0+170, cy0+320)]:
    a(f'<rect x="{x1}" y="{y}" width="{x2-x1}" height="10" rx="5" fill="#a8693f"></rect>')
# food and water cups
a(f'<path d="M {cx0+cw-62} {cy0+ch-56} L {cx0+cw-14} {cy0+ch-56} L {cx0+cw-20} {cy0+ch-30} L {cx0+cw-56} {cy0+ch-30} Z" fill="#c9673f"></path>')
a(f'<path d="M {cx0+14} {cy0+ch-56} L {cx0+62} {cy0+ch-56} L {cx0+56} {cy0+ch-30} L {cx0+20} {cy0+ch-30} Z" fill="#6b7fa8"></path>')
# hanging ring and bell
a(f'<path d="M {cx0+190} {cy0+12} L {cx0+190} {cy0+50}" stroke="#4a5275" stroke-width="2"></path>')
a(f'<circle cx="{cx0+190}" cy="{cy0+78}" r="26" stroke="#f2b632" stroke-width="5" fill="none"></circle>')
a(f'<path d="M {cx0+180} {cy0+112} C {cx0+180} {cy0+96}, {cx0+200} {cy0+96}, {cx0+200} {cy0+112} Z" fill="#f2b632"></path>')
# bars
bars = "".join(f'<rect x="{x}" y="{cy0}" width="3" height="{ch}"></rect>' for x in range(cx0, cx0 + cw + 1, 18))
a(f'<g fill="#4a5275">{bars}</g>')
a(f'<rect x="{cx0}" y="{cy0+ch/2-2}" width="{cw}" height="4" fill="#4a5275"></rect>')
# solid top
a(f'<path d="M {cx0-8} {cy0+6} L {cx0+cw+8} {cy0+6} L {cx0+cw+8} {cy0-10} C {cx0+cw-20} {cy0-40}, {cx0+28} {cy0-40}, {cx0-8} {cy0-10} Z" fill="#6b7fa8"></path>')
a(f'<rect x="{cx0+cw/2-6}" y="{cy0-62}" width="12" height="30" rx="6" fill="#6b7fa8"></rect>')
# open door, swung out on the right side
a(f'<rect x="{cx0+cw-70}" y="{cy0+250}" width="60" height="70" fill="#ffffff" opacity="0.25"></rect>')
a(f'<path d="M {cx0+cw-10} {cy0+250} L {cx0+cw+24} {cy0+240} L {cx0+cw+24} {cy0+330} L {cx0+cw-10} {cy0+320} Z" fill="none" stroke="#4a5275" stroke-width="3"></path>')
for k in range(1, 3):
    x = cx0 + cw - 10 + k * 11
    a(f'<path d="M {x} {cy0+250-k*3.3:.1f} L {x} {cy0+320+k*3.3:.1f}" stroke="#4a5275" stroke-width="3"></path>')

# ---------------- the girl (profile, facing right) ----------------
SK, SKD = "#f1c7a5", "#e2ae8c"
HAIR, HAIRL, HAIRD = "#e8c77a", "#f3dc9a", "#c9a45c"
HOOD, HOODD, HOODL = "#b5694e", "#9a5940", "#c47a5c"
JEANS, JEANSD = "#3d4463", "#323856"
a('<g transform="translate(468 985) scale(1.12) translate(-450 -985)">')
# legs
a(f'<path d="M 412 600 L 446 600 L 440 790 L 444 962 L 418 962 L 412 790 Z" fill="{JEANSD}"></path>')
a(f'<path d="M 440 600 L 488 600 L 480 790 L 482 962 L 452 962 L 448 790 Z" fill="{JEANS}"></path>')
a('<path d="M 414 958 L 458 958 C 470 958, 474 976, 462 980 L 414 980 Z" fill="#c9d1ea"></path>')
a('<path d="M 450 958 L 504 958 C 516 958, 520 976, 508 980 L 450 980 Z" fill="#eef1f7"></path>')
# neck
a(f'<rect x="426" y="336" width="28" height="48" fill="{SKD}"></rect>')
# far arm (scratching) - behind torso start
a(f'<path d="M 450 400 L 506 460 L 586 418" stroke="{HOODD}" stroke-width="26" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
# torso (hoodie)
a(f'<path d="M 400 604 L 396 424 C 396 396, 410 380, 434 378 L 456 378 C 478 380, 490 396, 492 422 L 500 530 C 502 570, 498 598, 492 604 Z" fill="{HOOD}"></path>')
a(f'<rect x="396" y="590" width="104" height="16" rx="6" fill="{HOODD}"></rect>')
a(f'<path d="M 470 390 L 474 440 M 480 392 L 486 436" stroke="#eef1f7" stroke-width="3" stroke-linecap="round"></path>')
# hood bunched at back of neck
a(f'<path d="M 396 410 C 392 384, 408 370, 430 372 C 418 384, 414 398, 418 414 Z" fill="{HOODD}"></path>')
# head
a('<g transform="rotate(10 440 345)">')
a(f'<circle cx="440" cy="300" r="49" fill="{SK}"></circle>')
# hair: back mass flowing past the shoulders, wavy edge
a(f'<path d="M 470 258 C 446 238, 404 240, 388 268 C 376 290, 382 318, 376 346 C 370 372, 386 388, 374 412 C 364 434, 380 452, 394 444 C 400 462, 420 462, 424 446 C 436 456, 450 446, 444 430 C 438 410, 430 392, 432 370 C 432 350, 426 330, 430 310 C 436 290, 452 278, 474 276 Z" fill="{HAIR}"></path>')
a(f'<path d="M 398 300 C 392 330, 402 360, 392 390 C 386 410, 396 424, 404 430" stroke="{HAIRD}" stroke-width="5" fill="none" stroke-linecap="round"></path>')
a(f'<path d="M 414 286 C 410 316, 420 346, 414 376 C 410 396, 420 410, 426 420" stroke="{HAIRL}" stroke-width="5" fill="none" stroke-linecap="round"></path>')
# fringe sweeping forward over the forehead
a(f'<path d="M 404 268 C 420 246, 466 244, 486 272 C 476 268, 466 270, 458 278 C 452 270, 436 272, 426 284 C 420 278, 412 276, 404 280 Z" fill="{HAIR}"></path>')
a(f'<path d="M 430 262 C 448 254, 468 258, 480 270" stroke="{HAIRL}" stroke-width="4" fill="none" stroke-linecap="round"></path>')
# face
a(f'<path d="M 486 294 C 496 302, 500 312, 494 318 C 491 321, 486 321, 483 318 Z" fill="{SK}"></path>')
a(f'<path d="M 462 284 Q 472 278 484 283" stroke="{HAIRD}" stroke-width="3.5" fill="none" stroke-linecap="round"></path>')
a('<circle cx="474" cy="302" r="4.5" fill="#4f8ed0"></circle><circle cx="475" cy="304" r="2.2" fill="#2b2e35"></circle><circle cx="476" cy="302.6" r="1.1" fill="#ffffff"></circle>')
a('<path d="M 468 298 Q 474 295 480 298" stroke="#2b2e35" stroke-width="2" fill="none" stroke-linecap="round"></path>')
a('<ellipse cx="466" cy="318" rx="8" ry="4.5" fill="#f2a7a0" opacity="0.55"></ellipse>')
a('<path d="M 474 331 Q 481 337 489 330" stroke="#c0705a" stroke-width="3" fill="none" stroke-linecap="round"></path>')
a('</g>')
# near arm (perch): upper arm down, forearm forward, horizontal
a(f'<path d="M 452 404 L 462 522 L 612 546" stroke="{HOODL}" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
a(f'<path d="M 596 532 L 594 560" stroke="{HOODD}" stroke-width="8" stroke-linecap="round"></path>')
a(f'<ellipse cx="626" cy="550" rx="17" ry="12" fill="{SK}"></ellipse>')
a(f'<path d="M 636 556 C 646 560, 650 552, 642 546" fill="{SKD}"></path>')

# ---------------- the cockatiel (bowed, folded, blissful) ----------------
BIRD = '''<g transform="translate(422 71.5) scale(0.5)">
<g transform="rotate(20 276 905)">
<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"></path>
<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"></path>
<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"></ellipse>
<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"></ellipse>
<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"></path>
<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"></path>
<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>
<ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>
</g>
<g transform="translate(76 128) rotate(62 310 645)">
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
a(BIRD)

# scratching hand on the back of her head
a(f'<ellipse cx="594" cy="414" rx="16" ry="12" fill="{SK}"></ellipse>')
for (x, y) in [(586, 427), (597, 431), (608, 428)]:
    a(f'<ellipse cx="{x}" cy="{y}" rx="5.5" ry="9" fill="{SK}"></ellipse>')

# hearts floating up and to the right
a(heart(664, 400, 0.75))
a(heart(704, 350, 1.05))
a(heart(752, 290, 1.4))

a('</g>')
open('/home/claude/gen3/inner.svg', 'w').write("\n".join(P))
