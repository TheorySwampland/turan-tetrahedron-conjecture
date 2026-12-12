"""Integer interval verification for arbitrary tripartite orientations.

See output/tripartite-cycle.md. All real inputs are covered by closed
intervals. An unresolved leaf raises ArithmeticError.
"""
from collections import Counter

# Each interval endpoint represents an integer multiple of 1/S, including
# products with outward rounding. Changing BITS allows finer subdivisions.
BITS = 17
S = 1 << BITS

def upmul(x,y):
    return -((-x*y)//S)

def check(cells):
    # t,u,x,y ; a=1+u , b=1+t-u , c=1-t
    (t,T),(u,U),(x,X),(y,Y) = cells
    for _ in range(2):
        t = max(t, u//2)
        T = min(T, U*2, S-x-y)
        u = max(u, t//2)
        U = min(U, T*2)
        X = min(X, S-t-y)
        Y = min(Y, S-t-x)
    if t>T or u>U or x>X or y>Y:
        return 1,None
    v,V = max(t-U,-T),min(T-u,(T+1)//2)
    a,A = S+u,S+U
    b,B = S+v,S+V
    c,C = S-T,S-t
    if x+y>C: return 1,None
    if X+V<=c and Y+U<=c: return 2,None
    # Upper bounds for G from direct formula and from convex interpolation.
    uv = upmul(U if V>=0 else u,V)
    g0 = min(upmul(uv,T if uv>=0 else t),upmul(upmul(T,T),T)//4+1)
    ax,AX = a*x//S,upmul(A,X)
    by,BY = b*y//S,upmul(B,Y)
    gx = upmul(AX if V+X>=c else ax,V+X-c)
    gy = upmul(BY if U+Y>=c else by,U+Y-c)
    G = min(g0+gx+gy,S//4)
    if G<=0: return 3,None
    # t^2-uv = u^2+tv >= 3t^2/4
    d = max(t*t//S - uv,3*t*t//(4*S),u*u//S+((t if v>=0 else T)*v)//S)+ax+by
    j = min(G-d*d//(3*S), S//16)
    if j<=0: return 4,None
    den = max(S,b+t)+2*d//3-(S+19)//20
    m = -((-j*S)//den)
    abloss = max(S,b+t) - (S+13)//14
    def excess(k):
        return upmul(max(0,k-abloss),m)
    # Merging the smaller part C into one other part and trimming high
    # internal degrees in just one of the two independent parts.
    for p,P,Q,R,ylo,miso,code in (
                (u,U,V,B,y,AX,7), (v,V,U,A,x,BY,8)):
        if p<0: continue
        h=min(S//6,p//2)
        kappa=(3*(S-h)+3)//4
        mu=min(S+P,2*S-p,2*(S-h))
        if 4*Q>3*(S-h)+8*h: continue
        z=max(0,p-S//2,S//2-P)
        margin=(4*z*z*(S+2*h)+3*S*S*h-(9*S+h)*h*h)//(4*S*S)
        err=upmul(kappa,upmul(R,C-ylo))+upmul(max(0,mu+Q-2*h),miso)+excess(mu-2*h)
        if margin>=err: return code,None
    # Shifted marked covers
    def gain(h):
        return ((2*h*d-3*h*h)//S)
    def cubic(z):
        return max(0,z)**3//(4*S*S)
    zmin = d*d//(3*S)
    # jper is a spare upper bound on G-Z.
    shifts = sorted({0,d//3,min(S//8,d//3),min(S//6,d//3),min(S//16,d//3)})
    for h in shifts:
        j0 = gain(h)
        zmin = max(zmin,j0+cubic(t-h)-excess(min(B,2*max(0,T-h))-2*h))
        for f,cap,cross,opp,active in ((y,B,AX,A,True),(x,A,BY,B,v>=0)):
            if not active: continue
            zmin = max(zmin,j0+cubic(S-h)-excess(min(opp,2*(S-h))-2*h)
                       -2*upmul(S-h,upmul(cap,C-f)+cross))
        if zmin>=G: return 5,None
    jper=G-zmin
    for q,f,F,opp,active in ((b,y,Y,A,True),(a,x,X,B,v>=0)):
        if not active: continue
        if q<=C: continue
        for h in shifts:
            tau=max(0,T+F-h)
            p=gain(h)+cubic(t+f-h)-excess(min(opp,2*tau)-2*h)
            if (p-G)*(q-C)>=max(0,2*tau-q+C)*jper: return 6,None
    return 0,((t,T),(u,U),(x,X),(y,Y))

def prove():
    stack = [((0,S),)*4]
    counts = Counter()
    while stack:
        how, box = check(stack.pop())
        counts[how]+=1
        if how:
            continue
        j=max(range(4),key=lambda i:box[i][1]-box[i][0])
        l,h=box[j]
        if h-l<=1:
            raise ArithmeticError((S,box,counts))
        k=(l+h)//2
        stack.extend(box[:j]+(new,)+box[j+1:] for new in ((k,h),(l,k)))
    print('Exhausted closed boxes at scale', S)
    print(sorted(counts.items()))
if __name__=='__main__':
    prove()
