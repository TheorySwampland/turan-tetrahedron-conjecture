#!/usr/bin/env python3
"""Exact sufficient density bounds for maximal five-label templates."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import hashlib
import json
import sys
import time

HERE = Path(__file__).resolve().parent


def merge_pair(edges):
    for i,j in combinations(range(5),2):
        if tuple(sorted((i,i,j))) in edges or tuple(sorted((i,j,j))) in edges:
            continue
        if all(int(tuple(sorted((i,i,k))) in edges)+int(tuple(sorted((j,j,k))) in edges)
               >=2*int(tuple(sorted((i,j,k))) in edges) for k in range(5) if k not in (i,j)):
            return [i,j]


def tournament(edges):
    return all(sum(tuple(sorted(e)) in edges for e in ((i,i,j),(i,j,j)))==1
               for i,j in combinations(range(5),2))


def remainder_matrix(edges, minimum, direction=(1,1,1,1,1)):
    # Twice the symmetric matrix of R, where D(r*direction+x)=D(x)+rR,
    # x_minimum=0, and D=5(sum w)^3-9F.
    rest=[i for i in range(5) if i!=minimum]
    polynomial={}
    def add(a,b,c,value):
        key=tuple(sorted((a,b,c)))
        polynomial[key]=polynomial.get(key,0)+value
    weights={i:([(0,direction[i])] if direction[i] else [])+([(1+rest.index(i),1)] if i!=minimum else []) for i in range(5)}
    for a in range(5):
        for b in range(5):
            for c in range(5):
                for x,cx in weights[a]:
                    for y,cy in weights[b]:
                        for z,cz in weights[c]:
                            add(x,y,z,5*cx*cy*cz)
    for edge in edges:
        coefficient=6 if len(set(edge))==3 else 3
        for x,cx in weights[edge[0]]:
            for y,cy in weights[edge[1]]:
                for z,cz in weights[edge[2]]:
                    add(x,y,z,-9*coefficient*cx*cy*cz)
    matrix=[[0]*5 for _ in range(5)]
    for monomial,coefficient in polynomial.items():
        if monomial[0]!=0:
            continue
        i,j=monomial[1:]
        matrix[i][j]+=coefficient*(2 if i==j else 1)
        if i!=j:
            matrix[j][i]+=coefficient
    return matrix


def psd(matrix):
    a=[[Fraction(x) for x in row] for row in matrix]
    for k in range(len(a)):
        if a[k][k]<0:
            return False
        if not a[k][k]:
            if any(a[k][j] for j in range(k+1,len(a))):
                return False
            continue
        for i in range(k+1,len(a)):
            for j in range(i,len(a)):
                a[i][j]-=a[i][k]*a[k][j]/a[k][k]
                a[j][i]=a[i][j]
    return True


def solve(matrix, rhs):
    """Exact Gauss-Jordan solve; None means the square matrix is singular."""
    n=len(rhs)
    a=[[Fraction(x) for x in row]+[Fraction(rhs[i])] for i,row in enumerate(matrix)]
    for k in range(n):
        pivot=next((i for i in range(k,n) if a[i][k]),None)
        if pivot is None:
            return None
        a[k],a[pivot]=a[pivot],a[k]
        divisor=a[k][k]
        a[k]=[x/divisor for x in a[k]]
        for i in range(n):
            if i!=k and a[i][k]:
                factor=a[i][k]
                a[i]=[x-factor*y for x,y in zip(a[i],a[k])]
    return [row[-1] for row in a]


def copositive(matrix):
    """Check all stationary minima on faces of the nonnegative unit simplex.

    Singular bordered systems can be skipped: a minimizer of minimal support
    cannot have one, because a null direction preserves both sum and value
    and permits reducing its support. See five-label-bound.md.
    """
    for size in range(1,len(matrix)+1):
        for subset in combinations(range(len(matrix)),size):
            bordered=[[matrix[i][j] for j in subset]+[-1] for i in subset]
            bordered.append([1]*size+[0])
            stationary=solve(bordered,[0]*size+[1])
            if stationary is not None and all(x>0 for x in stationary[:-1]):
                if stationary[-1]<0:
                    return False
    return True


def quadratic_certificate(matrix):
    if all(x>=0 for row in matrix for x in row):
        return {'method':'nonnegative_coefficient','matrix_twice':matrix}
    negative=[[x if i==j or x<0 else 0 for j,x in enumerate(row)]
              for i,row in enumerate(matrix)]
    if psd(negative):
        return {'method':'negative_part_psd','matrix_twice':matrix,'psd_part_twice':negative}
    if psd(matrix):
        return {'method':'psd','matrix_twice':matrix}
    if copositive(matrix):
        return {'method':'copositive_face_stationarity','matrix_twice':matrix}
    return None


def minimum_subtraction(edges, direction=(1,1,1,1,1)):
    cert=[]
    for k in range(5):
        if not direction[k]:
            continue
        item=quadratic_certificate(remainder_matrix(edges,k,direction))
        if item is None:
            return None
        cert.append({"minimum_label":k,**item})
    return cert


def main():
    start=time.monotonic()
    classification=json.loads((HERE/'five-label-class.json').read_text())
    assert classification['m']==5
    assert len(classification['representative'])==254
    assert len({item['mask'] for item in classification['representative']})==254
    assert sum(item['orbit_size'] for item in classification['representative'])==27589
    edge_positions=[edge for edge in combinations_with_replacement(range(5),3) if len(set(edge))>1]
    representative_sha256=hashlib.sha256(json.dumps(classification['representative'],sort_keys=True,separators=(',',':')).encode()).hexdigest()
    result={'scope':'Exact certificates over all nonnegative real weights for every stored representative',
            'representative_sha256':representative_sha256,
            'classification_dependency':'five-label-class.json; independent audit required',
            'bound_by_mask':{},'unresolved_mask':[]}
    counts={}
    orbit_counts={}
    for item in classification['representative']:
        edges=set(map(tuple,item['edges']))
        assert len(edges)==len(item['edges'])
        assert all(edge in edge_positions for edge in edges)
        assert item['mask']==sum(1<<i for i,edge in enumerate(edge_positions) if edge in edges)
        for four in combinations_with_replacement(range(5),4):
            assert any(four[:i]+four[i+1:] not in edges for i in range(4))
        certificate=None
        pair=merge_pair(edges)
        if pair is not None:
            certificate={'method':'convex_merge','pair':pair}
        elif tournament(edges):
            certificate={'method':'tournament'}
        else:
            minimum=minimum_subtraction(edges)
            if minimum is not None:
                certificate={'method':'minimum_subtraction','remainder_certificate':minimum}
            else:
                for size in (3,2,4,1):
                    for subset in combinations(range(5),size):
                        direction=tuple(int(i in subset) for i in range(5))
                        minimum=minimum_subtraction(edges,direction)
                        if minimum is not None:
                            certificate={'method':'ray_subtraction','direction':direction,'remainder_certificate':minimum}
                            break
                    if certificate:
                        break
        if certificate:
            result['bound_by_mask'][item['mask']]=certificate
            method=certificate['method']
            counts[method]=counts.get(method,0)+1
            orbit_counts[method]=orbit_counts.get(method,0)+item['orbit_size']
        else:
            result['unresolved_mask'].append(item['mask'])
    result['class_count_by_method']=counts
    result['orbit_count_by_method']=orbit_counts
    result['covered_class_count']=sum(counts.values())
    result['unresolved_class_count']=len(result['unresolved_mask'])
    assert not result['unresolved_mask'], result['unresolved_mask']
    assert sum(orbit_counts.values())==27589
    result['status']='All 254 stored five-label classes have exact density upper bound 5/9'
    result['analytic_dependency']=['four-label-bound.md: arbitrary real weights on at most four positive labels','structure.md: weighted tournament theorem']
    result['python_version']=sys.version.split()[0]
    result['elapsed_seconds']=round(time.monotonic()-start,6)
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    main()
