# The bird (side view, awake, happy) from drawings.md
CREST='''<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"/>
<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"/>
<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"/>'''
# Her two tail feathers, kept apart so the logo can draw them behind the perch.
TAIL='''<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"/>
<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"/>'''
BODY='''<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"/>
<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"/>
<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"/>
<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"/>
<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"/>
<ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"/>'''+CREST+'''
<circle cx="310" cy="645" r="62" fill="#f4f4f2"/>
<circle cx="336" cy="640" r="7" fill="#2b2e35"/><circle cx="338.5" cy="637.5" r="2.2" fill="#ffffff"/>
<ellipse cx="346" cy="664" rx="13" ry="8" fill="#f2a7a0" fill-opacity="0.7"/>
<path d="M 357 662 Q 352 668 344 666" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round"/>
<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"/>'''
BIRD=TAIL+'\n'+BODY   # the whole bird, tail first (as in drawings.md)
