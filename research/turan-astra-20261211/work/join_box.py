"""Interval certificate on the parameters (z, k, r) in output/join.md."""
from collections import Counter

S = 2**15

def excludes(box):
    (z,Z),(k,K),(r,R)=box
    if 10*Z <= S: return 3
    # F=k(1-k), d=1-F, p=F-z*d*d/3
    flo = min(k*(S-k),K*(S-K))//S
    fhi = S//4 - max(0,k-S//2,S//2-K)**2//S
    d,D=S-fhi,S-flo
    slack=fhi-z*d*d//(3*S*S)
    if slack<=0:
        return 1
    # q=j-z*(2 theta*d-3 theta^2)
    for i in (6,5,7,4,8,3,9,2,10,1,0,11,12):
        # theta=i/30
        e=max(abs(10*d-i*S),abs(10*D-i*S))
        q=(S-r)*slack + (Z*e*e+300*S-1)//(300*S)
        for j in (0,1,2,3,4,5,6,7,8):
            # alpha=j/10, C=(1-alpha^2)/8
            a=100-j*j
            denom=a*(2*S-K)*(S*S+(S-K)*z)
            num=(900-j*j)*Z*R*slack*S
            b=S-(i*Z+29)//30-(num+denom-1)//denom
            if b<=0 or b**3<4*q*S:
                break
            if b*(100+20*j)*30>=a*(30*(S-k)+i*Z):
                return 2
    return 0

def prove():
    stack=[((0,S),)*3]
    count=Counter()
    while stack:
        box=stack.pop()
        i=excludes(box)
        count[i]+=1
        if i: continue
        j=max(range(3),key=lambda i:box[i][1]-box[i][0])
        a,b=box[j]
        if b-a<=1:
            raise ArithmeticError((S,box,count))
        c=(a+b)//2
        for part in [(c,b),(a,c)]:
            stack.append(box[:j]+(part,)+box[j+1:])
    print(S,sorted(count.items()))

if __name__=='__main__':
    prove()
