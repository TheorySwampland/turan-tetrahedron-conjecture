#!/usr/bin/env python3
"""Independent arithmetic and literal-receiver audit of the accepted partial result."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import resource
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from template import inspect


class Poly:
    def __init__(self, value=0):
        self.terms = ({p:F(c) for p,c in value.items() if c} if isinstance(value,dict)
                      else ({(0,)*9:F(value)} if value else {}))
    @staticmethod
    def cast(value):
        return value if isinstance(value,Poly) else Poly(value)
    def __add__(self, other):
        out=dict(self.terms)
        for p,c in self.cast(other).terms.items(): out[p]=out.get(p,F(0))+c
        return Poly(out)
    __radd__=__add__
    def __neg__(self): return Poly({p:-c for p,c in self.terms.items()})
    def __sub__(self,other): return self+-self.cast(other)
    def __rsub__(self,other): return self.cast(other)+-self
    def __mul__(self,other):
        out={}
        for p,c in self.terms.items():
            for q,d in self.cast(other).terms.items():
                key=tuple(a+b for a,b in zip(p,q));out[key]=out.get(key,F(0))+c*d
        return Poly(out)
    __rmul__=__mul__
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        result=Poly(1)
        for _ in range(n): result=result*self
        return result
    def substitute(self,values):
        out=Poly()
        for p,c in self.terms.items():
            term=Poly(c)
            for value,power in zip(values,p): term=term*value**power
            out+=term
        return out


def variables():
    return [Poly({tuple(int(i==j) for i in range(9)):1}) for j in range(9)]


def cone_constant(s,u,v):
    return (s**3-12*u*s*s-F(6,5)*v*s*s+15*s*u*u-24*s*u*v
            +6*s*v*v+6*u*u*v-F(6,5)*u*v*v)


def algebra(primary):
    h,L,Q,x,s,u,v,a,b=variables()
    names=[]
    def identity(name,expr):
        assert not expr.terms,(name,expr.terms)
        names.append(name)
    low=F(5,9)-F(5,4)*(F(3,5)-F(1,3))**2+F(9,5)*L
    identity('low_moment_cap',low-F(7,15)-F(9,5)*L)
    identity('low_moment_witness_gap',F(25,72)+F(13,6)*L-low-F(11,30)*L+F(43,360))
    assert F(11,30)*F(1,3)-F(43,360)==F(1,360)>0
    identity('two_atom_critical_equation',(3*a-h-2*L)**2-(h*h-2*h*L+4*L*L)
             -3*(3*a*a-2*(h+2*L)*a+2*h*L))
    upper=F(5,9)*h**3+L*h*h+F(9,5)*L*L*h
    identity('internal_stability_square',h*upper-F(5,9)*h**4+F(5,4)*(Q-h*h*F(1,3))**2
             -3*L*Q*h-F(5,4)*(Q-h*h*F(1,3)-F(6,5)*h*L)**2)
    t=u+v
    C=cone_constant(s,u,v)
    # Rebuild the source upper bound from its two independent block bounds.
    phiU=F(5,9)*u**3+v*u*u+F(9,5)*v*v*u
    phiV=F(5,9)*v**3+s*v*v+F(9,5)*s*s*v
    core=3*t*x*x+3*u*s*s+6*s*u*v+F(4,9)*s**3+6*x*s*t+F(3,2)*x*s*s
    quadratic=5*x*x+(15*s-12*t)*x+F(3,2)*s*s-24*s*t+15*t*t
    identity('dominant_cone_gap',5*(x+s+t)**3-9*(phiU+phiV+core)-x*quadratic-C)
    discriminant=20*(F(3,2)*s*s-24*s*t+15*t*t)-(15*s-12*t)**2
    identity('dominant_x_discriminant',discriminant-156*t*t+120*s*t+195*s*s)
    identity('dominant_discriminant_positive_form',156*(6*s+a)**2-120*s*(6*s+a)-195*s*s
             -4701*s*s-1752*s*a-156*a*a)
    values=variables();values[5]=4*s+2*b+a;values[6]=2*s+b
    expanded=C.substitute(values)
    certified=(F(977,5)*s**3+306*s*s*b+F(738,5)*s*b*b+F(108,5)*b**3
               +a*(F(756,5)*s*s+F(636,5)*s*b+F(114,5)*b*b)+a*a*(27*s+6*b))
    identity('dominant_constant_positive_form',expanded-certified)
    saved={tuple(row['power']):F(row['coefficient']) for row in primary['positive_cone_coefficients']}
    assert len(saved)==9 and saved==certified.terms and all(c>0 for c in saved.values())
    E=v
    variance=78-2*Q+E-(52-Q)**2*F(1,36)
    identity('merged_reference_variance',variance-F(26,9)-F(8,9)*Q+Q*Q*F(1,36)-E)
    identity('merged_reference_joint',(Q+2)**2*F(1,12)+2*variance-Q*Q*F(1,36)-F(19,9)*Q-F(55,9)-2*E)
    # Derive the transfer from the actual 100/111 source formula, with an atom U.
    U,V,Y,Z=4-x,F(2),F(2),F(1)
    T=U+V;flow_moment=V*V+2*U*V
    source=(3*U*U*V+3*T*x*x+3*U*(Y*Y+Z*Z)+3*flow_moment*(Y+Z)
            +3*Y*Y*Z+6*x*T*(Y+Z)+6*x*Y*Z)
    identity('joint_core_U_transfer',source-348-21*x-6*x*x+3*x**3)
    assert names==primary['identities']
    return names


def orient(size,kind):
    if kind=='transitive': return set(combinations(range(size),2))
    if size%2: return {(i,j) if (j-i)%size<=size//2 else (j,i) for i,j in combinations(range(size),2)}
    assert size==4
    return {(0,1),(1,2),(2,0),(0,3),(3,1),(2,3)}


def uniform_arcs(core,U,V,Ua,Va):
    cut=3+len(U);n=cut+len(V)
    out={(1,2)}|{(i+3,j+3) for i,j in Ua}|{(i+cut,j+cut) for i,j in Va}
    out|={(i,j) for i in range(3,cut) for j in range(cut,n)}
    for j in range(3,n):
        out.add((0,j))
        for i in (1,2): out.add((i,j) if j<cut else (j,i))
    return out


def numerator(weights,edges):
    total=0
    for edge in edges:
        counts=Counter(edge)
        assert len(counts) in (2,3)
        term=3 if len(counts)==2 else 6
        for i,power in counts.items(): term*=weights[i]**power
        total+=term
    return total


def verify(payload,weights,expected_arcs,counters):
    assert payload['weights']==weights
    edges={tuple(e) for e in payload['edges']}
    assert len(edges)==len(payload['edges'])
    arcs=set()
    for edge in edges:
        counts=Counter(edge)
        if len(counts)==2:
            source=next(i for i,c in counts.items() if c==2)
            target=next(i for i,c in counts.items() if c==1)
            arcs.add((source,target))
    assert arcs==expected_arcs
    expected={tuple(sorted((i,i,j))) for i,j in arcs}
    expected|={edge for edge in combinations(range(len(weights)),3)
               if all(sum((i,j) in arcs for j in edge if i!=j)<=1 for i in edge)}
    assert edges==expected
    value=numerator(weights,edges)
    answer=inspect(payload)
    assert answer['valid'] and answer['K']==value
    counters['receiver_objects']+=1
    counters['four_label_multisets']+=answer['checked_four_label_multisets']
    return value


def stats(weights,arcs):
    scores=[sum(weights[j] for j in range(len(weights)) if (i,j) in arcs) for i in range(len(weights))]
    h=sum(weights);Q=sum(w*w for w in weights);R=sum(w**3 for w in weights)
    E=sum(w*d*d for w,d in zip(weights,scores))
    repeated={tuple(sorted((i,i,j))) for i,j in arcs}
    cycles={edge for edge in combinations(range(len(weights)),3)
            if all(sum((i,j) in arcs for j in edge if j!=i)==1 for i in edge)}
    direct=numerator(weights,repeated|cycles)
    assert direct==h**3-R-3*E
    return {'mass':h,'Q':Q,'R':R,'E':E,'F':direct}


def fixtures(primary):
    counts={'receiver_objects':0,'four_label_multisets':0}
    rectangle_profiles=[
        ('both_new_two_atom_window',[100,72,72],[245]*5,[105]*4,'cyclic','transitive',[1050,175],[360,60]),
        ('low_moment_threshold_witness',[1,1,1],[2,2,2],[2],'cyclic','transitive',[5,1],[2]),
        ('high_moment_same_Q',[2,20,20],[85,16,4],[35],'cyclic','transitive',[84,21],[35]),
        ('singleton_threshold',[1,1,1],[1,1,1,1],[2],'cyclic','transitive',[4],[2])]
    assert [row['name'] for row in primary['rectangle_fixtures']]==[p[0] for p in rectangle_profiles]
    for row,(name,core,U,V,Uk,Vk,newU,newV) in zip(primary['rectangle_fixtures'],rectangle_profiles):
        Ua,Va=orient(len(U),Uk),orient(len(V),Vk)
        newUa,newVa=orient(len(newU),'transitive'),orient(len(newV),'transitive')
        old=verify(row['source'],core+U+V,uniform_arcs(core,U,V,Ua,Va),counts)
        new=verify(row['replacement'],core+newU+newV,uniform_arcs(core,newU,newV,newUa,newVa),counts)
        US,VS,nu,nv=stats(U,Ua),stats(V,Va),stats(newU,newUa),stats(newV,newVa)
        assert [US,VS,nu,nv]==[row['U_stats'],row['V_stats'],row['new_U_stats'],row['new_V_stats']]
        u,v,s=sum(U),sum(V),sum(core[1:])
        assert nu['mass']==u<=3*v and nv['mass']==v<=3*s
        gainU=nu['F']+3*v*nu['Q']-US['F']-3*v*US['Q']
        gainV=nv['F']+3*s*nv['Q']-VS['F']-3*s*VS['Q']
        assert gainU==row['U_gain']>=0 and gainV==row['V_gain']>=0
        assert new-old==gainU+gainV>0
        assert old==row['source_numerator'] and new==row['replacement_numerator']
        assert len(core+newU+newV)<=7 and 9*new<=5*sum(core+newU+newV)**3
        if name=='high_moment_same_Q': assert 5*US['Q']>=3*u*u and US['Q']==nu['Q']
        if name=='both_new_two_atom_window':
            assert 2*v<u<=3*v and 2*s<v<=3*s
            for h,L,a in ((u,v,newU[0]),(v,s,newV[0])):
                assert 3*a*a-2*(h+2*L)*a+2*h*L==0
    counts['rectangle_replacements']=len(rectangle_profiles)
    cone_profiles=[
        ('boundary_cone',[3,3,3],[8,8,8],[4,4,4],'cyclic','cyclic'),
        ('outside_rectangle_large_V',[3,1,1],[7,5,3,2],[4,2,1],'cyclic','cyclic'),
        ('outside_rectangle_large_U',[1,1,1],[9,5,3,1],[3,2],'transitive','transitive')]
    assert [row['name'] for row in primary['dominant_fixtures']]==[p[0] for p in cone_profiles]
    for row,(name,core,U,V,Uk,Vk) in zip(primary['dominant_fixtures'],cone_profiles):
        weights=core+U+V;arcs=uniform_arcs(core,U,V,orient(len(U),Uk),orient(len(V),Vk))
        value=verify(row['certificate'],weights,arcs,counts)
        s,u,v=sum(core[1:]),sum(U),sum(V)
        assert u>=2*v and v>=2*s>0
        C=cone_constant(F(s),F(u),F(v));deficit=5*sum(weights)**3-9*value
        assert C>=F(977,5)*s**3>0 and deficit>=C
        assert row['numerator']==value and row['ninefold_deficit']==deficit and F(row['certified_lower'])==C
        assert row['outside_rectangle']==(u>3*v or v>3*s)
    counts['dominant_cone_fixtures']=len(cone_profiles)
    merge_profiles=[('atom',1,[2],set()),('balanced_U',3,[2,2,2],{(0,1),(1,2),(2,0)})]
    assert [row['name'] for row in primary['merge_diagnostics']]==[p[0] for p in merge_profiles]
    for row,(name,scale,U,Ua) in zip(primary['merge_diagnostics'],merge_profiles):
        core=[2*scale,2*scale,scale];V=[2*scale]
        arcs=uniform_arcs(core,U,V,Ua,set())
        source=verify(row['source'],core+U+V,arcs,counts)
        def mapping(i): return 0 if i==0 else (1 if i in (1,2) else i-1)
        merged_arcs={(mapping(i),mapping(j)) for i,j in arcs if mapping(i)!=mapping(j)}
        weights=[2*scale,3*scale]+U+V
        merged=verify(row['merged'],weights,merged_arcs,counts)
        assert source==row['source_numerator'] and merged==row['merged_numerator']
        assert source-merged==12*scale**3
        n=sum(weights);Q=(weights[0]+weights[1])**2+sum(w*w for w in weights[2:])
        ds=[sum(weights[j] for j in range(len(weights)) if (i,j) in merged_arcs) for i in range(len(weights))]
        energy=sum(w*d*d for w,d in zip(weights,ds));variance=F(energy)-F((n*n-Q)**2,4*n)
        moment=F(3,4*n)*(Q-F(n*n,3))**2
        J2=(moment+2*variance)/scale**3;J52=(moment+F(52,25)*variance)/scale**3
        assert [Q,energy,ds]==[row['part_second_moment'],row['score_energy'],row['scores']]
        assert variance==F(row['variance']) and J2==F(row['normalized_J2']) and J52==F(row['normalized_J52_over_25'])
        if name=='atom': assert J2==15 and variance/scale**3==6 and J2>12
        else: assert J2==F(871,81) and variance/scale**3==F(398,81) and J52==F(22571,2025)<12
    counts['merge_diagnostics']=len(merge_profiles)
    assert counts==primary['counts']
    return counts


def main():
    started=time.process_time()
    primary_path=HERE/'majority-extension-result.json'
    primary=json.loads(primary_path.read_text())
    assert primary['status']=='PASS'
    identities=algebra(primary);counts=fixtures(primary)
    for name,expected in primary['dependencies'].items():
        assert sha256((HERE/name).read_bytes()).hexdigest()==expected,name
    assert sha256((HERE/'majority-extension-check.py').read_bytes()).hexdigest()==primary['source_sha256']
    report={'status':'PASS','scope':'Accepted two-atom theorem, two uniform-cross regions, and scoped merge diagnostics; no full-family exclusion',
            'producer_modules_imported':[],'shared_receiver':'template.inspect',
            'identities':identities,'positive_cone_coefficients':primary['positive_cone_coefficients'],'counts':counts,
            'primary_source_sha256':primary['source_sha256'],'primary_result_sha256':sha256(primary_path.read_bytes()).hexdigest(),
            'dependencies':primary['dependencies'],'source_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
            'checking_cpu_seconds':round(time.process_time()-started,6),'process_cpu_seconds':round(time.process_time(),6),
            'peak_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*(1 if sys.platform=='darwin' else 1024),
            'failed_process_runs':[],'search_runs':0}
    output=Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'majority-extension-review.json'
    output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({key:report[key] for key in ('status','counts','checking_cpu_seconds','process_cpu_seconds','peak_rss_bytes')}))


if __name__=='__main__':
    main()
