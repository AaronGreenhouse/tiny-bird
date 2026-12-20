# The party bird (party hat, horn) shared by the New Year promo scenes
CREST = '''<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"/>
<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"/>
<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"/>'''
TAIL = ('<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"/>'
        '<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"/>')

def bird_body(tilt=-8):
    """Side-view bird from drawings.md minus the tail (draw TAIL first): party hat, happy squeezed-shut eye,
    blush and a striped party horn in her beak. tilt turns the head group (and the horn) around (310, 645)."""
    p = ['<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"/>',
         '<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"/>',
         '<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"/>',
         '<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"/>',
         '<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"/><ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"/>']
    h = [CREST, '<circle cx="310" cy="645" r="62" fill="#f4f4f2"/>']
    # party hat (from the "Four moods" sheet), tipped forward on her head, crest still in front of it at the back
    h.append('<path d="M 300 596 L 362 610 L 352 506 Z" fill="#6b7fa8"/>'
             '<path d="M 341 532 L 356 548 L 358 568 L 333 552 Z" fill="#eef1f7"/>'
             '<path d="M 326 568 L 359 586 L 361 606 L 318 590 Z" fill="#eef1f7"/>'
             '<path d="M 296 592 L 364 606 L 362 618 L 294 604 Z" fill="#f2b632"/>'
             '<circle cx="352" cy="504" r="12" fill="#f2b632"/>')
    h.append(CREST)
    # happy, squeezed-shut eye and blush: she's blowing hard
    h.append('<path d="M 326 646 Q 336 634 346 646" stroke="#2b2e35" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
             '<ellipse cx="344" cy="668" rx="13" ry="8" fill="#f2a7a0" fill-opacity="0.7"/>')
    h.append('<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"/>')
    # party horn: mouthpiece in the beak tip, a striped paper tube blown straight out, ending in a little curl
    h.append('<rect x="380" y="657" width="22" height="13" rx="4" fill="#c9673f"/>')
    x = 398
    for k in range(8):
        col = '#e0525a' if k % 2 == 0 else '#eef1f7'
        h.append(f'<rect x="{x + k*24}" y="{656 - k*0.6:.1f}" width="25" height="{18 + k*0.5:.1f}" fill="{col}"/>')
    h.append('<path d="M 590 652 C 626 646, 640 618, 622 602 C 606 590, 588 606, 600 618 C 608 626, 618 618, 612 612" '
             'stroke="#e0525a" stroke-width="16" fill="none" stroke-linecap="round"/>')
    # a little fringe of tassels at the tube's mouth
    h.append('<path d="M 594 650 L 612 640 M 596 672 L 616 680" stroke="#f2b632" stroke-width="5" stroke-linecap="round"/>')
    return "".join(p) + f'<g transform="rotate({tilt} 310 645)">' + ''.join(h) + '</g>'

