#!/usr/bin/env python3
"""Exact classification and bounded certificate search for three missing pairs."""
import argparse
from collections import Counter
from functools import cache
from itertools import combinations, permutations
import hashlib
import json
from pathlib import Path
import random
import resource
import time

import six_label_sparse as BASE
from search import Space
from template import inspect

HERE = Path(__file__).resolve().parent
FAMILY = {'triangle': {(0,1),(0,2),(1,2)},
          'star': {(0,1),(0,2),(0,3)},
          'path': {(0,1),(1,2),(2,3)},
          'path_pair': {(0,1),(0,2),(3,4)}}
TRIPLE_INDEX = {e:i for i,e in enumerate(BASE.TRIPLES)}
FORBIDDEN = [sum(1<<TRIPLE_INDEX[e] for e in combinations(q,3)) for q in BASE.QUADS]


def bits(mask):
    while mask:
        bit=mask & -mask
        yield bit
        mask^=bit


@cache
def minimal_covers(clauses):
    """All inclusion-minimal hitting sets, by incremental clause processing."""
    covers={0}
    for clause in clauses:
        expanded=set()
        for cover in covers:
            if cover & clause:
                expanded.add(cover)
            else:
                expanded.update(cover|bit for bit in bits(clause))
        retained=[]
        for cover in sorted(expanded,key=lambda c:(c.bit_count(),c)):
            if not any(old&cover==old for old in retained):
                retained.append(cover)
        covers=set(retained)
    return tuple(sorted(covers))


def classify(kind,cpu_limit):
    started=time.process_time()
    missing=FAMILY[kind]
    pairs=[p for p in combinations(range(6),2) if p not in missing]
    masks=set()
    conflicts_histogram=Counter()
    cover_histogram=Counter()
    for code in range(1<<len(pairs)):
        assert time.process_time()-started<cpu_limit, 'Classification CPU cap reached'
        arcs={(b,a) if code>>i&1 else (a,b) for i,(a,b) in enumerate(pairs)}
        eligible=sum(1<<j for j,e in enumerate(BASE.TRIPLES)
                     if not any(all((a,b) in arcs for b in e if b!=a) for a in e))
        clauses=tuple(q for q in FORBIDDEN if q&eligible==q)
        covers=minimal_covers(clauses)
        conflicts_histogram[len(clauses)]+=1
        cover_histogram[len(covers)]+=1
        repeated={tuple(sorted((a,a,b))) for a,b in arcs}
        repeated_mask=sum(1<<BASE.INDEX[e] for e in repeated)
        for cover in covers:
            assert cover&eligible==cover
            kept=eligible^cover
            assert all(kept&q!=q for q in FORBIDDEN)
            assert all(any(((kept|bit)&q)==q for q in FORBIDDEN) for bit in bits(cover))
            complete=repeated_mask|sum(1<<BASE.INDEX[e] for j,e in enumerate(BASE.TRIPLES) if kept>>j&1)
            assert complete not in masks
            masks.add(complete)
    automorphisms=[p for p in permutations(range(6))
                   if {tuple(sorted((p[a],p[b]))) for a,b in missing}==missing]
    maps=[[BASE.INDEX[tuple(sorted(p[a] for a in e))] for e in BASE.ALPHABET] for p in automorphisms]
    remaining=set(masks)
    representative=[]
    while remaining:
        assert time.process_time()-started<cpu_limit, 'Classification CPU cap reached'
        mask=min(remaining)
        selected=[i for i in range(len(BASE.ALPHABET)) if mask>>i&1]
        orbit={sum(1<<mapping[i] for i in selected) for mapping in maps}
        assert orbit<=remaining
        remaining.difference_update(orbit)
        edges=BASE.edges_of(mask)
        assert BASE.literal_check(edges)
        assert all(not BASE.literal_check(edges|{e}) for e in BASE.TRIPLES if e not in edges)
        representative.append({'mask':mask,'fixed_pattern_orbit_size':len(orbit),
                               'edges':[list(BASE.ALPHABET[i]) for i in selected]})
    assert sum(row['fixed_pattern_orbit_size'] for row in representative)==len(masks)
    return {'kind':kind,'m':6,'missing_pair':sorted(missing),'orientation_count':1<<len(pairs),
            'conflict_count_histogram':dict(sorted(conflicts_histogram.items())),
            'minimal_cover_count_histogram':dict(sorted(cover_histogram.items())),
            'maximal_H_template_count':len(masks),'isomorphism_class_count':len(representative),
            'sorted_labeled_mask_sha256':hashlib.sha256((''.join(str(mask)+'\n' for mask in sorted(masks))).encode()).hexdigest(),
            'pattern_automorphism_count':len(automorphisms),
            'canonical_convention':'minimum 50-position mask under the fixed missing graph automorphism group',
            'maximality_scope':'distinct edges maximal with repeated-edge orientations fixed',
            'all_representatives_literal_checked':True,'representative':representative,
            'cpu_seconds':round(time.process_time()-started,6),
            'max_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


def seek_candidate(classification,bound,cpu_limit,seed=38017):
    started=time.process_time()
    selected=set(bound['unresolved_mask'])|set(bound['unexamined_mask'])
    rows=[row for row in classification['representative'] if row['mask'] in selected]
    rng=random.Random(seed)
    space=Space(6)
    counter=Counter()
    best=None
    evaluated=[]
    for row in rows:
        if time.process_time()-started>=cpu_limit:
            break
        local_best=None
        for trial in range(12):
            if time.process_time()-started>=cpu_limit:
                break
            if trial==0:
                z=[600]*6
            else:
                cuts=sorted([0,3600]+[rng.randrange(3601) for _ in range(5)])
                z=[b-a for a,b in zip(cuts,cuts[1:])]
                rng.shuffle(z)
            z,k=space.optimize_weights(row['mask'],z,counter)
            candidate={'mask':row['mask'],'weights':z,'numerator_K':k,
                       'denominator_Q':sum(z),'strict_gap_integer':9*k-5*sum(z)**3}
            if local_best is None or k>local_best['numerator_K']:
                local_best=candidate
            if best is None or k>best['numerator_K']:
                best={**candidate,'edges':row['edges']}
        if local_best:
            evaluated.append(local_best)
    if best:
        best['direct_check']=inspect({'weights':best['weights'],'edges':best['edges']})
        assert best['direct_check']['valid']
    return {'method':'bounded seeded integer pair-coordinate ascent; no continuous upper bound',
            'seed':seed,'trials_per_class':12,'evaluated_class_count':len(evaluated),
            'target_class_count':len(rows),'counter':dict(counter),'class_best':evaluated,'best':best,
            'cpu_seconds':round(time.process_time()-started,6)}


def write(path,data):
    path.write_text(json.dumps(data,indent=2)+'\n')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cpu-limit',type=float,default=120)
    parser.add_argument('--phase',choices=('classify','certify','all'),default='all')
    args=parser.parse_args()
    started=time.process_time()
    classification={}
    summary={'phase':args.phase,'family':{},'cpu_limit_seconds':args.cpu_limit}
    for kind in FAMILY:
        class_path=HERE/f'six-label-three-missing-{kind}-class.json'
        if args.phase in ('classify','all'):
            classification[kind]=classify(kind,max(.1,args.cpu_limit-(time.process_time()-started)))
            write(class_path,classification[kind])
        else:
            classification[kind]=json.loads(class_path.read_text())
        summary['family'][kind]={'maximal_H_template_count':classification[kind]['maximal_H_template_count'],
                                 'isomorphism_class_count':classification[kind]['isomorphism_class_count']}
        print(json.dumps({'classification':kind,**summary['family'][kind]}),flush=True)
    if args.phase in ('certify','all'):
        bound={}
        for kind in FAMILY:
            remaining=args.cpu_limit-(time.process_time()-started)-15
            bound[kind]=BASE.certify(classification[kind],max(0,remaining))
            write(HERE/f'six-label-three-missing-{kind}-bound.json',bound[kind])
            summary['family'][kind].update({key:bound[kind][key] for key in
                ('method_count','covered_class_count','all_classes_covered','unresolved_mask','unexamined_mask','cpu_seconds')})
            print(json.dumps({'certificate':kind,**summary['family'][kind]}),flush=True)
        for kind in FAMILY:
            if not bound[kind]['all_classes_covered']:
                remaining=max(0,args.cpu_limit-(time.process_time()-started)-.5)
                search=seek_candidate(classification[kind],bound[kind],remaining)
                write(HERE/f'six-label-three-missing-{kind}-search.json',search)
                summary['family'][kind]['search_evaluated_class_count']=search['evaluated_class_count']
                summary['family'][kind]['search_best']=search['best']
    summary['cpu_seconds']=round(time.process_time()-started,6)
    summary['max_rss_bytes']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    write(HERE/'six-label-three-missing-campaign.json',summary)
    print(json.dumps({'total_cpu_seconds':summary['cpu_seconds'],'max_rss_bytes':summary['max_rss_bytes']}),flush=True)

if __name__=='__main__':
    main()
