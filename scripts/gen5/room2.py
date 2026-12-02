import os
P = []
a = P.append

WALL, SHADOW = "#b9c8d6", "#93a5b8"
# wall, skirting, floor
a(f'<rect x="0" y="0" width="1080" height="600" fill="{WALL}"></rect>')
a('<rect x="0" y="592" width="1080" height="16" fill="#e6dfd2"></rect>')
a('<rect x="0" y="608" width="1080" height="472" fill="#b08a66"></rect>')
for y in (660, 730, 820, 930, 1050):
    a(f'<rect x="0" y="{y}" width="1080" height="3" fill="#a37e5c"></rect>')
# sun patch from an off-frame window on the left
a('<path d="M 0 640 L 300 640 L 470 1080 L 0 1080 Z" fill="#fff3d6" opacity="0.32"></path>')
# light rug under the caption
a('<ellipse cx="840" cy="922" rx="376" ry="168" fill="#d8cfc0"></ellipse>')
a('<ellipse cx="840" cy="920" rx="354" ry="150" fill="#efe9de"></ellipse>')

# ---- the T. rex shadow on the wall (wearing her crest) ----
TREX = '''<g fill="SH">
<path d="M 952 270 C 932 232, 906 206, 878 194 C 910 204, 938 232, 962 264 Z"></path>
<path d="M 962 262 C 948 222, 930 192, 908 172 C 940 190, 962 222, 974 258 Z"></path>
<path d="M 942 274 C 916 246, 886 230, 858 226 C 892 228, 924 244, 950 268 Z"></path>
<path d="M 566 372 C 640 334, 700 322, 760 330 C 820 300, 860 272, 900 262 C 940 254, 990 262, 1012 282 L 1014 300 L 960 306 L 1006 332 C 992 348, 952 350, 926 342 C 906 362, 882 376, 870 392 L 886 406 L 880 414 L 866 404 C 860 432, 850 452, 832 464 L 846 540 L 872 584 L 828 588 L 812 556 L 792 470 L 760 470 L 774 540 L 792 586 L 748 588 L 734 546 L 716 470 C 680 442, 620 402, 566 372 Z"></path>
</g>
<circle cx="962" cy="280" r="6" fill="WALL"></circle>
<path d="M 970 306 L 976 314 L 982 306 Z M 986 305 L 992 313 L 998 305 Z M 972 326 L 978 318 L 984 326 Z M 988 330 L 994 322 L 1000 330 Z" fill="WALL"></path>'''
a(TREX.replace('SH', SHADOW).replace('WALL', WALL))

