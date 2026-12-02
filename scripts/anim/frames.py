import os, math
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def lerp(a,b,t): return a+(b-a)*t
FPS=30; DUR=9.0
def params(t):
    p=dict(L='42', H='-38', LIFT='60', FL='40', PX='490', GX='566', TY='10', PS='0.8')
    # walk 0-3s: from 668 to 760; then hold; 4.5-6.2s scurry to 830
    if t < 3.0:
        u = t/3.0; bx = lerp(668, 760, u); step = int(t*4) % 2; bob = abs(math.sin(t*4*math.pi))*4
    elif t < 4.6:
        bx = 760; step = 0; bob = 0
    elif t < 6.0:
        u = (t-4.6)/1.4; bx = lerp(760, 800, ease(u)); step = int(t*7) % 2 if u < 0.95 else 0; bob = abs(math.sin(t*7*math.pi))*3*(u<0.95)
    else:
        bx = 800; step = 0; bob = 0
    p['BX']=f'{bx:.1f}'; p['BY']=f'{746-bob:.1f}'; p['STEP']=str(step); p['FPX']=f'{bx-40:.0f}'
    # tug 3.0-3.6 (lean back), slurp 3.6-4.4
    lean = 42
    if 3.0 <= t < 3.6: lean = 42 - 10*math.sin((t-3.0)/0.6*math.pi)
    p['L']=f'{lean:.1f}'; p['H']=f'{-38-(lean-42):.1f}'
    nt = 0 if t < 3.6 else ease((t-3.6)/0.8)
    p['NT']=f'{nt:.3f}'
    p['DRIP']='640' if t > 1.2 else '0'
    # man notices 5.6-6.4: head drops toward plate, ? pops 6.0-6.4
    p['HT']=f'{lerp(14, 24, ease((t-5.6)/0.8)):.1f}'
    p['QM']=f'{ease((t-6.0)/0.4):.2f}'
    cap = ease((t-6.8)/0.8)
    return p, cap
