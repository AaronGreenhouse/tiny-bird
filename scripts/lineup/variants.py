# Tiny bird: outfit variant sheets (practice). Writes var_<kind>.svg (inner svg, 1920x1080) next to itself.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'scene.py')).read()
exec(src[:src.index('# ---------- scene ----------')])

FYV = 900
HEIGHT = {'elder': 72, 'man': 72, 'mother': 60, 'girl': 65, 'sister': 62, 'brother': 62}
RAD = {'elder': 54, 'man': 54, 'mother': 46, 'girl': 49, 'sister': 47, 'brother': 49}
TITLE = {'elder': 'The older brother.', 'man': 'The man.', 'mother': 'The mother.', 'girl': 'The girl.', 'sister': 'The sister.', 'brother': 'The boy.'}
NOTE = {'elder': 'Fitted T-shirts and jeans or chinos; colours vary. Curls and stubble stay.',
        'man': 'Same head, hair and build; only the clothes change.',
        'mother': 'Slim-fit pants and a sweater, always her glasses.',
        'girl': 'Always nicely matched: accessories pick up one colour.',
        'sister': 'Always loose and comfy: oversized tops, baggy pants.',
        'brother': 'T-shirt and shorts, colours vary. Always smiling.'}
V = {
 'man': [
  ('Weekend', 'navy sweater, khaki chinos', dict(top='#3d4463', sleeve='#323856', pants='#c9a45c', pantsd='#b08e4c', shoes='#eef1f7', shoesd='#c9d1ea')),
  ('Office', 'pale blue shirt, charcoal trousers', dict(top='#9fb4d8', sleeve='#8aa1c8', collar='#b9cae6', pants='#2f3347', pantsd='#262a3b')),
  ('Summer', 'rust T-shirt, jeans', dict(top='#c9673f', sleeve='#b05a36', collar='#b05a36', short=True, pants='#6b7fa8', pantsd='#5b6e96', shoes='#eef1f7', shoesd='#c9d1ea')),
  ('Winter', 'brown sweater, red scarf', dict(top='#6b5240', sleeve='#5b4636', collar='#6b5240', scarf='#c9473a', scarfd='#a83a33')),
 ],
 'mother': [
  ('Sage', 'sage sweater, navy pants', dict(top='#6f9a6a', topd='#5e8a5a', pant='#3d4463', pantd='#323856')),
  ('Evening', 'plum sweater, black pants', dict(top='#8c6b8f', topd='#775a7a', pant='#2b2e35', pantd='#22252b', flat='#2b2e35', flatd='#22252b')),
  ('Weekend', 'cream sweater, slim jeans', dict(top='#e9e2d2', topd='#d8cfc0', pant='#6b7fa8', pantd='#5b6e96', flat='#c9a45c', flatd='#ad8a46')),
  ('Winter', 'navy sweater, mustard scarf', dict(top='#3d4463', topd='#323856', pant='#2f3347', pantd='#262a3b', scarf='#c9a45c', scarfd='#ad8a46')),
 ],
 'girl': [
  ('Sage and cream', 'accents in deep green', dict(top='#6f9a6a', topd='#5e8a5a', jean='#e9e2d2', jeand='#d8cfc0', tan='#4f6b5c', tand='#435c4f')),
  ('Navy and red', 'white jeans, red accents', dict(top='#3d4463', topd='#323856', jean='#eef1f7', jeand='#d8dde8', tan='#c9473a', tand='#a83a33')),
  ('Blush and grey', 'accents in rose', dict(top='#f2a7a0', topd='#e3938c', jean='#7d8aa6', jeand='#6b7790', tan='#c97f7a', tand='#b06a66')),
  ('Mustard and denim', 'accents in terracotta', dict(top='#f2b632', topd='#d99e22', jean='#3d4463', jeand='#323856', tan='#b5694e', tand='#9a5940')),
 ],
 'sister': [
  ('Forest hoodie', 'baggy cream pants', dict(top='#4f6b5c', topd='#435c4f', rib='#435c4f', pant='#e9e2d2', pantd='#d8cfc0')),
  ('Rust sweatshirt', 'charcoal joggers', dict(top='#c9673f', topd='#b05a36', rib='#b05a36', pant='#3d4463', pantd='#323856')),
  ('Mustard sweatshirt', 'sage joggers', dict(top='#c9a45c', topd='#b08e4c', rib='#b08e4c', pant='#6f9a6a', pantd='#5e8a5a', shoes='#3d4463', shoesd='#323856')),
  ('Big blue sweater', 'red scarf, dark joggers', dict(top='#6b7fa8', topd='#5b6e96', rib='#5b6e96', pant='#2f3347', pantd='#262a3b', scarf='#c9473a', scarfd='#a83a33')),
 ],
 'elder': [
  ('Forest tee', 'khaki chinos, white sneakers', dict(tee='#4f6b5c', teed='#435c4f', jean='#c9a45c', jeand='#b08e4c', boot='#eef1f7', bootd='#c9d1ea')),
  ('Navy tee', 'light jeans, tan boots', dict(tee='#3d4463', teed='#323856', jean='#9fb4d8', jeand='#8aa1c8', boot='#c9a45c', bootd='#ad8a46')),
  ('Mustard tee', 'charcoal jeans, dark boots', dict(tee='#f2b632', teed='#d99e22', jean='#2f3347', jeand='#262a3b', boot='#2b2e35', bootd='#22252b')),
  ('Cool day', 'white tee, black jeans, red scarf', dict(tee='#eef1f7', teed='#d8dde8', jean='#2b2e35', jeand='#22252b', boot='#5b4636', bootd='#4a3a30', scarf='#c9473a', scarfd='#a83a33')),
 ],
 'brother': [
  ('Red tee', 'khaki shorts, blue sneakers', dict(tee='#c9473a', teed='#a83a33', shorts='#c9a45c', shortsd='#b08e4c', shoes='#6b7fa8', shoesd='#5b6e96')),
  ('Green tee', 'navy shorts', dict(tee='#6f9a6a', teed='#5e8a5a', stripe='#f2b632', shorts='#3d4463', shortsd='#323856')),
  ('Blue tee', 'grey shorts, white sneakers', dict(tee='#6b7fa8', teed='#5b6e96', stripe='#f2b632', shorts='#7d8aa6', shortsd='#6b7790', shoes='#eef1f7', shoesd='#c9d1ea')),
  ('White tee', 'denim shorts, black sneakers', dict(tee='#eef1f7', teed='#d8dde8', stripe='#c9473a', shorts='#5b6e96', shortsd='#4a5a80', shoes='#2b2e35', shoesd='#22252b')),
 ],
}
XS = [600, 940, 1280, 1620]

def frame(title, note, body, labels):
    P = [f'<rect x="0" y="0" width="1920" height="1080" fill="#dfe6ee"/>',
         f'<rect x="0" y="{FYV}" width="1920" height="180" fill="#efe9de"/>',
         f'<rect x="0" y="{FYV-2}" width="1920" height="6" fill="#d8cfc0"/>']
    P.append(body)
    for x, (lab, sub) in zip(XS, labels):
        P.append(f'<text x="{x}" y="{FYV+70}" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="30" fill="#262b40">{lab}</text>')
        P.append(f'<text x="{x}" y="{FYV+102}" text-anchor="middle" font-family="Inter" font-size="19" fill="#3d4463">{sub}</text>')
    P.append(f'<text x="64" y="500" font-family="Space Grotesk" font-weight="700" font-size="52" fill="#262b40">{title}</text>')
    P.append('<text x="64" y="553" font-family="Space Grotesk" font-weight="700" font-size="52" fill="#262b40">Four looks.</text>')
    words = note.split(' '); lines = ['']
    for w in words:
        if len(lines[-1]) + len(w) > 30: lines.append('')
        lines[-1] = (lines[-1] + ' ' + w).strip()
    for i, l in enumerate(lines):
        P.append(f'<text x="66" y="{598+28*i}" font-family="Inter" font-size="20" fill="#3d4463">{l}</text>')
    P.append(f'<text x="66" y="{598+28*len(lines)+14}" font-family="Inter" font-size="16" fill="#7d8aa6">Practice sheet, not canonical.</text>')
    return '\n'.join(P)

for kind, vs in V.items():
    body = []
    Hp = HEIGHT[kind] * 2.54 * PXCM
    for i, (x, (lab, sub, o)) in enumerate(zip(XS, vs)):
        svg, _ = person(kind, Hp, RAD[kind], o)
        svg = svg.replace('buzzClip', f'buzzClip{i}').replace('elderFace', f'elderFace{i}')
        body.append(f'<g transform="translate({x} {FYV})">{svg}</g>')
    open(os.path.join(HERE, f'var_{kind}.svg'), 'w').write(frame(TITLE[kind], NOTE[kind], '\n'.join(body), [(l, s) for l, s, _ in vs]))

# ---------- the bird: four accessories ----------
CREST = '''<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"/>
<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"/>
<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"/>'''
ACC = {
 'glasses': ('<path d="M 324 637 L 292 630" stroke="#2b2e35" stroke-width="3.5" stroke-linecap="round"/>'
             '<circle cx="339" cy="640" r="15" fill="#ffffff" fill-opacity="0.25" stroke="#2b2e35" stroke-width="3.5"/>'
                          ''),
 'winter': ('<path d="M 254 690 C 280 716, 330 720, 360 694 L 366 712 C 334 742, 276 738, 246 708 Z" fill="#6b7fa8"/>'
            '<path d="M 262 706 L 252 790 L 276 794 L 286 714 Z" fill="#6b7fa8"/>'
            '<path d="M 258 740 L 280 744 M 255 762 L 278 766" stroke="#eef1f7" stroke-width="6"/>'
            '<path d="M 254 794 L 252 806 M 262 795 L 261 807 M 270 796 L 270 808" stroke="#6b7fa8" stroke-width="4" stroke-linecap="round"/>'
            '<path d="M 252 606 C 262 556, 344 548, 364 596 C 330 584, 288 588, 252 606 Z" fill="#c9673f"/>'
            '<path d="M 248 604 C 290 584, 332 582, 368 598 L 370 614 C 334 600, 290 602, 250 620 Z" fill="#b05a36"/>'
            + CREST.replace('fill="#c3c6cb"', 'fill="#c3c6cb" opacity="0"') +
            '<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"/>'
            '<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"/>'
            '<circle cx="342" cy="566" r="14" fill="#f2b632"/>'),
 'party': ('<path d="M 318 596 L 366 612 L 372 520 Z" fill="#4f6b5c"/>'
           '<circle cx="340" cy="590" r="4.5" fill="#f2b632"/><circle cx="356" cy="572" r="4.5" fill="#f2b632"/><circle cx="352" cy="600" r="4" fill="#e0525a"/><circle cx="364" cy="548" r="4" fill="#e0525a"/>'
           '<circle cx="372" cy="518" r="11" fill="#e0525a"/>'
                      '<rect x="420" y="560" width="14" height="8" fill="#f2b632" transform="rotate(20 427 564)"/><rect x="440" y="610" width="12" height="8" fill="#6b7fa8" transform="rotate(-30 446 614)"/>'
           '<rect x="410" y="650" width="12" height="7" fill="#e0525a" transform="rotate(45 416 653)"/><rect x="160" y="560" width="12" height="8" fill="#6f9a6a" transform="rotate(-20 166 564)"/>'
           '<rect x="140" y="640" width="12" height="7" fill="#f2b632" transform="rotate(30 146 643)"/>'),
 'fancy': ('<path d="M 330 714 L 306 698 L 308 732 Z" fill="#c9473a"/><path d="M 330 714 L 354 700 L 352 734 Z" fill="#c9473a"/>'
           '<rect x="322" y="706" width="16" height="16" rx="4" fill="#a83a33"/>'),
}
EYE_HAPPY = ('<circle cx="310" cy="645" r="0" fill="none"/>')
def bird(acc, happy=False):
    b = BIRD
    if acc == 'party':
        # happy closed eye, blush and beak crease
        b = b.replace('<circle cx="336" cy="640" r="6" fill="#2b2e35"/><circle cx="338" cy="637.5" r="2" fill="#ffffff"/>',
                      '<path d="M 326 644 Q 336 632 346 644" stroke="#2b2e35" stroke-width="4" fill="none" stroke-linecap="round"/>'
                      '<ellipse cx="346" cy="664" rx="11" ry="7" fill="#f2a7a0" opacity="0.7"/>'
                      '<path d="M 358 664 Q 362 670 368 668" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    if acc == 'glasses':
        b = b.replace('<circle cx="310" cy="645" r="62" fill="#f4f4f2"/>', '<circle cx="310" cy="645" r="62" fill="#f4f4f2"/><path d="M 322 624 Q 334 616 348 622" stroke="#c3c6cb" stroke-width="4" fill="none" stroke-linecap="round"/>')
    return b + ACC[acc]
BL = [('Studious', 'tiny round reading glasses', 'glasses'), ('Wintry', 'bobble hat and knitted scarf', 'winter'),
      ('Celebrating', 'party hat and confetti', 'party'), ('Fancy', 'a red bow tie', 'fancy')]
PY = 740
body = []
feet = []
for x, (_, _, acc) in zip(XS, BL):
    lift = 25 if acc == 'glasses' else 0
    tr = f'translate({x} {PY-lift}) scale(0.9) translate(-276 -905)'
    body.append(f'<g transform="{tr}">{bird(acc)}</g>')
    if not lift:
        feet.append(f'<g transform="{tr}"><ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"/><ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"/></g>')
body.append(f'<rect x="420" y="{PY}" width="1440" height="18" rx="9" fill="#6b5240"/>')
body.append(f'<rect x="440" y="{PY+18}" width="16" height="{FYV-PY-18}" fill="#5b4636"/><rect x="1824" y="{PY+18}" width="16" height="{FYV-PY-18}" fill="#5b4636"/>')
# the book sits on the perch in front of the studious bird
body.append(f'<g transform="translate({XS[0]} {PY-25}) scale(0.9) translate(-276 -905)"><path d="M 200 905 L 360 905 L 352 930 L 206 930 Z" fill="#6b7fa8"/><rect x="206" y="912" width="146" height="10" fill="#eef1f7"/><ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"/><ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"/></g>')
body += feet
P = frame('The bird.', 'Accessories tell her mood at a glance. The crest, white face and long tail always show.', '\n'.join(body), [(l, s) for l, s, _ in BL])
P = P.replace('>Four looks.<', '>Four moods.<')
open(os.path.join(HERE, 'var_bird.svg'), 'w').write(P)
print('ok')
