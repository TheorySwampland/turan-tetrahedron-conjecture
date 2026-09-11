"""Assemble disjoint completed review segments without rerunning certificates."""

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def main():
    names = ('sink-six-review-class.json', 'sink-six-review-capped.json',
             'sink-six-review-optimized-capped.json', 'sink-six-review-resume.json')
    raw = {name: (HERE / name).read_bytes() for name in names}
    classification, first_attempt, first, last = [json.loads(raw[name]) for name in names]
    assert first_attempt['exit_code'] == first['exit_code'] == 152
    assert (first_attempt['cpu_limit_seconds'], first['cpu_limit_seconds']) == (95, 60)
    assert last['status'] == 'passed_selected_families'
    assert first_attempt['input_sha256'] == first['input_sha256'] == last['input_sha256']
    for name, expected in last['input_sha256'].items():
        assert sha256((HERE / name).read_bytes()).hexdigest() == expected
    expected_families = {f'6:{k}' for k in range(1, 7)}
    primary = json.loads((HERE / 'sink-six-class.json').read_text())
    bounds = json.loads((HERE / 'sink-six-bound.json').read_text())
    assert set(primary['family']) == set(bounds['family']) == set(classification['family']) == expected_families
    left, right = first['completed_family'], last['family']
    assert set(left) == {'6:1', '6:2'}
    assert set(right) == {'6:3', '6:4', '6:5', '6:6'}
    assert not set(left) & set(right)
    families = left | right
    assert set(families) == expected_families
    methods, matrix_methods = Counter(), Counter(first['matrix_method_count'])
    matrix_methods.update(last['matrix_method_count'])
    remainder_count = first['quadratic_remainder_count'] + last['quadratic_remainder_count']
    for key, family in families.items():
        assert family['classification_exactly_matches'] and family['all_classes_covered']
        assert not family['unresolved_count'] and not family['unexamined_count']
        for field in ('class_count', 'labeled_count'):
            assert family[field] == classification['family'][key][field]
        methods.update(family['method_count'])
    assert dict(methods) == {'convex_transfer': 4893, 'ray': 85185}
    assert remainder_count == sum(int(size) * count for f in families.values()
                                  for size, count in f['direction_support_size_count'].items()) == 474096
    assert sum(f['class_count'] for f in families.values()) == 90078
    assert sum(f['labeled_count'] for f in families.values()) == 7918726
    assert sum(f['nonuniform_direction_class_count'] for f in families.values()) == 13
    matrix_count = first['unique_matrix_count'] + last['unique_matrix_count']
    assert sum(matrix_methods.values()) == matrix_count == 433345
    result = {'status': 'passed', 'scope': 'Every six-label template with a nonempty designated sink set',
              'family': families, 'class_count': 90078, 'labeled_count': 7918726,
              'method_count': dict(methods), 'quadratic_remainder_count': remainder_count,
              'nonuniform_direction_class_count': 13,
              'matrix_record_count_deduplicated_within_segment': matrix_count,
              'matrix_method_count_deduplicated_within_segment': dict(matrix_methods),
              'principal_face_tests': 63 * matrix_methods['principal_face'],
              'all_classifications_match': True, 'all_certificates_pass': True,
              't3_substitution_cases_in_successful_segments': 12,
              't3_four_multisets_in_successful_segments': 29302,
              'input_sha256': last['input_sha256'],
              'review_record_sha256': {name: sha256(data).hexdigest() for name, data in raw.items()},
              'review_source_sha256': sha256((HERE / 'sink-six-review.py').read_bytes()).hexdigest(),
              'assembly_source_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
              'resource': {
                  'feasibility_probe_cpu_seconds': 7.500434,
                  'classification_cpu_seconds': classification['total_cpu_seconds'],
                  'separate_initial_comparison_cpu_seconds': 0.057419,
                  'first_certificate_attempt_cpu_cap_seconds': 95,
                  'first_certificate_attempt_completed_family_cpu_seconds': 94.409964,
                  'optimized_attempt_cpu_cap_seconds': 60,
                  'optimized_attempt_completed_segment_cpu_seconds': first['certificate_cpu_seconds'],
                  'resume_cpu_allocation_seconds': 15,
                  'resume_cpu_seconds': last['certificate_cpu_seconds'],
                  'successful_certificate_segment_cpu_seconds': first['certificate_cpu_seconds'] + last['certificate_cpu_seconds'],
                  'approximate_review_cpu_excluding_probe': classification['total_cpu_seconds'] + 0.057419 + 95 + 60 + last['certificate_cpu_seconds'],
                  'classification_peak_rss_bytes': classification['peak_rss_bytes'],
                  'optimized_completed_segment_observed_rss_bytes': first['peak_rss_bytes'],
                  'resume_peak_rss_bytes': last['peak_rss_bytes'],
                  'whole_run_peak_for_capped_attempts_available': False,
                  'memory_allocation_bytes': 400000000,
                  'native_solves': 0}}
    (HERE / 'sink-six-review.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('family', 'review_record_sha256')}, indent=2))


if __name__ == '__main__':
    main()
