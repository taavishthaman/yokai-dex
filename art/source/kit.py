import re as _re
_s=open(B0+'dark.py').read()
exec(_s.split('# 1 rearing')[0])
exec(_s[_s.index('def spid('):_s.index("fl=p('M40,300")])
exec(_s[_s.index('def eye('):_s.index("fb=p('M40,520")])
RD='#8f1a33';TL='#24506b';GY='#51677f';BR='#4a3340';sin,cos,pi=math.sin,math.cos,math.pi
def T(b,x=200,y=300,s=1,r=0,f=1): return g(b,f'translate({x} {y}) rotate({r}) scale({s*f} {s})')
def U(b,rim=W,w=2): return f'<g stroke="{rim}" stroke-width="{w*2}">{b}</g>{b}' if rim else b
def poly(q,f,s=None,w=0,x=''): return p('M'+' L'.join(f'{a:.0f},{b:.0f}' for a,b in q)+'Z',f,s,w,x)
def spl(q,n=8):
    q=[q[0]]+list(q)+[q[-1]];o=[]
    for i in range(len(q)-3):
        a,b,d,e=q[i:i+4]
        for k in range(n): 
            t=k/n;o.append(tuple(.5*(2*b[j]+(d[j]-a[j])*t+(2*a[j]-5*b[j]+4*d[j]-e[j])*t*t+(3*b[j]-a[j]-3*d[j]+e[j])*t**3) for j in(0,1)))
    return o+[q[-1]]
def line(q,col,w,x=''): return p('M'+' L'.join(f'{a:.0f},{b:.0f}' for a,b in spl(q)),'none',col,w,x)
def glow(x,y,r,col=Y,o=.16): return ''.join(c(x,y,r*k,col,x2=f'opacity="{o}"') for k in(1,.7,.45))
# ---------- faces (about 48x62, centred)
def ey2(dx=9,y=-5,rx=6,ry=8,i=B,q=2.2): return ''.join(c(s*dx,y,rx,K,ry)+c(s*dx,y+1,q,i) for s in(-1,1))
def slit(i=B): return ''.join(g(p('M2,-3 Q10,-14 19,-9 Q12,-1 2,-3Z',K)+c(10,-6,2.4,i),f'scale({s} 1)') for s in(-1,1))
def mou(w=17,y=8,d=16,col=B,n=6):
    return p(f'M{-w},{y} Q0,{y+d*1.7} {w},{y} Q0,{y+d*.35} {-w},{y}Z',col,K,1.4)+''.join(poly([(x-w/n*.7,y+d*.2*(1-(x/w)**2)),(x+w/n*.7,y+d*.2*(1-(x/w)**2)),(x,y+d*(.2+.42*(1-(x/w)**2)))],A) for x in[(-w+w*2*(i+.5)/n) for i in range(n)])
wr=lambda: p('M-17,-16 q8,-5 14,1 M17,-16 q-8,-5 -14,1 M-10,-22 h20 M-19,4 q4,8 2,14 M19,4 q-4,8 -2,14 M-6,3 l-4,8 M6,3 l4,8','none',W,1.6)
def fc(k,sk=A):
    b=c(0,0,24,sk,31)
    if k=='hollow': return b+ey2()+c(0,16,5,K,9)
    if k=='grin': return b+slit()+mou()
    if k=='hag': return b+wr()+ey2(9,-6,6.5,6,Y)+mou(13,9,12)
    if k=='calm': return b+p('M-17,-5 q7,5 13,0 M17,-5 q-7,5 -13,0','none',K,2.4)+p('M-5,14 q5,-4 10,0 q-5,6 -10,0Z',B)
    if k=='sad': return b+p('M-17,-3 q7,-6 13,1 M17,-3 q-7,-6 -13,1 M-6,17 q6,-5 12,0','none',K,2.4)+drip(-11,1,20,1.8,B)+drip(11,1,16,1.8,B)
    if k=='one': return b+eye(0,-6,.74)+mou(14,12,13)
    if k=='three': return b+ey2(10,0,5.5,6)+eye(0,-17,.4,90)+mou(14,11,12)
    if k=='seven': return b+''.join(eye(x,y,.27) for x,y in((-10,-18),(10,-18),(-14,-6),(0,-8),(14,-6),(-8,5),(8,5)))+mou(9,14,9)
    if k=='skull': return b+c(-9,-4,7.5,K,9)+c(9,-4,7.5,K,9)+c(-9,-3,2,B)+c(9,-3,2,B)+p('M0,6 l-4,8 h8Z',K)+p('M-13,20 H13 M-9,16 v8 M-4.500,16 v9 M0,16 v9 M4.500,16 v9 M9,16 v8','none',K,2)
    if k=='child': return b+ey2(9,-1,5.5,6,A,1.5)+p('M-5,14 q5,4 10,0','none',B,2.2)
    if k=='old': return b+wr()+p('M-17,-4 h12 M17,-4 h-12','none',K,3)+''.join(limb([(x,14),(x*1.1,34),(x*.6,60)],[3,3,.3],M) for x in(-14,-8,-2,4,10,15))+p('M-7,14 h14','none',K,2)
    if k=='beak': return b+''.join(c(s*10,-8,6.5,Y)+c(s*10,-8,2.4,K) for s in(-1,1))+p('M-14,4 Q0,-6 14,4 Q8,24 0,28 Q-8,24 -14,4Z',Y,K,2)+p('M-12,7 Q0,14 12,7','none',K,2)
    if k=='mask': return b+''.join(g(p('M3,-6 L20,-15 L18,-3Z',Y,K,2)+c(11,-7,2.2,K)+p('M1,-9 L22,-22','none',K,5),f'scale({s} 1)') for s in(-1,1))+p('M-6,4 q6,-8 12,0Z',K)+mou(19,9,17,K,7)
    if k=='fish': return b+''.join(c(s*16,-8,7,Y)+c(s*16,-8,3,K) for s in(-1,1))+c(0,14,12,K,9)+c(0,15,8,B,5)
    if k=='wrap': return b+''.join(p(f'M-25,{y} L25,{y+R.randint(-7,7)}','none',GY,2) for y in range(-26,30,7))+c(9,-5,6,K)+c(9,-5,2.6,B)
    return b
def hairs(k,hc=K):
    if k=='long': return ''.join(limb([(q*20,-14),(q*(27+i*2),30),(q*(20+i*5+R.uniform(-4,4)),R.uniform(80,124))],[6,6.5,.4],hc) for q in(-1,1) for i in range(5))+p('M-26,6 C-34,-46 34,-46 26,6 C22,-16 8,-22 2,-26 C-6,-20 -20,-16 -26,6Z',hc)
    if k=='veil': return p('M-26,2 C-32,-44 32,-44 26,2 L18,-10 L-18,-10Z',hc)+hair(0,-22,13,46,130,hc,3.6,0,7)
    if k=='wild': return (lambda b:U(b,P,1.2) if hc==K else b)(''.join(limb([(cos(a)*18,-12+sin(a)*20),(cos(a)*44,-14+sin(a)*42),(cos(a+.2)*R.uniform(58,84),-10+sin(a+.2)*R.uniform(56,80))],[8,5,.4],hc) for a in[pi*(.86+i*.081) for i in range(16)]))
    if k=='bob': return p('M-29,20 C-36,-46 36,-46 29,20 L18,20 L19,-10 L-19,-10 L-18,20Z',hc)
    if k=='bun': return p('M-27,0 C-32,-42 32,-42 27,0 C20,-20 -20,-20 -27,0Z',hc)+c(0,-42,12,hc,9)
    if k=='thin': return ''.join(limb([(s*20,-14),(s*(30+i*4),6+i*3),(s*(28+i*6),36+i*8)],[4,3,.3],hc) for s in(-1,1) for i in range(4))
    if k=='top': return p('M-26,-4 C-28,-30 -14,-34 -10,-24 L10,-24 C14,-34 28,-30 26,-4 L20,-16 L-20,-16Z',hc)+limb([(0,-30),(0,-42),(8,-48)],[5,6,3],hc)
    return ''
def claw(x,y,a=0,s=1,sk=A,n=4,L=26): return T(c(0,0,8,sk,10)+''.join(limb([(q*3.6,-4),(q*6.5,-L*.55),(q*7+q*1.5,-L)],[3.2,2.8,.5],sk,K,1) for q in[i-(n-1)/2 for i in range(n)])+limb([(8,2),(15,-5),(17,-14)],[3,2.6,.5],sk,K,1),x,y,s,a)
HT={'sedge':p('M-46,-14 L-6,-54 H6 L46,-14 Q0,-2 -46,-14Z',D,W,2)+''.join(p(f'M0,-52 L{x},-12','none',W,1.2) for x in(-28,-14,0,14,28)),
 'priest':'','eboshi':p('M-16,-24 L-12,-66 Q4,-78 16,-60 L16,-24Z',K,W,2),
 'horns':''.join(limb([(s*13,-24),(s*20,-44),(s*15,-64)],[7,5,.5],Y,K,2) for s in(-1,1)),'horn1':limb([(0,-26),(3,-50),(-4,-74)],[8,6,.5],Y,K,2),
 'plate':c(0,-29,20,M,6,K,2)+''.join(limb([(x,-26),(x*1.5,-16)],[5,.6],K) for x in(-22,-14,-6,6,14,22)),
 'straw':p('M-34,30 C-36,-20 -14,-52 0,-66 C14,-52 36,-20 34,30 C26,-20 -26,-20 -34,30Z',Y,K,3)+''.join(p(f'M0,-62 L{x},-8','none',BR,1.6) for x in(-22,-11,0,11,22)),
 'crown':p('M-20,-26 L-24,-54 L-10,-40 L0,-62 L10,-40 L24,-54 L20,-26Z',Y,K,2),'tri':p('M-14,-24 L0,-42 L14,-24Z',A,K,2),'':'' }
def human(robe=D,f='hollow',sk=A,h='long',hc=K,arms='down',obi=B,rim=W,hat='',head='',ghost=0,w=1,pat=0,hs=1,behind='',nohead=0):
    hem=62*w
    b=p(f'M-30,-200 C-46,-150 {-50*w},-60 {-hem},0 '+(' '.join(f'L{-hem+hem*2*(i+.5)/9:.0f},{R.randint(-34,-8)} L{-hem+hem*2*(i+1)/9:.0f},{R.randint(-4,22)}' for i in range(9)) if ghost else f'Q0,10 {hem},0')+f' C{50*w},-60 46,-150 30,-200 C12,-210 -12,-210 -30,-200Z',robe)
    A_={'down':[(33,-186),(52,-142),(52,-92)],'reach':[(32,-184),(72,-158),(88,-198)],'up':[(32,-188),(64,-226),(76,-276)],'hold':[(32,-186),(58,-142),(16,-124)],'out':[(32,-186),(74,-178),(118,-172)],'limp':[(31,-186),(54,-158),(34,-140)]}
    an={'down':178,'reach':14,'up':12,'hold':-60,'out':78,'limp':176}
    sl='';hd=''
    for s in(-1,1):
        a=arms if arms!='side' else('out' if s>0 else 'down')
        if a=='none': continue
        q=[(s*x,y) for x,y in A_[a]];sl+=limb(q,[15,16,20 if a!='up' else 15],robe);hd+=claw(q[2][0],q[2][1]+(8 if a in('down','limp') else -8 if a in('up','reach') else 0),s*an[a],1,sk)
    o=behind+U(b+sl,rim,1.8)+hd+U(sl,rim,1.2)+hatch(-34,-170,34,-20,14,54,rim or P,1.8,1.55,.5)+p('M-20,-203 L2,-150 L20,-203','none',rim or W,3)
    if pat: o+=''.join(c(R.uniform(-42,42),R.uniform(-110,-12),R.uniform(3,6),pat) for _ in range(14))
    if obi: o+=p(f'M{-45*w},-124 L{45*w},-124 L{47*w},-98 L{-47*w},-98Z',obi)
    if arms in('hold','limp'): o+=U(sl,rim,1.4)+hd
    if nohead: return o
    if head: return o+T(ahead(head,K if robe!=K else D),0,-236,.5*hs)
    return o+T(U(limb([(0,34),(0,20)],[9,8],sk),K,1)+U(c(0,0,24,sk,31),K,1.4)+fc(f,sk)+hairs(h,hc)+HT[hat],0,-234,hs)
# ---------- animal heads, front view, about 140 wide
def ahead(k,col=K,ec=Y,m='open',rim=W,n=2,patch=None):
    e=lambda q: ''.join(poly([(s*x,y) for x,y in q],col) for s in(-1,1));re_=lambda x,y,r: c(-x,y,r,col)+c(x,y,r,col)
    fur=lambda r0,ry,q=26: ''.join(limb([(cos(a)*r0,sin(a)*ry),(cos(a+.08)*(r0+12),sin(a+.08)*(ry+12)),(cos(a+.15)*(r0+24),sin(a+.15)*(ry+22))],[9,6,.4],col) for a in[2*pi*i/q for i in range(q)])
    ed=(28,-10);my=30;mw=34;ex='';b=''
    if k in('fox','wolf'): b=p('M-62,-28 C-52,-64 52,-64 62,-28 C60,14 28,40 16,64 Q0,78 -16,64 C-28,40 -60,14 -62,-28Z',col)+e([(62,-22),(66,-112),(14,-52)])+(fur(56,48) if k=='wolf' else '');ex=''.join(p(f'M{s*56},-32 L{s*58},-86 L{s*28},-52Z',RD) for s in(-1,1))+c(0,50,8,K if col!=K else P,6);my=54;mw=30
    if k=='cat': b=c(0,0,66,col,56)+e([(62,-14),(66,-96),(12,-46)]);ex=''.join(p(f'M{s*54},-32 L{s*58},-76 L{s*28},-46Z',RD) for s in(-1,1))+''.join(p(f'M{s*34},{18+i*7} L{s*96},{8+i*14}','none',W,1.8) for s in(-1,1) for i in range(3))+p('M-6,12 h12 l-6,8Z',B);my=24;mw=40
    if k=='tanuki': b=c(0,0,68,col,60)+re_(50,-50,20)+fur(62,54);ex=''.join(p(f'M{s*8},-6 C{s*20},-36 {s*60},-22 {s*58},6 C{s*44},24 {s*14},18 {s*8},-6Z','#1b3157') for s in(-1,1))+c(0,16,9,P,6);my=26;mw=42
    if k=='weasel': b=c(0,-4,48,col,50)+c(0,30,26,col,28)+re_(38,-44,15);ex=c(0,34,7,B,5)+''.join(p(f'M{s*16},{38+i*5} L{s*62},{32+i*12}','none',W,1.6) for s in(-1,1) for i in range(3));ed=(20,-10);my=42;mw=22
    if k=='otter': b=c(0,0,62,col,48)+c(0,20,48,col,34)+re_(54,-32,12);ex=c(0,12,12,B,8)+''.join(p(f'M{s*26},{22+i*6} L{s*84},{14+i*14}','none',W,1.8) for s in(-1,1) for i in range(4));my=26;mw=36
    if k=='rat': b=p('M-46,-30 C-40,-60 40,-60 46,-30 C44,14 22,46 0,62 C-22,46 -44,14 -46,-30Z',col)+re_(52,-56,32);ex=c(-52,-56,18,RD)+c(52,-56,18,RD)+c(0,52,8,B,6)+''.join(p(f'M{s*12},{46+i*4} L{s*66},{34+i*14}','none',W,1.6) for s in(-1,1) for i in range(3));ed=(22,-12);my=56;mw=15
    if k=='monkey': b=c(0,-4,60,col,60)+re_(60,0,16)+fur(56,54);ex=p('M0,-24 C-20,-48 -52,-24 -42,8 C-38,46 -18,58 0,58 C18,58 38,46 42,8 C52,-24 20,-48 0,-24Z',patch or RD,K,2)+p('M-5,14 l-4,8 M5,14 l4,8 M-22,-30 q-10,4 -14,12 M22,-30 q10,4 14,12','none',K,3);ed=(20,-6);my=26;mw=30
    if k in('boar','pig'): b=p('M-58,-34 C-40,-70 40,-70 58,-34 C64,10 40,50 0,60 C-40,50 -64,10 -58,-34Z',col)+e([(58,-24),(80,-78),(22,-54)])+(fur(52,50) if k=='boar' else '');ex=c(0,30,28,GY,21,K,3)+c(-10,30,5.5,K,8)+c(10,30,5.5,K,8)+(''.join(limb([(s*28,48),(s*48,36),(s*46,8)],[8,7,.5],A,K,2) for s in(-1,1)) if k=='boar' else '');my=52;mw=26
    if k=='bear': b=c(0,0,66,col,60)+re_(50,-50,20)+fur(60,54,34);ex=c(0,18,30,'#1b3157',24)+c(0,8,11,K,8);my=20;mw=34
    if k=='ox': b=p('M-42,-44 C-30,-62 30,-62 42,-44 C48,0 38,60 0,74 C-38,60 -48,0 -42,-44Z',col)+e([(40,-32),(92,-40),(84,-14),(42,-10)]);ex=''.join(limb([(s*30,-50),(s*78,-66),(s*82,-120)],[12,9,.5],M,K,2.5) for s in(-1,1))+c(-13,50,6,RD,8)+c(13,50,6,RD,8);ed=(27,-14);my=60;mw=18
    if k=='horse': b=p('M-32,-56 C-20,-74 20,-74 32,-56 C40,-10 30,30 30,74 C24,98 -24,98 -30,74 C-30,30 -40,-10 -32,-56Z',col)+e([(30,-50),(36,-108),(8,-66)]);ex=hair(4,-70,7,26,66,GY,4)+c(-15,76,6,RD,9)+c(15,76,6,RD,9);ed=(26,-22);my=84;mw=20
    if k=='goat': b=p('M-32,-46 C-20,-62 20,-62 32,-46 C38,0 22,50 0,64 C-22,50 -38,0 -32,-46Z',col)+e([(30,-30),(84,-18),(34,-10)])+hair(0,54,7,20,54,col,4);ex=''.join(limb([(s*16,-54),(s*34,-104),(s*82,-104),(s*88,-72)],[11,9,6,.5],GY,K,2.5) for s in(-1,1));ed=(22,-16);my=44;mw=16
    if k=='rabbit': b=c(0,4,54,col,50)+''.join(limb([(s*20,-34),(s*30,-90),(s*24,-140)],[13,17,5],col) for s in(-1,1));ex=''.join(limb([(s*21,-50),(s*29,-90),(s*25,-126)],[5,8,2],RD) for s in(-1,1))+p('M-6,20 h12 l-6,8Z',B);ed=(26,-2);my=30;mw=20
    if k in('frog','toad'): b=c(0,14,82,col,50)+re_(44,-30,25);ex=''.join(c(R.uniform(-62,62),R.uniform(-8,16),R.uniform(2,6),GY) for _ in range(18 if k=='toad' else 5));ed=(44,-32);my=18;mw=66
    if k=='elephant': b=c(0,-8,54,col,60)+p('M-40,-46 C-120,-80 -130,30 -60,36Z M40,-46 C120,-80 130,30 60,36Z',col)+limb([(0,10),(-4,70),(18,118),(46,110)],[26,17,11,6],col);ex=''.join(p(f'M-13,{40+i*12} h24','none',W,1.6) for i in range(5))+''.join(limb([(s*26,34),(s*42,72),(s*66,78)],[8,6,.5],A,K,2) for s in(-1,1));ed=(28,-12);m='none'
    o=U(b,rim,2)+ex
    w,y=ed
    if n==1: o+=eye(0,y-2,1.1)
    else:
        for s in(-1,1): o+=g(p('M-17,3 C-8,-14 8,-13 17,-6 C10,10 -8,12 -17,3Z',ec,K,2.5)+c(0,-1,2.6,K,8) if k!='goat' else c(0,0,13,ec,10,K,2)+f'<rect x="-9" y="-2.500" width="18" height="5" fill="{K}"/>',f'translate({s*w} {y}) scale({s} 1)')
    if m=='open': o+=mou(mw,my,mw*.62,B,7)
    if m=='shut': o+=p(f'M{-mw*.6:.0f},{my+4} q{mw*.3:.0f},9 {mw*.6:.0f},0 q{mw*.3:.0f},9 {mw*.6:.0f},0','none',B,3)
    return o
# ---------- four-legged body seen from the side, head turned to us. origin = ground
def beast(k,col=K,tail='bushy',rim=W,legs=4,fat=1,hs=.8,face=None,ec=Y,m='open',n=2,extra='',long=1,nohead=0,patch=None,bristle=0):
    L=95*long
    b=limb([(-L,-120),(-L*.45,-122),(L*.3,-118),(L,-112)],[30*fat,37*fat,34*fat,30*fat],col)
    lx=[(-L+6,-1),(-L+34,1),(L-22,-1),(L+2,1)] if legs>=4 else [(-6,0)] if legs==1 else [(-L+20,0),(L-14,0)]
    if legs>4: lx=[(-L+i*(2*L)/(legs-1),(-1)**i) for i in range(legs)]
    for x,q in lx: b+=limb([(x,-112),(x+5+q*5,-56),(x-3+q*7,-6)],[20*fat**.5,11,8],col)+limb([(x+q*7+2,-5),(x+q*7-18,-3)],[7,5],col)
    t={'bushy':[(L,-122),(L+44,-140),(L+66,-190),(L+40,-226)],'thin':[(L,-122),(L+50,-104),(L+70,-150),(L+58,-196)],'short':[(L,-126),(L+20,-142)],'horse':[(L,-126),(L+42,-130),(L+58,-60),(L+50,-14)]}
    if tail in('bushy',): b+=limb(t[tail],[10,18,20,.5],col)
    elif tail in t: b+=limb(t[tail],[7,6,6,2][:len(t[tail])],col)
    elif tail=='tuft': b+=limb(t['thin'],[7,5,5,4],col)+hair(L+58,-196,7,20,-34,col,5)
    elif tail=='many': b+=''.join(limb([(L-4,-120),(L+30+i*7,-120-i*15),(L+62-i*4,-108-i*32),(L+70-i*16,-124-i*36)],[8,9,8,.5],col) for i in range(6))
    if bristle: b+=''.join(limb([(x,-140*1),(x+8,-140-34*fat),(x+16,-150-46*fat)],[7,5,.4],col) for x in range(int(-L),int(L),12))
    o=U(b,rim,1.8)+hatch(-L,-146,L,-96,22,26,rim or P,1.8,.25,.55)+extra
    if nohead: return o
    return o+T(U(c(0,0,24,A,31),K,1.4)+fc(face)+hairs('wild'),-L-26,-150,1.25) if face else o+T(ahead(k,col,ec,m,rim,n,patch),-L-24,-150,hs)
def serp(q,w,col=K,rim=W,hd=1,belly=GY,ec=Y,taper=.12,hs=1):
    n=len(q);ws=[w*(taper+(1-taper)*min(1,(n-1-i)/(n*.45))) for i in range(n)]
    o=U(limb(q,ws,col),rim,2)+line(q,belly,w*.9,f'stroke-dasharray="2.500 {w*.55:.0f}" opacity=".7" style="stroke-linecap:butt"')
    return o+(T(snk(col,rim,ec),q[0][0],q[0][1],w/22*hs,math.degrees(math.atan2(q[0][1]-q[1][1],q[0][0]-q[1][0]))-90) if hd else '')
def snk(col=K,rim=W,ec=Y): return limb([(0,40),(3,62),(-6,72)],[2,1.6,.4],B)+limb([(0,40),(4,60),(12,70)],[2,1.6,.4],B)+U(p('M-15,-26 C-38,-8 -32,24 -14,42 Q0,52 14,42 C32,24 38,-8 15,-26Z',col),rim,2)+''.join(g(p('M8,10 L26,-2 L24,14Z',ec,K,2)+c(20,7,2.4,K),f'scale({s} 1)') for s in(-1,1))+limb([(-9,40),(-9,54)],[3,.4],A)+limb([(9,40),(9,54)],[3,.4],A)
def shark(col=K,rim=W): return U(p('M-140,-4 C-90,-56 40,-52 124,-8 L168,-54 L154,2 L170,40 L122,12 C40,44 -40,44 -92,30 L-128,12Z M-24,-42 L16,-104 L36,-36Z M-20,30 L10,84 L34,34Z',col),rim,2)+p('M-134,4 L-84,-2 L-92,28 L-122,14Z',B,K,2)+''.join(poly([(-128+i*8,3),(-121+i*8,2),(-124+i*8,13)],A) for i in range(6))+c(-92,-20,7,Y)+c(-92,-20,3,K)+p('M-58,-18 q-6,14 0,30 M-46,-18 q-6,14 0,30 M-34,-18 q-6,14 0,30','none',W,2.4)
def catf(col=K,rim=W): return U(limb([(0,0),(60,-60),(150,-70),(190,-140)],[60,64,40,8],col)+c(0,0,110,col,70),rim,2)+''.join(limb([(s*70,q),(s*140,q-40),(s*170,q+30+q)],[6,4,.5],GY,K,1) for s in(-1,1) for q in(0,28))+mou(84,14,36,B,14)+''.join(c(s*62,-30,10,Y)+c(s*62,-30,4,K) for s in(-1,1))+hatch(-80,-50,80,0,14,20,rim,1.8,.1,.5)
def whale(col=K,rim=W): return U(p('M-180,10 C-180,-70 -60,-96 40,-66 C110,-46 150,-30 176,-70 L200,-110 L206,-60 L240,-46 L190,-20 C140,50 40,74 -60,70 C-140,66 -180,50 -180,10Z',col),rim,2)+p('M-176,18 C-120,40 -80,30 -50,6','none',W,3)+''.join(p(f'M{-160+i*22},{36+i*2} q30,20 {70},{22-i*3}','none',rim,2) for i in range(6))+c(-52,-14,9,B)+c(-52,-14,3.5,K)
def fishy(col=K,rim=W,spots=A): return U(p('M-130,0 C-90,-62 40,-62 110,-8 L166,-52 L150,0 L166,50 L110,8 C40,62 -90,58 -130,0Z M-30,-46 L20,-84 L50,-38Z',col),rim,2)+''.join(c(R.uniform(-60,80),R.uniform(-30,28),R.uniform(3,7),spots) for _ in range(18))+c(-88,-14,11,Y)+c(-88,-14,4.5,K)+p('M-128,4 L-84,14 L-104,30Z',B)+p('M-62,-36 q18,36 0,72','none',W,3)
def flame(cs=(RD,B,Y),f='',r=1):
    if cs=='blue': cs=(P,W,A)
    j=lambda:R.uniform(-7,7);q=lambda k:p(f'M{-70*k},{20*k} C{-82*k},{-40*k} {-40*k},{-50*k} {-46*k+j()},{-104*k} C{-22*k},{-86*k} {-14*k},{-90*k} {j()},{-160*k} C{16*k},{-100*k} {28*k},{-90*k} {44*k+j()},{-116*k} C{42*k},{-60*k} {84*k},{-40*k} {70*k},{20*k} C{56*k},{76*k} {-56*k},{76*k} {-70*k},{20*k}Z','FF')
    return glow(0,-20,130,cs[1],.09)+q(1).replace('FF',cs[0])+q(.74).replace('FF',cs[1])+q(.46).replace('FF',cs[2])+(T(fc(f,'none'),0,4,1.25) if f else '')
def bird(col=K,rim=W,head='',ec=B,s_=1):
    o=''
    for s in(-1,1):
        for k in range(9): a=math.radians(-58+k*14);L=150-abs(k-3)*8;o+=limb([(s*16,-10+k*3),(s*(16+cos(a)*L*.55),-14+sin(a)*L*.5),(s*(16+cos(a)*L),sin(a)*L)],[9,13,1],col,rim,1.6)
    o+=''.join(limb([(0,40),(q*9,80),(q*18,118)],[8,9,2],col,rim,1.5) for q in(-2,-1,0,1,2))+U(limb([(0,-46),(0,10),(0,62)],[22,32,12],col),rim,1.6)
    return o+(T(head,0,-64,1) if head else T(U(c(0,0,24,col),rim,1.6)+''.join(c(s*10,-4,6.5,ec)+c(s*10,-4,2.4,K) for s in(-1,1))+p('M-9,4 Q0,-4 9,4 L0,34Z',Y,K,2),0,-62))
def tree(f='',col=K,rim=P,seed=1,leaf=0,h=1,fcol='none'):
    q=random.Random(seed);o=[];tips=[]
    def br(x,y,a,L,w,d):
        x1,y1=x+cos(a)*L,y+sin(a)*L;m=((x+x1)/2+q.uniform(-10,10),(y+y1)/2+q.uniform(-8,8));o.append(limb([(x,y),m,(x1,y1)],[w,w*.82,w*.6],col,n=4))
        if d: [br(x1,y1,a+z+q.uniform(-.2,.2),L*q.uniform(.6,.8),w*.58,d-1) for z in((-.6,.45) if d<3 else(-.75,-.05,.7))]
        else: tips.append((x1,y1))
    br(0,0,-pi/2,130*h,34,4)
    b=''.join(o)+''.join(limb([(z*8,-16),(z*26,-2),(z*46,10)],[16,10,.5],col) for z in(-2,-1,1,2))
    return U(b,rim,1.6)+(''.join(c(x+q.uniform(-14,14),y+q.uniform(-12,12),q.uniform(9,20),P if q.random()<.6 else D,None,K,1.5) for x,y in tips for _ in range(2)) if leaf else '')+(T(fc(f,fcol) if f!='gape' else ey2(12,-8,9,12,B,3)+c(0,24,12,K,20),0,-66,.95) if f else '')
def bamb(n=9,x0=0,x1=400,col=D,rim=W,y=470):
    o=''
    for i in range(n):
        x=x0+(x1-x0)*(i+.5)/n+R.uniform(-9,9);w=R.uniform(6,11);d=R.uniform(-14,14);o+=limb([(x,y),(x+d*.5,240),(x+d,-20)],[w,w*.9,w*.8],col,rim,1.6)+''.join(p(f'M{x-w+d*(y-k)/y:.0f},{k} h{2*w:.0f}','none',rim,2.4) for k in range(int(R.uniform(10,50)),y,62))+''.join(limb([(x+d*.7,k),(x+q*22,k+14),(x+q*46,k+36)],[1,5,.4],P) for k in range(20,280,72) for q in(-1,1) if R.random()<.6)
    return o
def rock(f='',col=D,rim=W,w=1,fs=1.9):
    q=[(cos(a)*92*w*R.uniform(.88,1.1),-62+sin(a)*76*R.uniform(.88,1.1)) for a in[2*pi*i/13 for i in range(13)]]
    return poly(q,col,rim,3)+hatch(-66*w,-116,66*w,-10,26,26,K,2.6,.6,.8)+p('M-50,-110 l22,26 l-8,22 M46,-40 l-14,20','none',rim,2)+(T(f if f.startswith('<') else fc(f,'none').replace(f'fill="{K}"','fill="#000"'),0,-64,fs) if f else '')
def umb(open_=1,ey=0,col=RD,leg=0):
    if open_: return p('M0,-60 V96 q0,18 -16,14','none',Y,5)+p('M-116,4 C-96,-70 -40,-98 0,-104 C40,-98 96,-70 116,4 Q98,-12 78,2 Q58,-12 39,2 Q20,-12 0,2 Q-20,-12 -39,2 Q-58,-12 -78,2 Q-98,-12 -116,4Z',col,K,4)+''.join(p(f'M0,-102 Q{x*.9:.0f},-60 {x},0','none',K,2.4) for x in(-78,-39,0,39,78))+(eye(0,-42,1.15) if ey else c(0,-100,6,Y))
    return p('M-10,-150 L10,-150 C30,-80 46,-20 48,20 L-48,20 C-46,-20 -30,-80 -10,-150Z',col,K,4)+''.join(p(f'M0,-146 L{x},18','none',K,2.4) for x in(-24,0,24))+(eye(0,-46,.95)+mou(24,-14,18)+limb([(0,2),(8,30),(2,56)],[8,8,4],B,K,2) if ey else '')+(limb([(0,20),(6,56),(0,92)],[11,9,8],A,K,2)+f'<rect x="-22" y="92" width="44" height="8" fill="{Y}"/>' if leg else p('M0,20 V96','none',Y,6))
def bottle(f=''): return p('M-16,-88 C-22,-95 -20,-102 -12,-104 H12 C20,-102 22,-95 16,-88 C12,-66 16,-50 33,-32 C56,-8 58,34 44,58 C30,70 -30,70 -44,58 C-58,34 -56,-8 -33,-32 C-16,-50 -12,-66 -16,-88Z',A,K,4)+p('M6,60 C44,40 50,4 28,-30 C44,-8 58,34 44,58 C34,66 20,68 6,66Z',W)+p('M-16,-80 q16,6 32,0','none',B,5)+(T(fc(f,'none'),0,16,1) if f else '')
def lant(f='',s=''): return glow(0,0,110)+p('M-34,-52 H34 M-34,52 H34','none',K,9)+c(0,0,46,Y,54,K,3)+''.join(p(f'M{-44+abs(y)*.18:.0f},{y} q44,8 {88-abs(y)*.36:.0f},0','none',RD,2) for y in range(-40,45,13))+(T(fc(f,'none'),0,4,1.3) if f else '')
def kettle(f=''): return p('M-40,-40 C-30,-96 30,-96 40,-40','none',GY,6)+limb([(50,-4),(80,-20),(92,-46)],[13,9,7],D,W,2)+U(c(0,0,62,D,46),W,2)+c(0,-42,26,D,7,W,2)+c(0,-50,6,W)+(T(fc(f,'none'),0,2,1.2) if f else '')
def bag(col=M,f=''): return p('M-14,-84 C-66,-50 -84,20 -58,58 C-30,76 30,76 58,58 C84,20 66,-50 14,-84Z',col,K,4)+p('M-24,-100 Q0,-78 24,-100 L14,-82 H-14Z',col,K,3)+p('M-16,-84 H16','none',B,6)+hatch(-40,-40,40,50,16,30,GY,2.4,1.4,.8)+(T(fc(f,'none'),0,6,1.2) if f else '')
def boat(man=1): return p('M-90,-10 C-56,26 56,26 96,-22 C40,-6 -40,-2 -90,-10Z',K,W,2.4)+(p('M-8,-4 C-14,-34 -10,-52 0,-54 C10,-52 14,-34 8,-4Z',K,W,1.8)+c(0,-62,9,K,None,W,1.8)+p('M6,-40 L40,28','none',W,3) if man else '')
def ship(col=M): return p('M0,-10 V-150','none',W,5)+p('M-60,-140 H60 L52,-44 H-52Z',col,K,3)+''.join(p(f'M{x},-140 L{x*.86:.0f},-44','none',GY,2) for x in(-30,0,30))+p('M-100,-24 L-70,24 H70 L112,-40 L60,-14 H-60Z',K,W,2.4)
def house(l=1): return p('M-70,0 V-60 H70 V0Z',K,P,2)+p('M-96,-56 L-40,-118 H40 L96,-56Z',K,W,2)+(f'<rect x="-22" y="-44" width="44" height="30" fill="{Y}" opacity=".85"/>'+p('M0,-44 V-14 M-22,-29 H22','none',K,3) if l else '')
def torii(col=RD): return p('M-104,-196 Q0,-180 104,-196 L98,-174 Q0,-162 -98,-174Z M-84,-146 H84 V-132 H-84Z',col)+limb([(-60,-180),(-66,-90),(-72,0)],[8,8,9],col)+limb([(60,-180),(66,-90),(72,0)],[8,8,9],col)
def grave(h=1): return ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{hh}" fill="{GY}" stroke="{K}" stroke-width="3"/>' for x,y,w,hh in((-34,-18,68,18),(-24,-34,48,16),(-15,-34-70*h,30,70*h)))+p(f'M0,{-90*h:.0f} v{40*h:.0f} m-6,-30 h12','none',K,3)
def jizo(f='calm'): return U(p('M-36,0 C-46,-60 -40,-110 -20,-118 H20 C40,-110 46,-60 36,0Z',GY),K,2)+p('M-26,-112 Q0,-78 26,-112 L20,-74 Q0,-58 -20,-74Z',B,K,2)+T(U(c(0,0,24,GY,31),K,2)+fc(f,GY),0,-144)
def walker(sm=1): return p('M-17,0 C-22,-34 -18,-60 0,-64 C18,-60 22,-34 17,0Z',K,W,1.6)+c(0,-74,11,K,None,W,1.6)+p('M-7,0 v12 M7,0 v12','none',K,6)+(p('M14,-44 L30,-36','none',K,5)+glow(31,-20,26)+c(31,-20,8,Y,11,K,2) if sm else '')
def drum(): return p('M-46,-52 C-70,-20 -70,20 -46,52 L46,52 C70,20 70,-20 46,-52Z',RD,K,4)+c(0,-52,46,A,14,K,4)+''.join(c(x,-28+abs(x)*-.1,3.5,Y) for x in range(-50,60,16))
def doll(f='hollow',rb=B,h='veil'): return T(human(rb,f,A,h,arms='none',obi=Y,hs=1.5,pat=A),0,0,.6)
def notes(x,y,n=5,col=W): return ''.join(p(f'M{x-20-i*17},{y-30-i*14} Q{x-44-i*22},{y} {x-20-i*17},{y+30+i*14}','none',col,3.4-i*.5,f'opacity="{.9-i*.15:.2f}"') for i in range(n))
def waves2(x,y,n=5,col=W): return notes(x,y,n,col)+T(notes(0,0,n,col),x,y,1,0,-1)
def leg(sk=A,h=1): return limb([(0,-260*h),(10,-150*h),(0,-30)],[44,34,19],sk,K,4)+p('M-18,-34 C-22,-10 -66,-4 -78,8 C-74,20 0,20 20,10 L18,-34Z',sk,K,4)+''.join(c(-70+i*11,6-i*1.8,6,sk,7,K,2) for i in range(5))+hatch(-14,-220*h,20,-50,18,18,K,2,1.7,.7)
def hoof(col=K): return limb([(10,-280),(26,-160),(-4,-110),(0,-30)],[40,30,19,17],col,W,2)+p('M-18,-34 H18 L30,8 H-28Z',M,K,3)+hair(0,-40,9,34,34,GY,3)
def bigarm(sk=A,L=260,n=4): return T(limb([(0,L),(10,L*.5),(0,6)],[22,16,14],sk,K,3)+''.join(limb([(q*8,2),(q*17,-36),(q*20,-78)],[8,7,2],sk,K,2)+limb([(q*19.6,-66),(q*21,-84),(q*19,-98)],[4,3,.4],B,K,1) for q in[i-(n-1)/2 for i in range(n)])+limb([(14,14),(38,-6),(44,-34)],[8,7,2],sk,K,2),0,0)
def frog_(col=K,k='toad'): return U(c(0,-34,84,col,46)+limb([(-60,-40),(-110,-30),(-70,-4),(-116,0)],[22,18,10,8],col)+limb([(60,-40),(110,-30),(70,-4),(116,0)],[22,18,10,8],col),W,2)+T(ahead(k,col),0,-76,.8)
def turtle(col=K,f=''): return U(limb([(-64,-20),(-104,-6),(-120,8)],[17,14,8],col)+limb([(64,-20),(104,-6),(120,8)],[17,14,8],col)+limb([(0,-30),(0,10),(0,30)],[24,22,18],col),W,2)+U(p('M-92,-14 C-84,-96 84,-96 92,-14 Q0,14 -92,-14Z',D),W,2)+p('M-30,-6 L-40,-44 L0,-74 L40,-44 L30,-6 M-40,-44 L-74,-52 M40,-44 L74,-52 M0,-74 V-78','none',W,2.4)+(T(fc(f)+'',0,24,.95) if f else T(snk(col),0,28,.9))
def noh(): return ''
# ---------- settings
def grass(y=470,n=44,col=K,h=40): return ''.join(limb([(x,y+34),(x+R.uniform(-6,6),y+4),(x+R.uniform(-18,18),y-R.uniform(.3,1)*h)],[3.4,2.6,.3],col) for x in[-6+i*412/n for i in range(n)])
def hill(y,a,col,n=6): return poly([(-20,520)]+spl([(-20+i*440/n,y+R.uniform(-a,a)) for i in range(n+1)])+[(420,520)],col)
def moon(x,y,r,col=M): return glow(x,y,r*1.9,col,.07)+c(x,y,r,col)
def ripple(x,y,r,col=W,n=4): return ''.join(c(x,y,r*(1+i*.36),'none',r*.24*(1+i*.36),col,2.4-i*.4) for i in range(n))
def bubbles(n=16,x0=20,x1=380,y0=30,y1=460): return ''.join(c(R.uniform(x0,x1),R.uniform(y0,y1),R.uniform(2,8),'none',None,W,1.6) for _ in range(n))
def cloud(x,y,s=1,col=D,rim=P): return T(U(''.join(c(q*30,-abs(2-abs(q))*5+R.uniform(-6,6),32,col,22) for q in range(-3,4)),rim,1.5),x,y,s)
def rain(n=60,col=W,o=.5): return f'<g opacity="{o}">'+''.join((lambda x,y,l:p(f'M{x:.0f},{y:.0f} l{-l*.25:.0f},{l:.0f}','none',col,1.6))(R.uniform(0,430),R.uniform(-20,480),R.uniform(16,50)) for _ in range(n))+'</g>'
def snow(n=80): return ''.join(limb([(x,y),(x+l*.5,y+3),(x+l,y+9)],[.4,q,.4],'#fff') for x,y,l,q in[(R.randint(-10,390),R.randint(0,490),R.randint(8,24),R.choice([1,1.6,2.4])) for _ in range(n)])
def bolt(x,y,s=1): return T(p('M0,0 L-26,60 L-6,58 L-38,130 L-16,126 L-52,210 L16,108 L-4,110 L28,46 L8,48 L22,0Z',Y),x,y,s)
def BG(k,seed):
    h=lambda x,y,a,b,n,l,col,w=2.6,an=.05,o=.4:hatch(x,y,a,b,n,l,col,w,an,o)
    sky=h(0,0,400,280,34,90,K,3,.04,.4)
    if k=='road': return sky+hill(276,14,D)+hill(306,8,K)+p('M176,300 H226 L440,520 H-40Z',GY)+h(60,340,360,500,40,34,D)
    if k=='street':
        hs=lambda s:p(f'M{200-s*212},330 L{200-s*212},40 L{200-s*104},96 L{200-s*76},130 L{200-s*80},262Z',K,P,1.6)+p(f'M{200-s*184},130 L{200-s*136},150 L{200-s*136},232 L{200-s*184},252Z','none',P,2.5)+p(f'M{200-s*160},140 V242','none',P,2)
        return sky+p('M176,240 H226 L470,520 H-70Z',GY)+h(60,280,360,500,50,38,D)+hs(1)+hs(-1)
    if k=='hills': return sky+hill(300,40,D)+hill(370,24,'#081530')+hill(440,12,K)+grass(456)
    if k=='field': return sky+hill(236,16,D)+f'<rect x="-10" y="258" width="420" height="260" fill="#1d3a63"/>'+''.join(p(f'M200,250 L{x},520','none',K,5) for x in range(-500,920,62))+''.join(grass(y,n,K,q) for y,n,q in((290,40,16),(350,30,30)))
    if k=='forest':
        o=h(0,0,400,400,40,80,K,4,1.5,.5)
        for z,col,rim in((1,D,None),(0,K,P)):
            for x in([70,150,262,330] if z else [-4,44,366,412]): x+=R.uniform(-12,12);w=R.uniform(11,17) if z else R.uniform(20,30);o+=limb([(x,480),(x+R.uniform(-10,10),240),(x+R.uniform(-16,16),-20)],[w*1.3,w,w*.8],col,rim,2)+''.join(limb([(x,q),(x+z2*46,q-26),(x+z2*96,q-40+R.uniform(-20,20))],[w*.4,w*.25,.6],col,rim,1.2) for q in(R.randint(50,110),R.randint(140,210)) for z2 in(R.choice((-1,1)),))
        return o+hill(452,10,K)+grass(462,50,K,30)
    if k=='sea': return h(0,0,400,330,50,130,K,3,.06,.45)+waves(384,500,34,'#0b1f42',W,2)
    if k=='shore': return sky+f'<rect x="-10" y="250" width="420" height="110" fill="#16335f"/>'+h(0,256,400,350,46,50,W,2,0,.5)+p('M-10,352 Q110,326 210,352 T410,344 V520 H-10Z',GY)+p('M-10,352 Q110,326 210,352 T410,344','none',A,4)+h(0,370,400,500,46,26,D)
    if k=='under': return ''.join(p(f'M{x},-10 L{x-90},520 L{x-40},520 L{x+30},-10Z',W,x='opacity=".09"') for x in(110,220,330,420))+hill(462,12,K)+''.join(limb([(x,500),(x+14*(-1)**i,420),(x-10,350+R.uniform(-30,30)),(x+12,280+R.uniform(0,60))],[7,8,6,.5],K,P,1.2) for i,x in enumerate((14,40,66,338,364,392)))+bubbles()
    if k=='pond': return sky+hill(276,14,K)+''.join(limb([(x,290),(x+4,180),(x-4,60+R.uniform(-30,60))],[9,7,3],K) for x in(18,52,84,322,356,386))+f'<rect x="-10" y="290" width="420" height="230" fill="#16335f"/>'+h(0,296,400,490,60,60,K,3,0,.5)+h(0,296,400,490,24,50,W,1.8,0,.4)+grass(486,40,K,90)
    if k=='room': return ''.join(f'<rect x="{x}" y="70" width="96" height="236" fill="{M if 0 else GY}" stroke="{K}" stroke-width="7"/>'+''.join(p(f'M{x},{y} h96','none',K,2.6) for y in range(108,300,40))+''.join(p(f'M{x+q},70 v236','none',K,2.6) for q in(32,64)) for x in(-44,54,152,250,348))+f'<rect x="-10" y="-10" width="420" height="80" fill="{K}"/><rect x="-10" y="300" width="420" height="220" fill="#152c50"/>'+''.join(p(f'M200,180 L{x},520','none',K,5) for x in(-330,-90,120,280,490,730)).replace('M200,180','M200,180')+p('M-10,306 H410 M-10,360 H410 M-10,450 H410','none',K,5)+h(0,310,400,490,50,30,W,1.4,0,.35)
    if k=='attic': return h(0,0,400,500,60,80,K,3,0,.6)+''.join(limb([(200,-60),(200+x*.6,160),(200+x,420)],[12,14,18],K,P,1.6) for x in(-330,-190,190,330))+limb([(-20,132),(200,126),(420,132)],[17,16,17],K,W,1.8)+f'<rect x="-10" y="430" width="420" height="90" fill="{K}"/>'+''.join(p(f'M-10,{y} H410','none',P,2) for y in(446,470))
    if k=='snow': return sky+hill(330,26,'#5d7896')+hill(400,18,M)+h(0,420,400,490,30,50,GY,2.4,0,.7)
    if k=='shrine': return sky+hill(330,20,K)+T(torii(),200,420,1.7)+p('M150,330 H250 L330,520 H70Z',GY)+''.join(p(f'M{146-i*13},{344+i*26} H{254+i*13}','none',K,4) for i in range(7))+grass(486,30,K,40)
    if k=='grave': return sky+hill(350,16,D)+''.join(T(grave(R.uniform(.7,1.1)),x,y,s) for x,y,s in((46,380,.7),(120,366,.6),(290,368,.6),(360,384,.75)))+hill(440,8,K)+grass(466,40,K,36)
    if k=='cave': return h(60,60,340,440,40,50,K,3,1,.5)+p('M-10,-10 H410 V510 H-10Z M70,470 L46,360 L78,250 L64,150 L120,80 L190,54 L262,70 L330,120 L352,230 L330,330 L362,470Z',K,P,2,'fill-rule="evenodd"')+hill(456,8,K)
    if k=='hell': return ''.join(T(flame((RD,B,B)),x,y,s) for x,y,s in((20,470,1.5),(380,480,1.6),(120,520,1.1),(290,526,1.2)))+hill(470,10,K)
    if k=='storm': return h(0,0,400,500,60,140,K,4,.3,.5)+cloud(70,70,1.3)+cloud(330,50,1.4)+cloud(200,30,1.2)+hill(450,14,K)+rain(50)
    if k=='tunnel': return f'<rect x="-10" y="-10" width="420" height="530" fill="{K}"/>'+c(200,250,250,D,270,P,3)+c(200,262,150,'#122a50',160,P,3)+c(200,270,70,GY,76)+p('M150,316 H250 L440,520 H-40Z','#1a2c47')+''.join(poly([(200-w,y),(200+w,y),(200+w*1.5,y+h_),(200-w*1.5,y+h_)],Y) for w,y,h_ in((3,330,12),(5,364,20),(8,410,34),(13,466,50)))+''.join(c(x,y,5,Y)+glow(x,y,18) for x,y in((70,130),(330,130),(120,176),(280,176)))
    if k=='sky': return h(0,0,400,500,70,130,K,4,.08,.4)+cloud(60,120,1)+cloud(350,210,1.1)+hill(462,20,K)+T(house(),90,474,.32)+T(house(),290,480,.32)
    if k=='river': return sky+hill(260,24,K)+p('M168,256 H236 C260,330 330,400 440,520 H-40 C80,420 150,330 168,256Z','#1d4170')+h(110,290,300,490,50,46,W,2,0,.5)+h(60,300,340,490,40,50,K,3,0,.5)+grass(300,40,K,24)
    if k=='mist': return sky+hill(320,44,'#1b3157')+f'<g opacity=".5">'+''.join(limb([(-20,y),(120,y+R.uniform(-14,14)),(280,y+R.uniform(-14,14)),(420,y)],[12,18,16,10],GY) for y in(300,350,400,450))+'</g>'
    return sky
TN={'n':('#081530','#33598a','#12305c'),'p':('#120f28','#54447a','#17122e'),'g':('#0a1730','#5f7e9f','#1b365c'),'r':('#1c0710','#7d2040','#22080f'),'b':('#0a1a3a','#3c74a8','#143463'),'k':(K,'#1c3258','#081530')}
AR={}
def Z(i,bg,*figs,t=None,m=None,mc=M,vy=250,vr=360,vo=.8,over=''):
    AR[i]=(bg,figs,t or 'nbgpn'[i%5],m,mc,vy,vr,vo)
def build(i,fn):
    R.seed(i*7+1);bg,figs,t,m,mc,vy,vr,vo=fn
    b=(moon(*m,mc) if m else '')+BG(bg,i)
    return page(*TN[t],b+''.join(f() if callable(f) else f for f in figs),i%97,200,vy,vr,vo)

def H(x,y,s,robe=D,f='hollow',h='long',arms='down',r=0,fx=1,**k): return T(human(robe,f,k.pop('sk',A),h,arms=arms,**k),x,y,s,r,fx)
def N(x,y,s,kind,col=K,r=0,**k): return T(ahead(kind,col,**k),x,y,s,r)
def Q(x,y,s,kind,col=K,fx=1,r=0,**k):
    if fx==1 and x>=200: x=max(x,min(276,172*s+5))
    return T(beast(kind,col,**k),x,y,s,r,fx)
def Fl(x,y,s,cs=(RD,B,Y),f='',r=0): return T(flame(cs,f),x,y,s,r)
def V(x,y,s,fx=1,sm=1): return T(walker(sm),x,y,s,0,fx)
def face(x,y,s,f,sk=A,h='',hc=K,r=0,hat=''): return T((hairs(h,hc) if h in('wild','thin') else '')+U(c(0,0,24,sk,31),K,1.4)+fc(f,sk)+(hairs(h,hc) if h not in('wild','thin') else '')+HT[hat],x,y,s,r)
def many(f,pts): return ''.join(f(*q) for q in pts)
def stone(x,y,r): return poly([(x+cos(a)*r*R.uniform(.8,1.15),y+sin(a)*r*.8*R.uniform(.8,1.15)) for a in[i*.785 for i in range(8)]],GY,K,3)+hatch(x-r*.5,y-r*.4,x+r*.4,y+r*.4,5,r*.5,K,2,.6,.8)
def streak(x,y,a,L,n=5,col=W): return T(''.join(p(f'M{R.uniform(10,40):.0f},{(i-n/2)*13:.0f} H{L*R.uniform(.6,1):.0f}','none',col,2.4,'opacity=".8"') for i in range(n)),x,y,1,a)
def rope(q,col=Y,w=5): return line(q,K,w+4)+line(q,col,w)+line(q,BR,w*.8,'stroke-dasharray="2 9"')
def ball(x,y,r,col=A,rim=W): return glow(x,y,r*2.2,W,.1)+c(x,y,r,col,None,K,3)+hatch(x-r*.6,y-r*.6,x+r*.5,y+r*.6,14,r*.5,GY,2,.7,.7)
def kapp(x,y,s,arms='reach',robe=TL,f='beak',col='#2f6275',**k): return H(x,y,s,robe,f,'',arms,sk=col,hat='plate',**k)
