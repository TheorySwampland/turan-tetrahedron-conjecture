"""Exact integer boxes for the tripartite orientation inequality. No floats."""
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
    if G+excess(2*B)<=2*t**3//(3*S*S): return 5,None
    if G+excess(2*(2*S-u))+2*upmul(B,C-y)+2*upmul(2*S-u,AX)<=2*S//3: return 6,None
    if v>=0 and G+excess(2*(2*S-v))+2*upmul(A,C-x)+2*upmul(2*S-v,BY)<=2*S//3: return 7,None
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
