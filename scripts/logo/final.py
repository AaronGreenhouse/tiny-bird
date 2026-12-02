# Final logo: "Tiny / Bird" on sand under an arched cage top with a hanging ring, bird on a forked branch bolted through the border.
import os
import sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from logo5 import logo
S=float(sys.argv[2]) if len(sys.argv)>2 else 400
X,Y=0.30*S, 0.55*S   # square's top-left inside a generous canvas
W,H=2.4*S, 2.15*S
svg=logo(X,Y,S,'#e8cfa8','#c9673f','#6b7fa8','#c9673f','f',style='arch')
open(sys.argv[1],'w').write(svg)
print(W,H)
