"""Vector illustrations shared by the Markdown and typeset note."""
from math import sqrt
import sys
from pathlib import Path

OUTPUT = Path(__file__).resolve().parents[1] / 'figures'
sys.path.insert(0, str(OUTPUT.parent / 'checks'))
INK, TEAL, RED, MUTE, LINE = '#163349','#006e70','#b44224','#405e6c','#bdcfce'
elements = []


def begin(height):
    elements.clear()
    elements.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {height}" width="840" height="{height}">')
    elements.append(f'<rect width="840" height="{height}" fill="#f2f7f6"/>')


def end(name):
    (OUTPUT / (name+'.svg')).write_text('\n'.join(elements+['</svg>', '']),encoding='utf-8')


def text(x,y,phrase,size=17,color=INK,anchor='middle',weight=400):
    elements.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
                    f'font-weight="{weight}" font-family="Libertinus Serif, Georgia, serif" '
                    f'fill="{color}">{phrase}</text>')


def path(d,color=LINE,width=1.5,dashed=False):
    dash = ' stroke-dasharray="6 6"' if dashed else ''
    elements.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" '
                    f'stroke-linecap="round" fill="none"{dash}/>')


def dot(x,y,c,r=5):
    elements.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')


def arrow(x,y,angle,c):
    elements.append(f'<path transform="translate({x} {y}) rotate({angle})" d="M-9 -6 L7 0 L-9 6 Z" fill="{c}"/>')


def saddle():
    begin(224)
    path('M402 20 V204')
    text(201,29,'Drift near a saddle',21,weight=700)
    text(621,29,'Two coherent routes',21,weight=700)
    for side in (-1,1):
        for offset in (99,74,51,25):
            curve = [(201+side*sqrt(t*t+offset**2),119+t) for t in range(-72,73,3)]
            path('M'+' L'.join(f'{x:.2f} {y}' for x,y in curve),
                 TEAL if offset==25 else LINE,3.5 if offset==25 else 1.6)
        arrow(201+side*sqrt(25**2+45**2),74,-45 if side==1 else 45,TEAL)
        arrow(201+side*sqrt(25**2+45**2),164,-135 if side==1 else 135,TEAL)
    path('M177 119 H225',RED,2.7,True)
    arrow(219,119,0,RED)
    text(201,209,'Tunneling connects neighboring contours',16.7,RED)
    path('M443 119 H503 M742 119 H801',INK,3)
    arrow(480,119,0,INK)
    arrow(793,119,0,INK)
    for level,c,label in [(45,TEAL,'Amplitude a'),(193,RED,'Amplitude b')]:
        path(f'M503 119 C565 {level} 680 {level} 742 119',c,3.5)
        arrow(625,119+(level-119)*0.75,0,c)
        text(622,level+4,label,18,c)
    for x in (503,742):
        dot(x,119,INK,7)
    text(620,125,'Relative phase',19,INK)
    end('saddle')


def gap():
    begin(139)
    lo,hi = 2.728,2.76
    pos = lambda x: 50+740*(x-lo)/(hi-lo)
    a,b=pos(443/162),pos(11/4)
    path(f'M{b} 67 H790', '#b5d9d3',16)
    path('M50 67 H790',MUTE,1.4)
    for x in (2.73,2.74,2.75,2.76):
        u=pos(x)
        path(f'M{u} 65 V78',MUTE)
        text(u,101,f'{x:.2f}',17,MUTE)
    for u,c,label in ((a,RED,'Quantum   443/162'),(b,TEAL,'Drift minimum   11/4')):
        dot(u,67,c,7)
        path(f'M{u} 37 V60',c,1.6)
        text(u,28,label,19,c,weight=700)
    path(f'M{a+12} 59 V49 H{b-12} V59',INK)
    text((a+b)/2,38,'5/324',18)
    text(420,126,'Shape ratio R     ·     Shading continues to the right',16,MUTE)
    end('gap')


def chords():
    begin(175)
    for i,(pairs,name,eq) in enumerate([([(0,1),(2,3)],'Disjoint','d = 1      +2'),
                                        ([(0,3),(1,2)],'Nested','d = 1      +2'),
                                        ([(0,2),(1,3)],'Crossing','d = 2      −4 / 4')]):
        u=140+i*280
        if i: path(f'M{u-140} 18 V157')
        text(u,29,name,21,weight=700)
        pos=[u-87+58*j for j in range(4)]
        path(f'M{u-102} 109 H{u+102}',MUTE)
        for (a,b),c in zip(pairs,[TEAL,RED]):
            x,y=pos[a],pos[b]
            h=109-27*(b-a)
            d=f'M{x} 109 C{x} {h} {y} {h} {y} 109'
            path(d,'#f2f7f6',9)
            path(d,c,3.5)
            dot(x,109,c)
            dot(y,109,c)
        text(u,149,eq.replace(' ', '&#160;'),19)
    end('chords')


def limits():
    begin(209)
    for i,(label,col) in enumerate([('A gap',INK),('A plateau',TEAL),('A one-fifth power',RED)]):
        u=i*280
        if i: path(f'M{u} 18 V191')
        text(u+140,27,label,21,col,weight=700)
        path(f'M{u+44} 44 V153 H{u+246}',MUTE,1.6)
        path(f'M{u+44} 56 H{u+246} V153',LINE,1.25,True)
        for val,y in ((0,153),(1,56)):
            text(u+29,y+5,str(val),16,MUTE)
        text(u+44,176,'0',16,MUTE)
        text(u+246,176,'0.2',16,MUTE)
        text(u+140,196,'Frequency  x',16,MUTE)
        curve=[]
        for k in range(101):
            t=k/100
            x=202*t**5 if i==2 else 202*t
            height=t if i==2 else i
            curve.append(f'{u+44+x:.3f} {153-97*height:.3f}')
        path('M'+' L'.join(curve),col,4)
        text(u+146,101 if i!=2 else 130,['g(x) = 0','g(x) = 1','g(x) = (5x)¹⁄⁵'][i],19,col)
    end('limits')


def hermite():
    """Repeat the thesis expansion using probabilists' polynomials He_n(2x)."""
    from math import exp, factorial, pi
    from fractions import Fraction
    from moments import table
    moments = table()
    # Compute E[He_(2j)(2X)]/(2j)! exactly before drawing the curves.
    a = [sum(Fraction((-1)**(j-i)*4**i,2**(j-i)*factorial(j-i)*factorial(2*i))*moments[i]
             for i in range(j+1)) for j in range(15)]

    def f(x,k):
        y = 2*x
        prev, cur, total = 1,y,1.0
        for i in range(2,2*k+1):
            prev,cur = cur,y*cur-(i-1)*prev
            if i%2==0:
                total += float(a[i//2])*cur
        return sqrt(8*pi)*exp(-2*x*x)*total

    assert round(f(0,7),3)==3.333 and round(f(0,14),3)==3.165
    begin(304)
    curves = [(2,'#617582'),(7,RED),(14,TEAL)]
    for j,(k,c) in enumerate(curves):
        x = 201+j*175
        path(f'M{x} 25 h36',c,3.4,k==2)
        text(x+46,31,'Through M'+str(2*k).translate(str.maketrans('0123456789','₀₁₂₃₄₅₆₇₈₉')),17,c,'start',700)
    for left,cap,low,high,ys,xs,title in (
        (57,2,0,4,[0,1,2,3,4],[0,0.5,1,1.5,2],'Reduced conductivity'),
        (477,0.5,3,4,[3,3.25,3.5,3.75,4],[0,0.1,0.2,0.3,0.4,0.5],'Enlargement near zero frequency')):
        text(left+162.5,65,title,18,INK,weight=700)
        def u(x):
            return left+325*x/cap
        def v(y):
            return 244-158*(y-low)/(high-low)
        for y in ys:
            path(f'M{left} {v(y)} h325',LINE,1.0)
            text(left-11,v(y)+5,str(y),15,MUTE,'end')
        for x in xs:
            path(f'M{u(x)} 244 v5',MUTE,1)
            text(u(x),266,str(x),16,MUTE)
        path(f'M{left} 86 V244 h325',MUTE)
        for k,c in curves:
            points=[]
            for i in range(251):
                x = cap*i/250
                points.append(f'{u(x):.2f} {v(f(x,k)):.2f}')
            path('M'+' L'.join(points),c,3 if k==14 else 2.5,k==2)
        text(left+162.5,291,'ω / γ',18)
    end('hermite')


def primitive():
    """G for the bound on the amount by which the conductivity must rise."""
    from rise import F, RISE_RADII, test_polynomial, polynomial
    q, _ = test_polynomial(3, RISE_RADII)
    coeff = [c/(2*i+1) for i,c in enumerate(q)]
    begin(188)
    path('M419 14 V175')
    for left,start,ymax,ys,title in [
        (60,F(0),0.16,[0,0.08,0.16],'G(x) over the full interval'),
        (489,RISE_RADII[0],0.012,[0,0.006,0.012],'Enlargement of the last two intervals')]:
        end_x=RISE_RADII[2]
        def u(x):
            return left+321*float((x-start)/(end_x-start))
        def v(y):
            return 141-101*float(y)/ymax
        text(left+160,24,title,18,INK,weight=700)
        for y in ys:
            path(f'M{left} {v(y)} h321',LINE,1.0)
            text(left-9,v(y)+5,str(y),15,MUTE,'end')
        path(f'M{left} 40 V141 h321',MUTE)
        for r in [0]+RISE_RADII[:3]:
            if r>=start:
                path(f'M{u(r)} 141 v5',MUTE)
                text(u(r),161,str(float(r)) if r else '0',15,MUTE)
        points=[]
        for j in range(261):
            x=start+(end_x-start)*j/260
            y=x*polynomial(coeff,x*x)
            points.append(f'{u(x):.2f} {v(y):.2f}')
        path('M'+' L'.join(points),TEAL,3)
        text(left+160,180,'ω / γ',16)
    end('primitive')


def current_chain():
    begin(144)
    left, gap = 92, 130
    path(f'M{left} 64 H742', MUTE, 2.5)
    path('M742 64 H802', MUTE, 2.5, True)
    for j, label in enumerate(('a₁', 'a₂', 'a₃', 'a₄', 'a₅')):
        x = left + gap*j
        text(x+gap/2, 40, label, 23, INK)
    for j in range(6):
        x = left + gap*j
        dot(x, 64, RED if j == 0 else TEAL, 12)
        text(x, 103, 'Current' if not j else str(j), 20, RED if not j else INK)
    text(473, 129, 'Successive steps of orthogonalization', 17, MUTE)
    end('current-chain')


def localization():
    from localization import coefficients, curvature
    from moments import table
    b = coefficients(table())
    begin(306)
    text(26, 31, 'Odd and even coefficients after subtracting the linear growth', 22, INK, 'start', 700)
    x = lambda n: 112 + 78*(n-9)
    y = lambda r: 244 - 695*(float(r)-1.10)
    for r in (1.10, 1.15, 1.20, 1.25, 1.30, 1.35):
        path(f'M81 {y(r)} H687')
        text(67, y(r)+6, f'{r:.2f}', 17, MUTE, 'end')
    for n in range(9, len(b)):
        text(x(n), 268, str(n), 18)
    text(385, 295, 'Coefficient index n', 18, MUTE)
    for first, color, label in [(9, TEAL, 'Odd'), (10, RED, 'Even')]:
        points = [(x(n), y(b[n]-n), float(b[n]-n)) for n in range(first,len(b),2)]
        path('M'+' L'.join(f'{u:.2f} {v:.2f}' for u,v,_ in points), color, 2.8)
        for u,v,z in points:
            if first == 9:
                dot(u, v, color, 6)
            else:
                elements.append(f'<rect x="{u-5}" y="{v-5}" width="10" height="10" fill="{color}"/>')
            text(u, y(1.275 if first==9 else 1.175)+6, f'{z:.4f}', 17, color)
        text(710, points[-1][1]+7, label, 21, color, 'start', 700)
    end('jacobi-offsets')

    begin(313)
    text(26, 31, 'Separation estimated from three consecutive coefficients', 22, INK, 'start', 700)
    x = lambda n: 118 + 79*(n-9)
    y = lambda k: 240 - 7000*(float(k)-0.19)
    for k in (0.19, 0.20, 0.21):
        text(63, y(k)+6, f'{k:.2f}', 17, MUTE, 'end')
        path(f'M72 {y(k)} h10', MUTE)
    for ref,label in [(0.215, 'Thesis'), (1/(2*2.609), 'Network')]:
        path(f'M75 {y(ref)} H635', RED, 1.8, True)
        text(652, y(ref)+6, f'{label}  {ref:.3f}', 18, RED, 'start')
    points = [(x(n), y(curvature(b,n)), float(curvature(b,n))) for n in range(9,len(b)-1)]
    path('M'+' L'.join(f'{u:.2f} {v:.2f}' for u,v,_ in points), TEAL, 2.8)
    for n,(u,v,z) in enumerate(points,9):
        dot(u, v, TEAL, 6)
        text(u, v+30, f'{z:.6f}', 17, TEAL)
        text(u, 266, str(2*n+2), 18)
    path('M75 243 H635', MUTE)
    text(355, 295, 'Highest moment order used', 18, MUTE)
    end('jacobi-curvature')


if __name__ == '__main__':
    OUTPUT.mkdir(exist_ok=True)
    saddle()
    gap()
    chords()
    limits()
    hermite()
    primitive()
    current_chain()
    localization()
