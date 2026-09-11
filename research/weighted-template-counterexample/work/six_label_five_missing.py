#!/usr/bin/env python3
"""Compact exact proof search for all six-label templates with five missing pairs."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
import hashlib
import json
from pathlib import Path
import resource
import time

import six_label_sparse as BASE
from six_label_three_missing import minimal_covers
from search import Space
from template import inspect

HERE=Path(__file__).resolve().parent
PAIRS=list(combinations(range(6),2))
PAIR_INDEX={p:i for i,p in enumerate(PAIRS)}
ALPHABET=BASE.ALPHABET
INDEX=BASE.INDEX
TRIPLES=BASE.TRIPLES
TINDEX={e:i for i,e in enumerate(TRIPLES)}
FORBIDDEN=[sum(1<<TINDEX[e] for e in combinations(q,3)) for q in combinations(range(6),4)]
CLAUSES=tuple(sorted({sum(1<<INDEX[e] for e in set(q[:i]+q[i+1:] for i in range(4)))
                      for q in combinations_with_replacement(range(6),4)
                      if all(len(set(q[:i]+q[i+1:]))>1 for i in range(4))}))
INCIDENT={i:tuple(c for c in CLAUSES if c>>i&1) for i in range(50)}
RINDEX={(a,b):INDEX[tuple(sorted((a,a,b)))] for a in range(6) for b in range(6) if a!=b}


def write(path,data):
    with path.open('w') as stream:
        json.dump(data,stream,separators=(',',':'))
        stream.write('\n')


def literal(mask):
    return all(mask&c!=c for c in CLAUSES)


def graph_catalog():
    remaining={sum(1<<i for i in chosen) for chosen in combinations(range(15),5)}
    catalog=[]
    while remaining:
        mask=min(remaining)
        edges=[p for i,p in enumerate(PAIRS) if mask>>i&1]
        orbit={sum(1<<PAIR_INDEX[tuple(sorted((p[a],p[b])))] for a,b in edges)
               for p in permutations(range(6))}
        assert orbit<=remaining
        remaining.difference_update(orbit)
        catalog.append({'graph_mask':mask,'missing_pair':edges,'labeled_graph_count':len(orbit),
                        'automorphism_count':720//len(orbit)})
    assert sum(row['labeled_graph_count'] for row in catalog)==3003
    return {'m':6,'missing_pair_count':5,'labeled_graph_count':3003,
            'isomorphism_class_count':len(catalog),'family':catalog}


def extension(mask,missing):
    for a,b in missing:
        assert not mask>>RINDEX[a,b]&1 and not mask>>RINDEX[b,a]&1
        for i,j in ((a,b),(b,a)):
            position=RINDEX[i,j]
            expanded=mask|(1<<position)
            if all(expanded&c!=c for c in INCIDENT[position]):
                assert literal(expanded)
                return ['extend',i,j]
    return None


def classify(family,deadline):
    started=time.process_time()
    missing=set(map(tuple,family['missing_pair']))
    pairs=[p for p in PAIRS if p not in missing]
    masks=set()
    histogram=Counter()
    minimal_covers.cache_clear()
    for code in range(1<<len(pairs)):
        assert time.process_time()<deadline, 'Classification CPU limit reached'
        arcs={(b,a) if code>>j&1 else (a,b) for j,(a,b) in enumerate(pairs)}
        eligible=sum(1<<j for j,e in enumerate(TRIPLES)
                     if not any(all((a,b) in arcs for b in e if b!=a) for a in e))
        clauses=tuple(q for q in FORBIDDEN if q&eligible==q)
        histogram[len(clauses)]+=1
        repeated=sum(1<<RINDEX[a,b] for a,b in arcs)
        for cover in minimal_covers(clauses):
            kept=eligible^cover
            complete=repeated|sum(1<<INDEX[e] for j,e in enumerate(TRIPLES) if kept>>j&1)
            assert complete not in masks
            masks.add(complete)
    automorphisms=[p for p in permutations(range(6))
                   if {tuple(sorted((p[a],p[b]))) for a,b in missing}==missing]
    assert len(automorphisms)==family['automorphism_count']
    maps=[[INDEX[tuple(sorted(p[a] for a in e))] for e in ALPHABET] for p in automorphisms]
    remaining=set(masks)
    records=[]
    counts=Counter()
    for canonical in sorted(masks):
        if canonical not in remaining:
            continue
        assert time.process_time()<deadline, 'Classification CPU limit reached'
        selected=[i for i in range(50) if canonical>>i&1]
        orbit={sum(1<<mapping[i] for i in selected) for mapping in maps}
        assert min(orbit)==canonical and orbit<=remaining
        remaining.difference_update(orbit)
        assert literal(canonical)
        # Literal H maximality is checked directly, including ineligible triples.
        assert all(not literal(canonical | (1 << INDEX[e])) for e in TRIPLES if not (canonical >> INDEX[e] & 1))
        proof=extension(canonical,sorted(missing))
        records.append([canonical,len(orbit),proof])
        counts['extension' if proof else 'arc_maximal_survivor']+=1
    assert not remaining
    assert sum(row[1] for row in records)==len(masks)
    return {'schema':'compact-maximal-H-class-v1','record_schema':['mask','fixed_graph_orbit_size','extension_or_null'],
            'm':6,'missing_pair_count':5,'graph_mask':family['graph_mask'],'missing_pair':sorted(missing),
            'orientation_count':1<<len(pairs),'automorphism_count':len(automorphisms),
            'maximal_H_labeled_count':len(masks),'class_count':len(records),
            'extension_class_count':counts['extension'],'arc_maximal_survivor_count':counts['arc_maximal_survivor'],
            'conflict_count_histogram':dict(sorted(histogram.items())),
            'sorted_labeled_mask_sha256':hashlib.sha256((''.join(str(mask)+'\n' for mask in sorted(masks))).encode()).hexdigest(),
            'record':records,'cpu_seconds':round(time.process_time()-started,6),
            'max_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


@lru_cache(maxsize=20000)
def copositive(matrix):
    if any(matrix[i][i]<0 for i in range(6)):
        return False
    return BASE.OLD['quadratic_certificate']([list(row) for row in matrix]) is not None


def ray(edges,v,deadline):
    d,g,h=BASE.deficit_derivative(edges,v)
    for k in range(6):
        if not v[k]:
            continue
        if time.process_time()>=deadline:
            return None
        rest=[i for i in range(6) if i!=k]
        matrix=tuple(tuple(row) for row in [[2*d]+[g[i] for i in rest]]+
                     [[g[i]]+[h[i][j] for j in rest] for i in rest])
        if not copositive(matrix):
            return False
    return True


def certify(classification,deadline):
    started=time.process_time()
    copositive.cache_clear()
    directions=[(1,)*6]+[tuple(int(i in s) for i in range(6)) for size in (3,2,4,5,1)
                        for s in combinations(range(6),size)]
    directions+=sorted((v for v in product(range(3),repeat=6) if 1 in v and 2 in v),
                       key=lambda v:(sum(a>0 for a in v),sum(v),v))
    proofs={}
    unresolved=[]
    unexamined=[]
    for mask,_,extension_proof in classification['record']:
        if extension_proof:
            continue
        if time.process_time()>=deadline:
            unexamined.append(mask)
            continue
        edges=BASE.edges_of(mask)
        pair=BASE.merge_pair(edges)
        proof=['merge',*pair] if pair is not None else None
        interrupted=False
        if proof is None:
            for v in directions:
                result=ray(edges,v,deadline)
                if result is None:
                    interrupted=True
                    break
                if result:
                    proof=['ray',*v]
                    break
        if proof:
            proofs[mask]=proof
        elif interrupted:
            unexamined.append(mask)
        else:
            unresolved.append(mask)
    count=Counter(p[0] for p in proofs.values())
    return {'schema':'compact-weighted-bound-v1','graph_mask':classification['graph_mask'],
            'scope':'only arc-maximal survivors; extension proofs remain in the classification record',
            'survivor_class_count':classification['arc_maximal_survivor_count'],
            'certified_survivor_count':len(proofs),'proof_by_mask':proofs,'method_count':dict(count),
            'true_unresolved_mask':unresolved,'unexamined_mask':unexamined,
            'all_classes_covered':not unresolved and not unexamined,
            'cpu_seconds':round(time.process_time()-started,6),
            'max_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


def candidate_search(classification,bound,deadline):
    import random
    from fractions import Fraction
    rng=random.Random(58517+classification['graph_mask'])
    space=Space(6)
    counter=Counter()
    rows=[]
    best=None
    for mask in bound['true_unresolved_mask']:
        if time.process_time()>=deadline:
            break
        local=None
        for trial in range(16):
            if time.process_time()>=deadline:
                break
            cuts=sorted([0,3594]+[rng.randrange(3595) for _ in range(5)])
            z=[1+b-a for a,b in zip(cuts,cuts[1:])]
            rng.shuffle(z)
            z,k=space.optimize_weights(mask,z,counter,minimum_weight=1)
            candidate={'mask':mask,'weights':z,'Q':sum(z),'K':k,'margin_9K_minus_5Q3':9*k-5*sum(z)**3}
            if local is None or k>local['K']:
                local=candidate
            if best is None or k>best['K']:
                best=candidate
        if local:
            rows.append(local)
    if best:
        artifact={'weights':best['weights'],'edges':[list(e) for e in sorted(BASE.edges_of(best['mask']))]}
        best['direct_check']=inspect(artifact)
        assert best['direct_check']['valid'] and best['direct_check']['K']==best['K']
        assert Fraction(best['direct_check']['density'])==Fraction(best['K'],best['Q']**3)
        best['edges']=artifact['edges']
    return {'graph_mask':classification['graph_mask'],'scope':'bounded seeded positive-weight integer ascent; no upper bound',
            'target_mask':bound['true_unresolved_mask'],'evaluated_class_count':len(rows),'class_best':rows,
            'best':best,'counter':dict(counter)}


def coverage():
    catalog=json.loads((HERE/'six-label-five-missing-catalog.json').read_text())
    report={'schema':'compact-proof-coverage-v1','family':{},'classified_class_count':0,
            'covered_class_count':0,'method_count':dict(extend=0,merge=0,ray=0),'all_classes_covered':True}
    for family in catalog['family']:
        key=family['graph_mask']
        class_path=HERE/f'six-label-five-missing-g{key}-class.json'
        bound_path=HERE/f'six-label-five-missing-g{key}-bound.json'
        class_payload=class_path.read_bytes()
        bound_payload=bound_path.read_bytes()
        classification=json.loads(class_payload)
        bound=json.loads(bound_payload)
        expected={row[0] for row in classification['record']}
        extensions={row[0] for row in classification['record'] if row[2]}
        additional=set(map(int,bound['proof_by_mask']))
        assert len(expected)==len(classification['record'])==classification['class_count']
        assert additional<=expected-extensions
        remaining=expected-(extensions|additional)
        assert remaining==set(bound['true_unresolved_mask'])|set(bound['unexamined_mask'])
        assert not set(bound['true_unresolved_mask'])&set(bound['unexamined_mask'])
        assert bound['all_classes_covered']==(not remaining)
        counts=Counter(p[0] for p in bound['proof_by_mask'].values())
        counts['extend']=len(extensions)
        for method in report['method_count']:
            report['method_count'][method]+=counts[method]
        report['family'][key]={'class_file':class_path.name,'class_sha256':hashlib.sha256(class_payload).hexdigest(),
                               'bound_file':bound_path.name,'bound_sha256':hashlib.sha256(bound_payload).hexdigest(),
                               'class_count':len(expected),'method_count':dict(counts),
                               'remaining_mask':sorted(remaining)}
        report['classified_class_count']+=len(expected)
        report['covered_class_count']+=len(extensions)+len(additional)
        report['all_classes_covered'] &= not remaining
    write(HERE/'six-label-five-missing-coverage.json',report)
    return report


def main():
    global HERE
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--phase',choices=('classify','certify','coverage'),required=True)
    parser.add_argument('--cpu-limit',type=float,default=240)
    parser.add_argument('--output-directory',type=Path,default=HERE)
    args=parser.parse_args()
    HERE=args.output_directory.resolve()
    HERE.mkdir(parents=True,exist_ok=True)
    if args.phase=='coverage':
        report=coverage()
        print(json.dumps({k:v for k,v in report.items() if k!='family'}),flush=True)
        return
    started=time.process_time()
    deadline=started+args.cpu_limit
    summary={'phase':args.phase,'family':{},'cpu_limit_seconds':args.cpu_limit}
    if args.phase=='classify':
        catalog=graph_catalog()
        write(HERE/'six-label-five-missing-catalog.json',catalog)
        for family in catalog['family']:
            data=classify(family,deadline)
            write(HERE/f"six-label-five-missing-g{family['graph_mask']}-class.json",data)
            brief={key:data[key] for key in ('class_count','maximal_H_labeled_count','extension_class_count','arc_maximal_survivor_count','cpu_seconds')}
            summary['family'][family['graph_mask']]=brief
            print(json.dumps({'graph_mask':family['graph_mask'],**brief}),flush=True)
    else:
        catalog=json.loads((HERE/'six-label-five-missing-catalog.json').read_text())
        for family in catalog['family']:
            graph_mask=family['graph_mask']
            classification=json.loads((HERE/f'six-label-five-missing-g{graph_mask}-class.json').read_text())
            data=certify(classification,deadline-10)
            write(HERE/f'six-label-five-missing-g{graph_mask}-bound.json',data)
            brief={key:data[key] for key in ('survivor_class_count','certified_survivor_count','method_count','all_classes_covered','cpu_seconds')}
            brief['true_unresolved_count']=len(data['true_unresolved_mask'])
            brief['unexamined_count']=len(data['unexamined_mask'])
            summary['family'][graph_mask]=brief
            print(json.dumps({'graph_mask':graph_mask,**brief}),flush=True)
            if data['true_unresolved_mask']:
                search=candidate_search(classification,data,deadline)
                write(HERE/f'six-label-five-missing-g{graph_mask}-search.json',search)
                if search['best'] and search['best']['margin_9K_minus_5Q3']>0:
                    summary['strict_candidate']=search['best']
                    break
    summary['cpu_seconds']=round(time.process_time()-started,6)
    summary['max_rss_bytes']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    write(HERE/f'six-label-five-missing-{args.phase}-campaign.json',summary)
    print(json.dumps({'phase_cpu_seconds':summary['cpu_seconds'],'max_rss_bytes':summary['max_rss_bytes']}),flush=True)

if __name__=='__main__':
    main()
