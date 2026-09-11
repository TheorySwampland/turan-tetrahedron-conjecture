"""Exact template-connection fixtures for the analytic marked theorem; no search."""

from fractions import Fraction as F
import hashlib
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path
import resource
import time

HERE = Path(__file__).resolve().parent
COUNTS = {'templates':0,'four_label_multisets':0,'arbitrary_core_fixtures':0,
          'optimized_integer_conversions':0,'positive_core_arc_strict_fixtures':0,
          'five_ninths_equality_fixtures':0}


def tournament_energy(weights, arcs):
    scores = [sum(weights[j] for j in range(len(weights)) if (i,j) in arcs)
              for i in range(len(weights))]
    return sum(w**3+3*w*d*d for w,d in zip(weights,scores)),scores


def orientation(n, code):
    return {(j,i) if code >> bit & 1 else (i,j)
            for bit,(i,j) in enumerate(combinations(range(n),2))}


def check(core, tail_weights, types, tail_arcs):
    weights = list(core)+list(tail_weights)
    n,N = len(weights),sum(weights)
    assert min(weights) >= 0 and N > 0
    assert len(types) == len(tail_weights) and set(types) <= {0,7}
    arcs = {(1,2)}|{(i+3,j+3) for i,j in tail_arcs}
    for j,sigma in enumerate(types,3):
        arcs |= {(i,j) if sigma == 7 else (j,i) for i in range(3)}
    distinct = {edge for edge in combinations(range(n),3)
                if all(sum((i,j) in arcs for j in edge if j != i) < 2 for i in edge)}
    repeated = {tuple(sorted((i,i,j))) for i,j in arcs}
    edges = distinct|repeated
    K = sum((6 if len(set(edge)) == 3 else 3)*weights[edge[0]]*weights[edge[1]]*weights[edge[2]]
            for edge in edges)
    checked = 0
    for four in combinations_with_replacement(range(n),4):
        assert any(tuple(four[j] for j in range(4) if j != i) not in edges for i in range(4))
        checked += 1
    x,y,z = core
    s = sum(core)
    collapsed = [s]+list(tail_weights)
    collapsed_arcs = {(i+1,j+1) for i,j in tail_arcs}
    collapsed_arcs |= {(0,j+1) if sigma == 7 else (j+1,0) for j,sigma in enumerate(types)}
    S,scores = tournament_energy(collapsed,collapsed_arcs)
    v = scores[0]
    r = max(s-v,0)
    J = 3*y*z*(2*x+y-2*v)
    assert K == N**3-S+J
    assert 9*S-4*N**3-5*r**3 >= 0
    deficit_numerator = 5*r**3-9*J
    assert 9*K <= 5*N**3-deficit_numerator
    if s > v:
        assert 9*J <= 4*r**3 and deficit_numerator >= r**3 > 0
    else:
        assert F(deficit_numerator,9) == 3*y*z*(2*(v-s)+y+2*z) >= 0
    if y*z > 0:
        assert 9*K < 5*N**3
        COUNTS['positive_core_arc_strict_fixtures'] += 1
    if 9*K == 5*N**3:
        positive = [i for i,w in enumerate(collapsed) if w > 0]
        assert len(positive) == 3 and {collapsed[i] for i in positive} == {F(N,3)}
        assert all(sum(j in positive and (i,j) in collapsed_arcs for j in range(len(collapsed))) == 1 for i in positive)
        if s:
            assert s == v == F(N,3) and y*z == 0
            assert sorted(sigma for sigma,w in zip(types,tail_weights) if w > 0) == [0,7]
        COUNTS['five_ninths_equality_fixtures'] += 1
    COUNTS['templates'] += 1
    COUNTS['four_label_multisets'] += checked
    return {'certificate':{'weights':weights,'edges':[list(e) for e in sorted(edges)]},
            'N':N,'K':K,'density':str(F(K,N**3)),'margin':9*K-5*N**3,
            'collapsed_energy':S,'marked_mass':s,'marked_outgoing_mass':v,'core_gain':J,
            'checked_four_label_multisets':checked,'valid':True}


def main():
    started = time.process_time()
    # Fixed verification grid, with no score optimization or candidate search.
    for types,code,core in product(product((0,7),repeat=3),range(8),product(range(3),repeat=3)):
        check(core,(1,2,4),types,orientation(3,code))
        COUNTS['arbitrary_core_fixtures'] += 1
        assert time.process_time()-started < 8
    retained = []
    for core in ((1,1,0),(1,0,1),(2,0,0)):
        row = check(core,(2,2),(0,7),{(1,0)})
        assert F(row['density']) == F(5,9)
        retained.append({'name':'positive_mark_equality_'+''.join(map(str,core)),**row})
    for types in product((0,7),repeat=3):
        row = check((0,0,0),(2,2,2),types,{(0,1),(1,2),(2,0)})
        assert F(row['density']) == F(5,9)
        if types in ((0,0,0),(0,7,7)):
            retained.append({'name':'zero_core_equality_'+''.join(map(str,types)),**row})
    # Verify the original exact -27G conversion on fixed small tournaments.
    for n in range(1,5):
        profiles = (tuple(range(1,n+1)),(n+2,)+(1,)*(n-1))
        for weights,code in product(profiles,range(1 << (n*(n-1)//2))):
            arcs = orientation(n,code)
            N = sum(weights)
            S,scores = tournament_energy(weights,arcs)
            for mark,s in enumerate(weights):
                v = scores[mark]
                r = max(s-v,0)
                G = 9*S-4*N**3-4*r**3
                assert G >= r**3
                if not r:
                    continue
                other = [j for j in range(n) if j != mark]
                index = {j:i for i,j in enumerate(other)}
                tail_arcs = {(index[i],index[j]) for i,j in arcs if i != mark and j != mark}
                types = tuple(7 if (mark,j) in arcs else 0 for j in other)
                row = check((3*v,2*r,r),tuple(3*weights[j] for j in other),types,tail_arcs)
                assert row['N'] == 3*N
                assert row['K'] == 27*(N**3-S)+12*r**3
                assert row['margin'] == -27*G <= -27*r**3 < 0
                COUNTS['optimized_integer_conversions'] += 1
                if n == 1 and weights == (1,):
                    assert F(row['density']) == F(4,9)
                    retained.append({'name':'marked_singleton_strong_bound_equality',
                                     'original_weights':list(weights),'original_arcs':[],
                                     'original_mark':mark,'original_gap':G,**row})
                if n == 3 and weights == (1,2,3) and code == 2 and mark == 2:
                    assert min(row['certificate']['weights']) > 0 and set(types) == {0,7}
                    retained.append({'name':'positive_integer_core_conversion',
                                     'original_weights':list(weights),'original_arcs':[list(e) for e in sorted(arcs)],
                                     'original_mark':mark,'original_gap':G,**row})
    assert any(row['name'] == 'positive_integer_core_conversion' for row in retained)
    result = {'passed':True,'count':COUNTS,'retained_fixture':retained,
              'review_source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'cpu_seconds':time.process_time()-started,
              'peak_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              'independent_full_multiset_receiver':True,
              'primary_tournament_checker_called':False,
              'numerical_search_performed':False,
              'planned_search_written_or_run':False}
    (HERE/'marked-template-connection-result.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'retained_fixture'},indent=2))


if __name__ == '__main__':
    main()
