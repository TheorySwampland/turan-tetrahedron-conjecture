#!/usr/bin/env python3
"""Bounded exact campaign for all four-edge missing graphs on six labels."""
import argparse
import gc
from functools import lru_cache
from itertools import combinations, permutations
import hashlib
import json
from pathlib import Path
import resource
import time

import six_label_sparse as BASE
import six_label_three_missing as PREVIOUS

HERE = Path(__file__).resolve().parent
FAMILY = {
    'path5': {(0,1),(1,2),(2,3),(3,4)},
    'star4': {(0,1),(0,2),(0,3),(0,4)},
    'fork': {(0,1),(0,2),(0,3),(3,4)},
    'cycle4': {(0,1),(0,3),(1,2),(2,3)},
    'paw': {(0,1),(0,2),(1,2),(2,3)},
    'triangle_pair': {(0,1),(0,2),(1,2),(3,4)},
    'star_pair': {(0,1),(0,2),(0,3),(4,5)},
    'path_pair': {(0,1),(1,2),(2,3),(4,5)},
    'two_path': {(0,1),(0,2),(3,4),(3,5)},
}
# The reviewed generic classification routine consults this module-global table;
# replacing it in this process does not modify its frozen source or artifacts.
PREVIOUS.FAMILY = FAMILY
# Bound the memoized matrix working set independently of output size.
BASE.quadratic_certificate = lru_cache(maxsize=30000)(BASE.quadratic_certificate.__wrapped__)


def graph_list_check():
    pairs=list(combinations(range(6),2))
    index={p:i for i,p in enumerate(pairs)}
    complete={sum(1<<index[p] for p in edges) for edges in combinations(pairs,4)}
    covered=set()
    result={}
    for kind,edges in FAMILY.items():
        orbit={sum(1<<index[tuple(sorted((p[a],p[b])))] for a,b in edges)
               for p in permutations(range(6))}
        assert not covered&orbit
        covered|=orbit
        result[kind]={'missing_pair':sorted(edges),'labeled_graph_count':len(orbit),
                      'automorphism_count':720//len(orbit)}
    assert covered==complete and len(covered)==1365
    return {'unlabeled_four_edge_graph_count':len(FAMILY),'labeled_four_edge_graph_count':len(covered),
            'all_graphs_covered':True,'family':result}


def write(path,data):
    with path.open('w') as stream:
        json.dump(data,stream,indent=2)
        stream.write('\n')


def coverage_manifest():
    result={'scope':'all nine four-edge missing graphs on six labels, arbitrary nonnegative real weights',
            'family':{},'all_classes_covered':True,'covered_class_count':0,'classified_class_count':0}
    for kind in FAMILY:
        classification=json.loads((HERE/f'six-label-four-missing-{kind}-class.json').read_text())
        expected={item['mask'] for item in classification['representative']}
        del classification
        union=set()
        sources=[]
        for suffix in ('bound','resume-bound'):
            path=HERE/f'six-label-four-missing-{kind}-{suffix}.json'
            if not path.exists():
                continue
            digest=hashlib.sha256()
            with path.open('rb') as stream:
                for block in iter(lambda:stream.read(1048576),b''):
                    digest.update(block)
            with path.open() as stream:
                bound=json.load(stream)
            masks=set(map(int,bound['certificate_by_mask']))
            assert masks<=expected and not masks&union
            union|=masks
            sources.append({'file':path.name,'sha256':digest.hexdigest(),
                            'certified_class_count':len(masks)})
            del bound
        remaining=sorted(expected-union)
        result['family'][kind]={'classification_file':f'six-label-four-missing-{kind}-class.json',
                                'classified_class_count':len(expected),'covered_class_count':len(union),
                                'remaining_mask':remaining,'certificate_source':sources}
        result['classified_class_count']+=len(expected)
        result['covered_class_count']+=len(union)
        result['all_classes_covered'] &= not remaining
    write(HERE/'six-label-four-missing-coverage.json',result)
    return result


def resume(cpu_limit):
    started=time.process_time()
    summary={'phase':'resume','cpu_limit_seconds':cpu_limit,
             'scope':'only previously unexamined masks; initial records retained unchanged','family':{}}
    todo=[]
    for kind in FAMILY:
        prior_path=HERE/f'six-label-four-missing-{kind}-bound.json'
        payload=prior_path.read_bytes()
        prior=json.loads(payload)
        assert not prior['unresolved_mask'], 'Actual unresolved rays require candidate work before this continuation'
        if prior['unexamined_mask']:
            todo.append((len(prior['unexamined_mask']),kind,prior['unexamined_mask'],hashlib.sha256(payload).hexdigest()))
    for count,kind,selected,prior_hash in sorted(todo):
        output=HERE/f'six-label-four-missing-{kind}-resume-bound.json'
        if output.exists():
            previous=json.loads(output.read_text())
            assert set(previous['selected_mask'])==set(selected)
            assert previous['all_classes_covered'], 'A further partial continuation needs a new explicit checkpoint'
            continue
        classification=json.loads((HERE/f'six-label-four-missing-{kind}-class.json').read_text())
        selected_set=set(selected)
        restricted={'kind':kind,'representative':[item for item in classification['representative'] if item['mask'] in selected_set]}
        assert len(restricted['representative'])==count
        BASE.quadratic_certificate.cache_clear()
        remaining=cpu_limit-(time.process_time()-started)
        result=BASE.certify(restricted,max(0,remaining-15))
        result.update({'selection_scope':'only the initial bound record unexamined masks',
                       'selected_mask':selected,'selected_class_count':count,
                       'full_classification_class_count':len(classification['representative']),
                       'prior_bound_file':f'six-label-four-missing-{kind}-bound.json',
                       'prior_bound_sha256':prior_hash})
        BASE.quadratic_certificate.cache_clear()
        write(output,result)
        summary['family'][kind]={key:result[key] for key in ('covered_class_count','all_classes_covered',
            'method_count','unresolved_mask','unexamined_mask','cpu_seconds','max_rss_bytes')}
        print(json.dumps({'resume_certificate':kind,'covered_class_count':result['covered_class_count'],
                          'selected_class_count':count,'unresolved_count':len(result['unresolved_mask']),
                          'unexamined_count':len(result['unexamined_mask']),'cpu_seconds':result['cpu_seconds']}),flush=True)
        if not result['all_classes_covered']:
            remaining=max(0,cpu_limit-(time.process_time()-started)-1)
            search=PREVIOUS.seek_candidate(restricted,result,min(remaining,10),seed=48317)
            write(HERE/f'six-label-four-missing-{kind}-resume-search.json',search)
            summary['family'][kind]['search_evaluated_class_count']=search['evaluated_class_count']
            summary['family'][kind]['search_best']=search['best']
        del classification,restricted,result
        gc.collect()
        coverage_manifest()
    summary['cpu_seconds']=round(time.process_time()-started,6)
    summary['max_rss_bytes']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    summary['coverage']=coverage_manifest()
    write(HERE/'six-label-four-missing-resume-campaign.json',summary)
    print(json.dumps({'resume_cpu_seconds':summary['cpu_seconds'],'max_rss_bytes':summary['max_rss_bytes'],
                      'covered_class_count':summary['coverage']['covered_class_count'],
                      'all_classes_covered':summary['coverage']['all_classes_covered']}),flush=True)


def main():
    global HERE
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--phase',choices=('classify','certify','resume','reconcile'),required=True)
    parser.add_argument('--cpu-limit',type=float,default=240,help='CPU limit for the selected phase')
    parser.add_argument('--output-directory',type=Path,default=HERE,help='Use a fresh directory when regenerating immutable search checkpoints')
    args=parser.parse_args()
    HERE=args.output_directory.resolve()
    HERE.mkdir(parents=True,exist_ok=True)
    if args.phase=='reconcile':
        started=time.process_time()
        path=HERE/'six-label-four-missing-coverage.json'
        previous_hash=hashlib.sha256(path.read_bytes()).hexdigest()
        result=coverage_manifest()
        audit={'phase':'reconcile','all_classes_covered':result['all_classes_covered'],
               'covered_class_count':result['covered_class_count'],
               'coverage_byte_unchanged':previous_hash==hashlib.sha256(path.read_bytes()).hexdigest(),
               'cpu_seconds':round(time.process_time()-started,6),
               'max_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
               'historical_resume_max_rss_bytes':888487936,
               'historical_producer_snapshot':'six-label-four-missing-producer-snapshot.py'}
        assert audit['coverage_byte_unchanged']
        assert audit['max_rss_bytes']<=600000000
        write(HERE/'six-label-four-missing-reconciliation.json',audit)
        print(json.dumps(audit),flush=True)
        return
    if args.phase=='resume':
        resume(args.cpu_limit)
        return
    started=time.process_time()
    summary={'phase':args.phase,'cpu_limit_seconds':args.cpu_limit,'family':{}}
    if args.phase=='classify':
        summary['graph_list']=graph_list_check()
        for kind in FAMILY:
            remaining=args.cpu_limit-(time.process_time()-started)
            result=PREVIOUS.classify(kind,remaining)
            write(HERE/f'six-label-four-missing-{kind}-class.json',result)
            summary['family'][kind]={key:result[key] for key in
                ('orientation_count','maximal_H_template_count','isomorphism_class_count',
                 'pattern_automorphism_count','cpu_seconds','max_rss_bytes')}
            print(json.dumps({'classification':kind,**summary['family'][kind]}),flush=True)
    else:
        classes={kind:json.loads((HERE/f'six-label-four-missing-{kind}-class.json').read_text()) for kind in FAMILY}
        order=sorted(FAMILY,key=lambda kind:classes[kind]['isomorphism_class_count'])
        summary['family_order']=order
        for number,kind in enumerate(order):
            # Explicitly release earlier families' exact quadratic cache.
            BASE.quadratic_certificate.cache_clear()
            remaining=args.cpu_limit-(time.process_time()-started)
            reserve=15 if remaining>15 else remaining
            result=BASE.certify(classes[kind],max(0,remaining-reserve))
            BASE.quadratic_certificate.cache_clear()
            write(HERE/f'six-label-four-missing-{kind}-bound.json',result)
            summary['family'][kind]={key:result[key] for key in
                ('method_count','covered_class_count','all_classes_covered','unresolved_mask',
                 'unexamined_mask','cpu_seconds','max_rss_bytes')}
            print(json.dumps({'certificate':kind,'covered_class_count':result['covered_class_count'],
                              'unresolved_count':len(result['unresolved_mask']),
                              'unexamined_count':len(result['unexamined_mask']),
                              'cpu_seconds':result['cpu_seconds']}),flush=True)
            if not result['all_classes_covered']:
                remaining=max(0,args.cpu_limit-(time.process_time()-started)-1)
                search=PREVIOUS.seek_candidate(classes[kind],result,min(remaining,10),seed=48107+number)
                write(HERE/f'six-label-four-missing-{kind}-search.json',search)
                summary['family'][kind]['search_evaluated_class_count']=search['evaluated_class_count']
                summary['family'][kind]['search_target_class_count']=search['target_class_count']
                summary['family'][kind]['search_best']=search['best']
                print(json.dumps({'candidate_search':kind,'evaluated':search['evaluated_class_count'],
                                  'target':search['target_class_count'],'best':search['best']}),flush=True)
                if search['best'] and search['best']['strict_gap_integer']>0:
                    summary['strict_counterexample_family']=kind
                    break
            del result
    summary['cpu_seconds']=round(time.process_time()-started,6)
    summary['max_rss_bytes']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    write(HERE/f'six-label-four-missing-{args.phase}-campaign.json',summary)
    print(json.dumps({'phase_cpu_seconds':summary['cpu_seconds'],'max_rss_bytes':summary['max_rss_bytes']}),flush=True)

if __name__=='__main__':
    main()
