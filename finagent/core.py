import math

def compare(previous, current):
    for row in [previous, current]:
        if not all(math.isfinite(row[k]) for k in ['revenue', 'operating_income']) or row['revenue'] <= 0:
            raise ValueError('Finite values and positive revenue required')
        if not row.get('source'):
            raise ValueError('Every observation needs a source')
    for key in ['company', 'currency', 'unit', 'basis']:
        if previous[key] != current[key]:
            raise ValueError('Incomparable reporting context: ' + key)
    old = previous['operating_income'] / previous['revenue']
    new = current['operating_income'] / current['revenue']
    return {'revenue_growth': current['revenue'] / previous['revenue'] - 1,
            'previous_margin': old, 'current_margin': new, 'margin_change_pp': 100 * (new - old),
            'sources': [previous['source'], current['source']],
            'formula': 'operating_margin = operating_income / revenue'}

def run(data):
    plan = ['retrieve_comparable_periods', 'calculate_changes', 'collect_commentary']
    if data['max_steps'] < len(plan):
        raise ValueError('Insufficient step budget')
    facts = data['facts']
    observations = []
    for period in data['periods']:
        matches = [r for r in facts if r['company'] == data['company'] and r['period'] == period]
        if len(matches) != 1:
            raise ValueError('Expected one unambiguous observation per period')
        observations.append(matches[0])
    if len(observations) != 2:
        raise ValueError('Exactly two ordered periods are required')
    values = compare(*observations)
    return {'dataset': data['dataset'], 'question': data['question'], 'steps': plan, 'calculations': values,
            'disclosed_commentary': [{'source': r['source'], 'text': r.get('commentary', '')} for r in observations],
            'memo': f"Operating margin changed by {values['margin_change_pp']:.2f} percentage points.",
            'unresolved': ['Commentary is supplied disclosure; causal attribution is not established.']}
