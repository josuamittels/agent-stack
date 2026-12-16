from __future__ import annotations

from copy import deepcopy
from pathlib import Path
import re
import sys

from research_common import SKILL, digest, dump, file_hash, inside, load, publish, require

sys.path.insert(0, str(SKILL.parent / 'interrogate/scripts'))
from interrogate import active_questions, validate_dossier

REFINEMENTS = {'quick': 1, 'normal': 2, 'deep': 4}
CRITIQUE_CHECKS = ['question_coverage', 'explanatory_chain', 'counterevidence', 'dossier_fidelity', 'reader_context']
CITATION = re.compile(r'\[\[([^\]\n]+)#(i\d{3,})\]\]')


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def refinement_budget(project):
    brief = load(project / 'brief.json')
    entry = brief.get('constraints', {}).get('argument_refinements')
    require(isinstance(entry, dict) and entry.get('source') in {'request', 'skill_default'}
            and type(entry.get('value')) is int and entry['value'] >= 0, 'Record the argument-refinement budget and its provenance')
    require(entry['source'] == 'request' or entry['value'] == REFINEMENTS[brief['depth']], 'Default refinement budget must match depth; overrides need request provenance')
    return entry['value']


def instruction(name):
    require(re.fullmatch(r'[a-z][a-z0-9-]*', name), 'Invalid skill name')
    for filename in ['SKILL.md.tmpl', 'instructions.md']:
        candidate = SKILL.parent / name / filename
        if candidate.is_file():
            return candidate
    raise ValueError(f'Actual skill instructions are unavailable: {name}')


def stack_version():
    for root in SKILL.parents:
        manifest = root / 'package-manifest.json'
        if manifest.is_file():
            return load(manifest)['stack_version']
        versions = root / 'VERSIONS.md'
        if versions.is_file():
            match = re.search(r'\| Version \| `([^`]+)`', versions.read_text())
            require(match is not None, 'Stack version is unavailable')
            return match[1]
    raise ValueError('Actual stack version is unavailable; supply the verified version in methods-provenance.json')


def add_method(project, skill, use):
    data = load(project / 'methods-provenance.json')
    require(nonempty(use), 'Record the actual operation performed by this skill')
    data.update(status='complete', stack_version=data.get('stack_version') or stack_version())
    entries = data['skills']
    existing = next((row for row in entries if all(row.get(k) == skill[k] for k in ['name', 'version', 'instruction_sha256'])), None)
    if existing is None:
        entries.append({**skill, 'uses': [use]})
    elif use not in existing['uses']:
        existing['uses'].append(use)
    (project / 'methods-provenance.json').write_text(dump(data), encoding='utf-8')
    return data


def record_method(args):
    path = instruction(args.skill)
    content = path.read_text(encoding='utf-8')
    match = re.search(r'^version: ["\']?([^"\'\n]+)', content, re.M)
    require(match is not None, 'Skill version is unavailable')
    data = add_method(args.project.resolve(), {'name': args.skill, 'version': match[1], 'instruction_sha256': digest(content)}, args.use)
    return {'skills': data['skills'], 'stack_version': data['stack_version'], 'outputs': [str(args.project.resolve() / 'methods-provenance.json')]}


def validate_questions(project):
    path = project / 'questions.json'
    data = load(path)
    require(data.get('status') == 'complete' and nonempty(data.get('main_question')) and nonempty(data.get('realm_of_interest')), 'Complete the research question realm before discovery')
    breadth = data.get('breadth_review', {})
    require(isinstance(breadth.get('moves'), list) and breadth['moves'] and all(nonempty(v) for v in breadth['moves'])
            and nonempty(breadth.get('selection_rationale')), 'Record the broadening moves and why questions were selected')
    active = active_questions(path)
    all_ids = {row['question_id'] for row in data['questions']}
    for row in data['questions']:
        require(row.get('role') in {'descriptive', 'contextual', 'explanatory', 'comparative', 'critical'}
                and row.get('priority') in {'core', 'supporting', 'exploratory'}
                and row.get('status') in {'active', 'deferred', 'out_of_scope'} and nonempty(row.get('why_needed')), 'Questions need a role, priority, scope status and reason')
        require(row.get('parent_id') is None or row['parent_id'] in all_ids and row['parent_id'] != row['question_id'], 'Unknown or self-referencing parent question')
        seen = {row['question_id']}
        parent = row.get('parent_id')
        by_id = {q['question_id']: q for q in data['questions']}
        while parent:
            require(parent not in seen, 'Question parent links contain a cycle')
            seen.add(parent)
            parent = by_id[parent].get('parent_id')
    require(any(q['priority'] == 'core' for q in active.values()), 'Keep at least one active core question')
    return active


def dossier_snapshot(project, entries, questions_path):
    require(isinstance(entries, list), 'Interrogation entries must be an array')
    result, seen = [], set()
    for row in entries:
        require(isinstance(row, dict) and nonempty(row.get('source_id')) and row['source_id'] not in seen, 'Dossier source IDs must be unique')
        seen.add(row['source_id'])
        directory = inside(project, row.get('directory'))
        record, items, receipt = validate_dossier(directory, questions_path)
        require(record['source_id'] == row['source_id'], 'Dossier source identity differs from its manifest entry')
        result.append({'source_id': row['source_id'], 'directory': row['directory'], 'title': record['title'],
                       'dossier_sha256': receipt['dossier_sha256'], 'record_sha256': receipt['record_sha256'],
                       'receipt_sha256': file_hash(directory / 'receipt.json'), 'item_ids': list(items), 'skill': receipt['skill']})
    return result


def derived_appraisals(project):
    sources = load(project / 'sources.json')['sources']
    index = load(project / 'interrogations.json')
    snapshots = dossier_snapshot(project, index.get('entries'), project / 'questions.json')
    require({row['source_id'] for row in snapshots} == {s['source_id'] for s in sources}, 'Every included source must undergo Interrogate exactly once for the current questions')
    titles = {s['source_id']: s['title'] for s in sources}
    appraisals = []
    for row in snapshots:
        record, items, receipt = validate_dossier(inside(project, row['directory']), project / 'questions.json')
        require(record['title'] == titles[row['source_id']], 'Dossier title differs from the verified source identity')
        appraisals.append({'source_id': row['source_id'], 'inspection': record['inspection'], 'dossier_directory': row['directory'],
            'dossier_sha256': receipt['dossier_sha256'], 'findings': [
                {'finding_id': iid, 'dossier_item_id': iid, 'text': item['body'], 'locator': item['locator'],
                 'kind': item['kind'], 'basis': item['basis'], 'attribution': item['attribution'], 'question_ids': item['question_ids']}
                for iid, item in items.items()], 'limitations': record['appraisal']['limitations'], 'notes': record['appraisal']})
    return {'schema_version': 1, 'status': 'complete', 'derived_from': snapshots,
            'questions_sha256': file_hash(project / 'questions.json'), 'sources_sha256': file_hash(project / 'sources.json'), 'appraisals': appraisals}


def sync_interrogations(args):
    project = args.project.resolve()
    validate_questions(project)
    from research_project import accept_literature_gate
    accept_literature_gate(project, load(project / 'brief.json'))
    derived = derived_appraisals(project)
    outputs = publish({project / 'appraisals.json': dump(derived)}, args.replace)
    index = load(project / 'interrogations.json')
    index['status'] = 'complete'
    (project / 'interrogations.json').write_text(dump(index), encoding='utf-8')
    for row in derived['derived_from']:
        add_method(project, row['skill'], 'Source dossier preparation')
    return {'source_count': len(derived['appraisals']), 'outputs': outputs}


def validate_interrogations(project):
    require(load(project / 'interrogations.json').get('status') == 'complete', 'Finish source interrogations before synthesis')
    expected = derived_appraisals(project)
    require(load(project / 'appraisals.json') == expected, 'Appraisal cache differs from current source dossiers; run interrogations again')
    return expected['derived_from']


def validate_methods(project):
    data = load(project / 'methods-provenance.json')
    require(data.get('schema_version') == 1 and data.get('status') == 'complete'
            and nonempty(data.get('stack_version')) and data.get('source_url') == 'https://github.com/josuamittels/agent-stack', 'Record actual Agent Stack provenance')
    require(isinstance(data.get('skills'), list) and data['skills'], 'Record skills actually used, with their versions')
    seen = set()
    for row in data['skills']:
        require(isinstance(row, dict) and nonempty(row.get('name')) and re.fullmatch(r'\d+\.\d+\.\d+', row.get('version', ''))
                and re.fullmatch(r'[0-9a-f]{64}', row.get('instruction_sha256', '')) and isinstance(row.get('uses'), list)
                and row['uses'] and all(nonempty(v) for v in row['uses']), 'Skill provenance needs actual version, content hash and uses')
        key = (row['name'], row['version'], row['instruction_sha256'])
        require(key not in seen, 'Duplicate skill provenance entry')
        seen.add(key)
    require('research' in {row['name'] for row in data['skills']}, 'Research provenance is missing')
    index = load(project / 'interrogations.json')
    if index.get('status') == 'complete':
        for entry in index['entries']:
            prepared = load(inside(project, entry['directory']) / 'receipt.json')['skill']
            require((prepared['name'], prepared['version'], prepared['instruction_sha256']) in seen,
                    'Methods provenance omits an Interrogate version used by the source dossiers')
    return data


def methods_note(project):
    data = validate_methods(project)
    labels = ', '.join(f"{row['name']} v{row['version']}" for row in data['skills'])
    return f"This report used [Agent Stack]({data['source_url']}), stack version {data['stack_version']}. The recorded skills were {labels}. Their uses and source-preparation steps are described in this Methods section."


def check_argument(text, snapshots):
    require(nonempty(text) and 'RESEARCH_PENDING' not in text and 'SOURCE_NEEDED' not in text, 'Complete the written argument before recording it')
    allowed = {(row['source_id'], iid) for row in snapshots for iid in row['item_ids']}
    cited = CITATION.findall(text)
    require(cited and all(ref in allowed for ref in cited), 'Argument citations must identify actual dossier items')
    return sorted(set(cited))


def validate_critique(critique, active, final=False):
    require(critique.get('schema_version') == 1 and critique.get('status') == 'complete', 'Complete the argument critique')
    for key in CRITIQUE_CHECKS:
        check = critique.get('checks', {}).get(key, {})
        require(check.get('status') == 'checked' and isinstance(check.get('evidence'), list) and check['evidence']
                and all(nonempty(v) for v in check['evidence']), f'Record actual argument review: {key}')
    require(isinstance(critique.get('gaps'), list), 'Record argument gaps or an empty list after review')
    proposals = set()
    for gap in critique['gaps']:
        require(gap.get('question_id') in active and all(nonempty(gap.get(k)) for k in ['question', 'evidence_needed', 'reason'])
                and gap.get('route') in {'literature', 'web', 'interrogate', 'none'}
                and gap.get('disposition') in {'search', 'reinterrogate', 'answered', 'limited', 'out_of_scope'}, 'Critique gaps need known questions, evidence needs and a discovery/interrogation route')
        proposal = gap.get('proposed_question_id')
        if proposal is not None:
            require(nonempty(proposal) and proposal not in active and proposal not in proposals, 'New critique questions need distinct proposed IDs outside the current realm')
            proposals.add(proposal)
        require(not final or gap['disposition'] in {'answered', 'limited', 'out_of_scope'}, 'Resolve actionable gaps before accepting the final argument')
    require(critique.get('decision') in {'refine', 'accept', 'bounded'} and nonempty(critique.get('rationale')), 'Record the review decision and actual rationale')
    if critique['decision'] == 'accept':
        require(all(g['disposition'] in {'answered', 'out_of_scope'} for g in critique['gaps']), 'An argument with unresolved limits needs a bounded acceptance')


def record_argument(args):
    project = args.project.resolve()
    active = validate_questions(project)
    snapshots = validate_interrogations(project)
    data = load(project / 'iterations.json')
    require(data.get('status') == 'pending' and isinstance(data.get('rounds'), list), 'Preserve an accepted iteration history; reopen it deliberately before extending')
    number = len(data['rounds']) + 1
    budget = refinement_budget(project)
    require(number <= budget + 1, 'Argument refinement exceeds the selected depth budget')
    argument = inside(project, args.argument)
    critique_path = inside(project, args.critique)
    require(argument != critique_path, 'Argument and critique paths must differ')
    require(all(row['argument_path'] != args.argument and row['critique_path'] != args.critique for row in data['rounds']), 'Preserve earlier argument drafts and critiques')
    critique = load(critique_path)
    validate_critique(critique, active, critique.get('decision') != 'refine')
    require(number <= budget or critique['decision'] != 'refine', 'The last permitted round must accept or bound the argument')
    check_argument(argument.read_text(encoding='utf-8'), snapshots)
    qrelative = f'arguments/{number:02d}-questions.json'
    erelative = f'arguments/{number:02d}-evidence.json'
    require(str(argument.resolve()) not in {str((project / qrelative).resolve()), str((project / erelative).resolve())}
            and str(critique_path.resolve()) not in {str((project / qrelative).resolve()), str((project / erelative).resolve())}, 'Snapshot outputs cannot overwrite argument inputs')
    passes = {row['pass_id'] for row in load(project / 'literature-contract.json')['search_passes']}
    require(len(set(args.search_pass)) == len(args.search_pass) and set(args.search_pass) <= passes, 'Unknown or duplicate supplementary search pass in iteration')
    outputs = publish({project / qrelative: (project / 'questions.json').read_text(encoding='utf-8'),
                       project / erelative: dump(snapshots)})
    data['rounds'].append({'number': number, 'argument_path': args.argument, 'argument_sha256': file_hash(argument),
        'critique_path': args.critique, 'critique_sha256': file_hash(critique_path), 'questions_path': qrelative,
        'questions_sha256': file_hash(project / qrelative), 'evidence_path': erelative,
        'evidence_sha256': file_hash(project / erelative), 'search_passes': args.search_pass,
        'decision': critique['decision'], 'rationale': critique['rationale']})
    if critique['decision'] != 'refine':
        data.update(status='complete', final_argument=args.argument)
    (project / 'iterations.json').write_text(dump(data), encoding='utf-8')
    return {'number': number, 'decision': critique['decision'], 'outputs': outputs + [str(project / 'iterations.json')]}


def validate_iterations(project):
    data = load(project / 'iterations.json')
    require(data.get('schema_version') == 1 and data.get('status') == 'complete' and isinstance(data.get('rounds'), list) and data['rounds'], 'Accept a fully written argument after its gap-driven iterations')
    budget = refinement_budget(project)
    require(len(data['rounds']) <= budget + 1, 'Argument history exceeds the depth budget')
    passes = {row['pass_id'] for row in load(project / 'literature-contract.json')['search_passes']}
    for index, row in enumerate(data['rounds'], 1):
        require(row.get('number') == index, 'Argument iteration numbers must be sequential')
        require(isinstance(row.get('search_passes'), list) and len(set(row['search_passes'])) == len(row['search_passes'])
                and set(row['search_passes']) <= passes, 'Argument round refers to an unknown or duplicate search pass')
        for path_key, hash_key in [('argument_path', 'argument_sha256'), ('critique_path', 'critique_sha256'), ('questions_path', 'questions_sha256'), ('evidence_path', 'evidence_sha256')]:
            require(file_hash(inside(project, row.get(path_key))) == row.get(hash_key), 'Earlier argument, critique or evidence snapshot changed')
        questions_path = inside(project, row['questions_path'])
        snapshots = load(inside(project, row['evidence_path']))
        entries = [{'source_id': item['source_id'], 'directory': item['directory']} for item in snapshots]
        require(dossier_snapshot(project, entries, questions_path) == snapshots, 'An argument dossier revision changed after it was consumed')
        check_argument(inside(project, row['argument_path']).read_text(encoding='utf-8'), snapshots)
        critique = load(inside(project, row['critique_path']))
        validate_critique(critique, active_questions(questions_path), index == len(data['rounds']))
        require(row['decision'] == critique['decision'] and row['rationale'] == critique['rationale'], 'Argument decision differs from its actual critique')
        require(index < len(data['rounds']) or row['decision'] in {'accept', 'bounded'}, 'The final argument round must be accepted or bounded')
    final = data['rounds'][-1]
    require(data.get('final_argument') == final['argument_path'] and final['questions_sha256'] == file_hash(project / 'questions.json')
            and load(inside(project, final['evidence_path'])) == validate_interrogations(project), 'Final argument is stale after question or dossier changes')
    return data
