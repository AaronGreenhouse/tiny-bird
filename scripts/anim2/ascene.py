# Scene for "Tiny bird. Senior reviewer." (animated): the still's artwork (still_inner.svg) with per-frame settings.
# build(p) with an empty dict reproduces the still exactly (except the "?" and beak, hidden by default).
import re
STILL = open('/home/claude/anim2/still_inner.svg').read()
# the three code lines he types during the clip: (y, [(x, width, colour)...])
TYPED = [(548, [(676, 61, '#6f9a6a')]),
         (562, [(676, 37, '#8fb3e0'), (720, 51, '#c9673f'), (778, 42, '#c9673f'), (827, 59, '#f2b632')]),
         (576, [(676, 36, '#c9d1ea'), (719, 36, '#c9d1ea'), (762, 30, '#8fb3e0'), (799, 20, '#c9d1ea')])]
def line_len(segs): return segs[-1][0] + segs[-1][1] - segs[0][0]
def g(p, k, d): return float(p.get(k, d))
def build(p):
    s = STILL
    # ---- the code he types: TL = lines typed so far (2.5 means two lines done, half the third) ----
    tl = g(p, 'TL', 3)
    cur = None
    for i, (y, segs) in enumerate(TYPED):
        f = max(0.0, min(1.0, tl - i))
        x0 = segs[0][0]; reach = x0 + f * line_len(segs)
        for (x, w, c) in segs:
            old = f'<rect x="{x}" y="{y}" width="{w}" height="4" rx="2" fill="{c}"></rect>'
            assert old in s, old
            vis = max(0.0, min(w, reach - x))
            s = s.replace(old, f'<rect x="{x}" y="{y}" width="{vis:.1f}" height="4" rx="2" fill="{c}"></rect>' if vis > 0.5 else '')
        for w in (8, 12):
            old = f'<rect x="610" y="{y}" width="{w}" height="4" rx="2" fill="#3d4463"></rect>'
            if old in s and tl <= i: s = s.replace(old, '')
        if i <= tl < i + 1 or (i == 2 and tl >= 3): cur = (reach + 3 if f > 0 else x0, y - 3)
    # cursor: at the end of what he typed, or on the highlighted line once she has found the bug (CUR=1)
    old = '<rect x="732" y="512" width="2" height="10" fill="#eef1f7"></rect>'
    if g(p, 'CUR', 1) < 0.5 and cur:
        on = g(p, 'BLINK', 1) > 0.5
        s = s.replace(old, f'<rect x="{cur[0]:.1f}" y="{cur[1]}" width="2" height="10" fill="#eef1f7"></rect>' if on else '')
    # the highlighted bug line
    s = s.replace('<rect x="666" y="501" width="306" height="13" fill="#c9673f" opacity="0.28"></rect>',
                  f'<rect x="666" y="501" width="306" height="13" fill="#c9673f" opacity="{g(p, "HL", 0.28):.3f}"></rect>')
    # ---- the man: head tilt HT (deg, negative = up toward her), eye glance EY, brow lift BR ----
    ht = g(p, 'HT', 0); ey = g(p, 'EY', 0); br = g(p, 'BR', 0)
    s = s.replace('<g transform="translate(428 524)">', f'<g transform="translate(428 524) rotate({ht:.2f} -13 56)">')
    s = s.replace('<path d="M 30 -16 Q 40 -23 51 -19"', f'<path transform="translate(0 {-5 * br:.2f})" d="M 30 -16 Q 40 -23 51 -19"')
    s = s.replace('<circle cx="42" cy="-2" r="3.5"', f'<circle cx="{42 + 0.5 * ey:.2f}" cy="{-2 - 2.5 * ey:.2f}" r="3.5"')
    # typing: the forearm and hand dip a little on each keystroke (TY, deg)
    arm = '<path d="M 404 690 L 586 700 L 588 722 L 400 714 Z" fill="#435c4f"></path>\n<ellipse cx="598" cy="708" rx="18" ry="9" fill="#d9a27c"></ellipse>'
    assert arm in s
    s = s.replace(arm, f'<g transform="rotate({g(p, "TY", 0):.2f} 404 702)">{arm}</g>')
    # ---- the bird: body lean L, head turn H, beak open BK (0..1), body bob DY ----
    L = g(p, 'L', 42); H = g(p, 'H', -49); bk = g(p, 'BK', 0); dy = g(p, 'DY', 0)
    s = s.replace('<g transform="translate(128 76) scale(0.5)">', f'<g transform="translate(128 {76 + dy:.2f}) scale(0.5)">')
    s = s.replace('<g transform="rotate(42 276 905)">', f'<g transform="rotate({L:.2f} 276 905)">')
    s = s.replace('<g transform="rotate(-49.0 310 645)">', f'<g transform="rotate({H:.2f} 310 645)">')
    beak = '<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"></path>'
    assert beak in s
    if bk > 0.01:
        lower = (f'<ellipse cx="366" cy="664" rx="10" ry="{4 + 9 * bk:.1f}" fill="#5a3f3f"></ellipse>'
                 f'<path transform="rotate({38 * bk:.2f} 358 662)" d="M 357 660 C 366 668, 374 676, 376 684 C 366 684, 358 676, 354 668 Z" fill="#8a807d"></path>')
        s = s.replace(beak, lower + f'<g transform="rotate({-14 * bk:.2f} 360 652)">{beak}</g>')
    # crest lift CR (0..1): the three crest feathers swing up about 16 deg
    cr = g(p, 'CR', 0)
    if cr > 0.001:
        i0 = s.index('<path d="M 292 596'); i1 = s.index('<circle cx="310" cy="645" r="62"')
        s = s[:i0] + f'<g transform="rotate({16 * cr:.2f} 312 600)">' + s[i0:i1] + '</g>' + s[i1:]
    # ---- the "?" above his head ----
    qm = g(p, 'QM', 0)
    if qm > 0.001:
        sc = 0.6 + 0.4 * min(1, qm * 1.25) + 0.1 * max(0, 1 - abs(qm - 0.8) / 0.2)
        s += (f'<g transform="translate(508 452) scale({sc:.3f})" opacity="{min(1, qm):.3f}">'
              f'<text x="0" y="0" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="54" fill="#262b40">?</text></g>')
    return s
