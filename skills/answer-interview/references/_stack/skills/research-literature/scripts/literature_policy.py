"""Literature-owned journal policy and diagnostic mechanics for gate and consumers."""
import math
import re

JOURNAL_PRESETS = {
    'lenient': {'article_influence': 1.0, 'influence_percentile': 60.0},
    'default': {'article_influence': 2.5, 'influence_percentile': 80.0},
    'strict': {'article_influence': 5.0, 'influence_percentile': 90.0},
}


def normalize_issn(value):
    return re.sub(r'[-\s]', '', value or '').upper()


def journal_rows(rows, title='', issns=None):
    """Match a journal by ISSN when supplied, otherwise by normalized title."""
    issns = {normalize_issn(value) for value in (issns or []) if normalize_issn(value)}
    if issns:
        matches = [row for row in rows if issns & {
            normalize_issn(row.get('issn_print', '')), normalize_issn(row.get('issn_online', ''))
        }]
        method = 'issn'
    else:
        key = ' '.join(re.findall(r'\w+', title.casefold()))
        matches = [row for row in rows if ' '.join(re.findall(r'\w+', row.get('journal', '').casefold())) == key]
        method = 'title'
    identities = {(row.get('journal'), normalize_issn(row.get('issn_print', '')),
                   normalize_issn(row.get('issn_online', ''))) for row in matches}
    if not matches:
        return {'status': 'unverified', 'method': method, 'rows': []}
    if len(identities) != 1:
        return {'status': 'unverified', 'method': method, 'rows': matches}
    return {'status': 'matched', 'method': method, 'rows': matches}


def _finite_score(value, maximum=None):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(number) or number < 0 or maximum is not None and number > maximum:
        return None
    return number


def journal_qualification(rows, article_influence=None, influence_percentile=None,
                          category=None, combination='or', disabled=False):
    """Apply inclusive journal thresholds; missing scores remain unverified."""
    if disabled:
        return {'status': 'pass', 'branch': 'filter-disabled', 'matched_rows': []}
    if article_influence is None and influence_percentile is None:
        return {'status': 'unverified', 'branch': None, 'matched_rows': []}
    if combination not in {'or', 'and'}:
        return {'status': 'unverified', 'branch': None, 'matched_rows': [], 'reason': 'invalid-combination-rule'}
    selected = [row for row in rows if category is None or row.get('category') == category]
    if not selected:
        return {'status': 'unverified', 'branch': None, 'matched_rows': [], 'reason': 'no-eligible-category-row'}
    uncertain = False
    for row in selected:
        ai = _finite_score(row.get('article_influence')) if article_influence is not None else None
        percentile = _finite_score(row.get('influence_percentile'), 100) if influence_percentile is not None else None
        active = []
        if article_influence is not None:
            active.append(('article_influence', ai, article_influence))
        if influence_percentile is not None:
            active.append(('influence_percentile', percentile, influence_percentile))
        row_passes = []
        for _, value, threshold in active:
            if value is None:
                row_passes.append(None)
            else:
                row_passes.append(value >= threshold)
        passed = any(value is True for value in row_passes) if combination == 'or' else all(value is True for value in row_passes)
        if passed:
            branches = [name for (name, _, _), value in zip(active, row_passes) if value is True]
            return {'status': 'pass', 'branch': branches, 'matched_rows': [row]}
        row_failed = any(value is False for value in row_passes) if combination == 'and' else all(value is False for value in row_passes)
        uncertain |= not row_failed and any(value is None for value in row_passes)
    if uncertain:
        return {'status': 'unverified', 'branch': None, 'matched_rows': selected, 'reason': 'score-missing-or-invalid'}
    return {'status': 'fail', 'branch': None, 'matched_rows': selected, 'reason': 'below-selected-thresholds'}



PRESETS = {name: (scores['article_influence'], scores['influence_percentile']) for name, scores in JOURNAL_PRESETS.items()}
TARGETS = {'quick': (8, 12), 'normal': (16, 24), 'deep': (32, 64)}
