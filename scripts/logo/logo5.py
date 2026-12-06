# Take five (final since Nov 29; tail moved behind the perch Dec 6): "Tiny / Bird" in a square, bird beside it, on a wavy forked branch perch bolted to the border (plain, faint cage bars, or arched top).
import os
import sys, math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from outline import text_path
from birdparts import CREST, BIRD, TAIL, BODY
TR=-0.03; TW, BW = 1.981, 1.855

def catmull(pts, n=12):
    out=[]
    P=[pts[0]]+pts+[pts[-1]]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1],P[i],P[i+1],P[i+2]
        for j in range(n):
            t=j/n; t2=t*t; t3=t2*t
            out.append(tuple(0.5*((2*p1[k])+(-p0[k]+p2[k])*t+(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*t2+(-p0[k]+3*p1[k]-3*p2[k]+p3[k])*t3) for k in (0,1)))
    out.append(pts[-1]); return out
def ytop_at(samples,x):
    for (x1,y1),(x2,y2) in zip(samples,samples[1:]):
        if x1<=x<=x2: return y1+(y2-y1)*(x-x1)/(x2-x1)
    return samples[-1][1]
def f(v): return f'{v:.1f}'

def logo(X,Y,S,bg,c1,c2,line,uid,style='plain',faint='#dcc195'):
    o=[]
    k=S/440; fT=S/(TW+3*TR); fB=S/(BW+3*TR); GAP=0.08*S
    lw=max(2.0,0.016*S); ins=0.035*S
    fx=X-0.17*S; fy=Y-(0.30*S if style=='arch' else 0.13*S); fx2=X+1.96*S; fy2=Y+1.24*S
    bx=X+S+GAP; feet=bx+118*k
    ix,iy,ix2,iy2=fx+ins,fy+ins,fx2-ins,fy2-ins; r=0.05*S; ro=0.07*S
    if style=='arch':
        ah=0.24*S   # height of the arch above its springing line
        border=(f'M {f(ix)} {f(iy2-r)} L {f(ix)} {f(iy+ah)} A {f((ix2-ix)/2)} {f(ah)} 0 0 1 {f(ix2)} {f(iy+ah)} '
                f'L {f(ix2)} {f(iy2-r)} Q {f(ix2)} {f(iy2)} {f(ix2-r)} {f(iy2)} L {f(ix+r)} {f(iy2)} Q {f(ix)} {f(iy2)} {f(ix)} {f(iy2-r)} Z')
        card=(f'M {f(fx)} {f(fy2-ro)} L {f(fx)} {f(iy+ah)} A {f((fx2-fx)/2)} {f(ah+ins)} 0 0 1 {f(fx2)} {f(iy+ah)} '
              f'L {f(fx2)} {f(fy2-ro)} Q {f(fx2)} {f(fy2)} {f(fx2-ro)} {f(fy2)} L {f(fx+ro)} {f(fy2)} Q {f(fx)} {f(fy2)} {f(fx)} {f(fy2-ro)} Z')
    else:
        border=(f'M {f(ix)} {f(iy+r)} Q {f(ix)} {f(iy)} {f(ix+r)} {f(iy)} L {f(ix2-r)} {f(iy)} Q {f(ix2)} {f(iy)} {f(ix2)} {f(iy+r)} '
                f'L {f(ix2)} {f(iy2-r)} Q {f(ix2)} {f(iy2)} {f(ix2-r)} {f(iy2)} L {f(ix+r)} {f(iy2)} Q {f(ix)} {f(iy2)} {f(ix)} {f(iy2-r)} Z')
        card=None
    if card: o.append(f'<path d="{card}" fill="{bg}"/>')
    else: o.append(f'<rect x="{f(fx)}" y="{f(fy)}" width="{f(fx2-fx)}" height="{f(fy2-fy)}" rx="{f(ro)}" fill="{bg}"/>')
    o.append(f'<defs><clipPath id="cl{uid}"><path d="{border}"/></clipPath></defs>')
    if style=='faint':
        # tone-on-tone cage bars across the whole card
        o.append(f'<g clip-path="url(#cl{uid})">')
        n=int((ix2-ix)/(0.12*S)); step=(ix2-ix)/n
        for i in range(1,n):
            o.append(f'<rect x="{f(ix+i*step-lw*0.45)}" y="{f(iy)}" width="{f(lw*0.9)}" height="{f(iy2-iy)}" fill="{faint}"/>')
        for hy in (iy+0.05*S, iy2-0.05*S):
            o.append(f'<rect x="{f(ix)}" y="{f(hy)}" width="{f(ix2-ix)}" height="{f(lw*0.9)}" fill="{faint}"/>')
        o.append('</g>')
    o.append(f'<path d="{border}" fill="none" stroke="{line}" stroke-width="{f(lw)}"/>')
    if style=='arch':
        # hanging ring at the top of the arch, like a cage's
        cxm=(fx+fx2)/2; top=fy
        o.append(f'<circle cx="{f(cxm)}" cy="{f(top-0.06*S)}" r="{f(0.055*S)}" fill="none" stroke="{line}" stroke-width="{f(lw*1.1)}"/>')
        o.append(f'<rect x="{f(cxm-lw*0.7)}" y="{f(top-0.01*S)}" width="{f(lw*1.4)}" height="{f(ins+0.012*S)}" fill="{line}"/>')
    bars=[ix]
    # lettering
    o.append(f'<path d="{text_path("Tiny",X+0.0156*fT,Y+0.71875*fT,fT,TR*fT)}" fill="{c1}"/>')
    o.append(f'<path d="{text_path("Bird",X+0.03125*fB,Y+S-0.0156*fB,fB,TR*fB)}" fill="{c2}"/>')
    # branch: top edge through these points (a lazy ~), forking at the right
    x0=ix+lw*0.5; base=Y+S
    xe=X+1.87*S; fork=X+1.67*S
    pts=[(x0,base+0.075*S),(X+0.08*S,base+0.006*S),(X+0.5*S,base-0.008*S),(X+0.97*S,base+0.004*S),(feet,base-0.03*S),(X+1.48*S,base+0.06*S),(X+1.7*S,base+0.045*S),(xe,base+0.06*S)]
    top=catmull(pts)
    th=lambda x: 0.085*S-(x-x0)/(xe-x0)*0.025*S
    yb=ytop_at(top,feet)
    WOOD,CUT,RING='#7a5a44','#e3cba0','#c9a477'
    def cut_end(cx,cy,w,ang):
        o.append(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(w*0.24)}" ry="{f(w/2)}" transform="rotate({ang:.1f} {f(cx)} {f(cy)})" fill="{CUT}"/>')
        o.append(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(w*0.11)}" ry="{f(w/4)}" transform="rotate({ang:.1f} {f(cx)} {f(cy)})" fill="none" stroke="{RING}" stroke-width="{f(max(1,0.005*S))}"/>')
    # her tail goes BEHIND the perch: draw it before any wood (the rest of her is drawn last)
    btf=f'translate({f(bx)} {f(yb+0.022*S)}) scale({-k:.4f} {k:.4f}) translate(-394 -910)'
    o.append(f'<g transform="{btf}">{TAIL}</g>')
    # side branch of the fork: grows out of the main branch's top and curves up and to the right, tapering
    ft=ytop_at(top,fork)
    B=(fork-0.02*S, ft+0.04*S); C=(fork+0.09*S, ft-0.02*S); E=(fork+0.17*S, ft-0.17*S)
    wb,we=0.08*S,0.048*S
    L_,R_=[],[]
    N=24
    for i in range(N+1):
        t=i/N
        px=(1-t)**2*B[0]+2*(1-t)*t*C[0]+t*t*E[0]; py=(1-t)**2*B[1]+2*(1-t)*t*C[1]+t*t*E[1]
        dx=2*(1-t)*(C[0]-B[0])+2*t*(E[0]-C[0]); dy=2*(1-t)*(C[1]-B[1])+2*t*(E[1]-C[1]); Ln=math.hypot(dx,dy)
        nx,ny=-dy/Ln,dx/Ln; w=(wb+(we-wb)*t**0.7)/2
        L_.append((px+nx*w,py+ny*w)); R_.append((px-nx*w,py-ny*w))
    d='M '+' L '.join(f'{f(x)} {f(y)}' for x,y in L_)+' L '+' L '.join(f'{f(x)} {f(y)}' for x,y in reversed(R_))+' Z'
    o.append(f'<path d="{d}" fill="{WOOD}"/>')
    sdx,sdy=E[0]-C[0],E[1]-C[1]
    cut_end(E[0],E[1],we,math.degrees(math.atan2(sdy,sdx)))
    # main branch body, tapering to a cut end
    bot=[(x,y+th(x)) for x,y in top]
    d='M '+' L '.join(f'{f(x)} {f(y)}' for x,y in top)+' L '+' L '.join(f'{f(x)} {f(y)}' for x,y in reversed(bot))+' Z'
    o.append(f'<path d="{d}" fill="{WOOD}"/>')
    ey=ytop_at(top,xe)+th(xe)/2
    p1=top[-2]; ang=math.degrees(math.atan2(top[-1][1]-p1[1],top[-1][0]-p1[0]))
    cut_end(xe,ey,th(xe),ang)
    hl=' L '.join(f'{f(x)} {f(y+0.012*S)}' for x,y in top[4:] if x<fork-0.05*S)
    o.append(f'<path d="M {hl}" stroke="#9a7658" stroke-width="{f(0.012*S)}" fill="none" stroke-linecap="round"/>')
    sh=' L '.join(f'{f(x)} {f(y+th(x)-0.01*S)}' for x,y in top[4:] if x<xe-0.03*S)
    o.append(f'<path d="M {sh}" stroke="#5b4636" stroke-width="{f(0.014*S)}" fill="none" stroke-linecap="round"/>')
    for fr,wl in ((0.1,0.1),(0.28,0.07),(0.47,0.11),(0.66,0.08),(0.84,0.06)):
        xx=x0+(fork-0.06*S-x0)*fr; yy=ytop_at(top,xx)+th(xx)*0.55; y2=ytop_at(top,xx+wl*S)+th(xx)*0.55
        o.append(f'<path d="M {f(xx)} {f(yy)} Q {f(xx+wl*S/2)} {f((yy+y2)/2-0.008*S)} {f(xx+wl*S)} {f(y2)}" stroke="#5b4636" stroke-width="{f(max(1.2,0.006*S))}" fill="none" stroke-linecap="round" opacity="0.8"/>')
    for fr in (0.2,0.57):
        xx=x0+(fork-0.06*S-x0)*fr; yy=ytop_at(top,xx)+th(xx)*0.5
        o.append(f'<ellipse cx="{f(xx)}" cy="{f(yy)}" rx="{f(0.017*S)}" ry="{f(0.013*S)}" fill="#5b4636"/><ellipse cx="{f(xx)}" cy="{f(yy-0.002*S)}" rx="{f(0.008*S)}" ry="{f(0.006*S)}" fill="#9a7658"/>')
    # bolt: threaded rod through the bars, washer against the outer bar, wing nut outside the cage
    cy=ytop_at(top,x0)+th(x0)/2; rh=0.016*S
    o.append(f'<rect x="{f(ix-0.1*S)}" y="{f(cy-rh)}" width="{f(x0-ix+0.1*S)}" height="{f(2*rh)}" fill="#9aa0a8"/>')
    for i in range(7):
        o.append(f'<rect x="{f(ix-0.095*S+i*0.014*S)}" y="{f(cy-rh)}" width="{f(0.005*S)}" height="{f(2*rh)}" fill="#7d838c"/>')
    for bxx in bars[1:]:
        o.append(f'<rect x="{f(bxx-lw/2)}" y="{f(cy-rh-1)}" width="{f(lw)}" height="{f(2*rh+2)}" fill="{line}"/>')
    o.append(f'<rect x="{f(ix-lw/2-0.022*S)}" y="{f(cy-0.06*S)}" width="{f(0.022*S)}" height="{f(0.12*S)}" rx="{f(0.006*S)}" fill="#c3c8cf"/>')
    wn=ix-0.075*S
    o.append(f'<path d="M {f(wn)} {f(cy-0.02*S)} L {f(wn-0.025*S)} {f(cy-0.075*S)} L {f(wn+0.01*S)} {f(cy-0.075*S)} L {f(wn+0.025*S)} {f(cy-0.02*S)} Z M {f(wn)} {f(cy+0.02*S)} L {f(wn-0.025*S)} {f(cy+0.075*S)} L {f(wn+0.01*S)} {f(cy+0.075*S)} L {f(wn+0.025*S)} {f(cy+0.02*S)} Z" fill="#b0b6be"/>')
    o.append(f'<rect x="{f(wn-0.008*S)}" y="{f(cy-0.03*S)}" width="{f(0.04*S)}" height="{f(0.06*S)}" rx="{f(0.008*S)}" fill="#c3c8cf"/>')
    # the bird, feet on the branch
    o.append(f'<g transform="{btf}">{BODY}</g>')
    return '\n'.join(o)

if __name__=='__main__':
    BG='#e8cfa8'
    o=['<rect width="1920" height="1080" fill="#eef1f4"/>',
       '<text x="60" y="80" font-family="Space Grotesk, sans-serif" font-weight="700" font-size="40" fill="#3d4463">Tiny bird. Logo, take five. (sand, no cage strip)</text>']
    S=250
    opts=[('plain','1. Plain border, branch bolted straight through it'),
          ('faint','2. Faint cage bars across the whole card, tone on tone'),
          ('arch','3. Arched top with a hanging ring, like a cage roof')]
    for i,(st,lab) in enumerate(opts):
        X=60+i*620+0.17*S+30; Y=400
        o.append(f'<text x="{60+i*620+10}" y="250" font-family="Inter, sans-serif" font-size="20" fill="#4a5068">{lab}</text>')
        o.append(logo(X,Y,S,BG,'#c9673f','#6b7fa8','#c9673f',f'v{i}',style=st))
    open(sys.argv[1],'w').write('\n'.join(o))
