#!/usr/bin/env python3
"""Enumerate sparse six-label missing-pair families and certify weighted bounds."""
import argparse
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
import hashlib
import json
from pathlib import Path
import resource
import runpy
import time

HERE = Path(__file__).resolve().parent
OLD = runpy.run_path(str(HERE/'five-label-bound.py'))
M = 6
ALPHABET = [e for e in combinations_with_replacement(range(M),3) if len(set(e))>1]
INDEX = {e:i for i,e in enumerate(ALPHABET)}
TRIPLES = list(combinations(range(M),3))
QUADS = list(combinations(range(M),4))


def edges_of(mask):
    return {e for i,e in enumerate(ALPHABET) if mask>>i&1}


def literal_check(edges):
    return all(any(q[:i]+q[i+1:] not in edges for i in range(4))
               for q in combinations_with_replacement(range(M),4))


def classify(kind,cpu_limit):
    started=time.process_time()
    missing={'adjacent':{(0,1),(0,2)},'matching':{(0,1),(2,3),(4,5)},
             'disjoint':{(0,1),(2,3)}}[kind]
    pairs=[p for p in combinations(range(M),2) if p not in missing]
    masks=set()
    histogram=Counter()
    for code in range(1<<len(pairs)):
        assert time.process_time()-started<cpu_limit, 'Enumeration CPU cap reached'
        arcs={(b,a) if code>>i&1 else (a,b) for i,(a,b) in enumerate(pairs)}
        eligible={e for e in TRIPLES if not any(all((a,b) in arcs for b in e if b!=a) for a in e)}
        conflicts=[q for q in QUADS if all(e in eligible for e in combinations(q,3))]
        histogram[len(conflicts)]+=1
        if not conflicts:
            deletions=[()]
        elif kind=='adjacent':
            common=(0,1,2)
            assert all(common in combinations(q,3) for q in conflicts)
            choices=[tuple(e for e in combinations(q,3) if e!=common) for q in conflicts]
            assert len(set().union(*map(set,choices)))==3*len(conflicts)
            deletions=[(common,)]+list(product(*choices))
        else:
            choices=[tuple(combinations(q,3)) for q in conflicts]
            assert len(set().union(*map(set,choices)))==4*len(conflicts)
            deletions=product(*choices)
        repeated={tuple(sorted((a,a,b))) for a,b in arcs}
        for deleted in deletions:
            edges=repeated | (eligible-set(deleted))
            mask=sum(1<<INDEX[e] for e in edges)
            assert mask not in masks
            masks.add(mask)
    automorphisms=[p for p in permutations(range(M))
                   if {tuple(sorted((p[a],p[b]))) for a,b in missing}==missing]
    maps=[[INDEX[tuple(sorted(p[a] for a in e))] for e in ALPHABET] for p in automorphisms]
    remaining=set(masks)
    representative=[]
    while remaining:
        assert time.process_time()-started<cpu_limit, 'Enumeration CPU cap reached'
        mask=min(remaining)
        selected=[i for i in range(len(ALPHABET)) if mask>>i&1]
        orbit={sum(1<<mapping[i] for i in selected) for mapping in maps}
        assert orbit<=remaining
        remaining.difference_update(orbit)
        edges=edges_of(mask)
        assert literal_check(edges)
        # H is maximal among eligible distinct triples; repeated arcs are fixed.
        for e in TRIPLES:
            if e not in edges:
                assert not literal_check(edges|{e})
        representative.append({'mask':mask,'fixed_pattern_orbit_size':len(orbit),
                               'edges':[list(ALPHABET[i]) for i in selected]})
    assert sum(item['fixed_pattern_orbit_size'] for item in representative)==len(masks)
    return {'kind':kind,'m':M,'missing_pair':sorted(missing),'orientation_count':1<<len(pairs),
            'conflict_count_histogram':dict(sorted(histogram.items())),
            'maximal_H_template_count':len(masks),'isomorphism_class_count':len(representative),
            'sorted_labeled_mask_sha256':hashlib.sha256((''.join(str(mask)+'\n' for mask in sorted(masks))).encode()).hexdigest(),
            'pattern_automorphism_count':len(automorphisms),
            'canonical_convention':'minimum edge-position mask under automorphisms of the fixed missing graph',
            'maximality_scope':'distinct edges maximal with repeated-edge orientation fixed; no missing arc is added',
            'all_representatives_literal_checked':True,'representative':representative,
            'cpu_seconds':round(time.process_time()-started,6),
            'max_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


def merge_pair(edges):
    for i,j in combinations(range(M),2):
        if tuple(sorted((i,i,j))) in edges or tuple(sorted((i,j,j))) in edges:
            continue
        if all(int(tuple(sorted((i,i,k))) in edges)+int(tuple(sorted((j,j,k))) in edges)
               >=2*int(tuple(sorted((i,j,k))) in edges) for k in range(M) if k not in (i,j)):
            return [i,j]


def deficit_derivative(edges, v):
    total=sum(v)
    value=5*total**3
    gradient=[15*total**2]*M
    hessian=[[30*total]*M for _ in range(M)]
    for edge in edges:
        coefficient=54 if len(set(edge))==3 else 27
        value-=coefficient*v[edge[0]]*v[edge[1]]*v[edge[2]]
        for p in range(3):
            other=[q for q in range(3) if q!=p]
            gradient[edge[p]]-=coefficient*v[edge[other[0]]]*v[edge[other[1]]]
            for q in other:
                r=3-p-q
                hessian[edge[p]][edge[q]]-=coefficient*v[edge[r]]
    return value,gradient,hessian


@cache
def quadratic_certificate(matrix):
    # Previously reviewed dimension-independent exact rational implementation.
    return OLD['quadratic_certificate']([list(row) for row in matrix])


def ray_certificate(edges,v):
    d,g,h=deficit_derivative(edges,v)
    certificates=[]
    for k in range(M):
        if not v[k]:
            continue
        rest=[i for i in range(M) if i!=k]
        matrix=tuple(tuple(row) for row in
                     [[2*d]+[g[i] for i in rest]]+
                     [[g[i]]+[h[i][j] for j in rest] for i in rest])
        if quadratic_certificate(matrix) is None:
            return None
        certificates.append({'minimum_label':k,'matrix_twice':matrix})
    return {'method':'ray_subtraction','direction':v,'remainder':certificates}


def certify(classification,cpu_limit):
    started=time.process_time()
    certificates={}
    unresolved=[]
    unexamined=[]
    method_count=Counter()
    directions=[(1,)*M]+[tuple(int(i in subset) for i in range(M))
                        for size in (3,2,4,5,1) for subset in combinations(range(M),size)]
    directions+=sorted((v for v in product(range(3),repeat=M) if 1 in v and 2 in v),
                       key=lambda v:(sum(x>0 for x in v),sum(v),v))
    for item in classification['representative']:
        if time.process_time()-started>=cpu_limit:
            unexamined.append(item['mask'])
            continue
        edges=set(map(tuple,item['edges']))
        pair=merge_pair(edges)
        certificate={'method':'convex_merge','pair':pair} if pair is not None else None
        if certificate is None:
            for direction in directions:
                certificate=ray_certificate(edges,direction)
                if certificate is not None:
                    break
                if time.process_time()-started>=cpu_limit:
                    break
        if certificate is None:
            unresolved.append(item['mask'])
        else:
            certificates[item['mask']]=certificate
            method_count[certificate['method']]+=1
    # Store unique matrices once. Every matrix is regenerated from its template
    # and ray, so these records also remain convenient independent proof input.
    matrix_table={}
    key_to_index={}
    for certificate in certificates.values():
        for entry in certificate.get('remainder',[]):
            matrix=entry.pop('matrix_twice')
            if matrix not in key_to_index:
                key_to_index[matrix]=len(key_to_index)
                matrix_table[key_to_index[matrix]]=quadratic_certificate(matrix)
            entry['matrix_id']=key_to_index[matrix]
    return {'kind':classification['kind'],'scope':'arbitrary nonnegative real weights on the stored six-label family',
            'analytic_dependency':'five-label-bound.md, including its dimension-independent quadratic copositivity lemma',
            'method_count':dict(method_count),'covered_class_count':len(certificates),
            'unresolved_mask':unresolved,'unexamined_mask':unexamined,
            'all_classes_covered':not unresolved and not unexamined,
            'certificate_by_mask':certificates,'quadratic_certificate_by_id':matrix_table,
            'cpu_seconds':round(time.process_time()-started,6),
            'quadratic_cache':str(quadratic_certificate.cache_info()),
            'max_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kind',choices=('adjacent','matching','disjoint'),required=True)
    parser.add_argument('--phase',choices=('classify','certify'),required=True)
    parser.add_argument('--cpu-limit',type=float,default=60)
    parser.add_argument('--input',type=Path)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    if args.phase=='classify':
        result=classify(args.kind,args.cpu_limit)
    else:
        assert args.input is not None
        classification=json.loads(args.input.read_text())
        assert classification['kind']==args.kind
        result=certify(classification,args.cpu_limit)
        result['input_classification']=args.input.name
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('representative','certificate_by_mask','quadratic_certificate_by_id')}))

if __name__=='__main__':
    main()
