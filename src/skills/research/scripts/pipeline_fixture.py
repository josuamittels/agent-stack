from argparse import Namespace
from contextlib import redirect_stdout
import io
from pathlib import Path
import shutil

from research_common import dump, file_hash, load
from research_pipeline import sync_interrogations, record_argument, CRITIQUE_CHECKS
from interrogate import main as interrogate_main


def prepare_questions(project):
    value = {'schema_version': 1, 'status': 'complete', 'main_question': 'What does this helper preserve?',
             'realm_of_interest': 'Offline fixture contracts only', 'breadth_review': {'moves': ['Change the comparison scale'], 'selection_rationale': 'Fixture coverage only'},
             'questions': [{'question_id': 'q1', 'text': 'What is preserved?', 'parent_id': None, 'role': 'descriptive', 'priority': 'core', 'why_needed': 'Fixture contract', 'status': 'active'}]}
    (project / 'questions.json').write_text(dump(value))


def make_dossier(directory, source, questions_path, inspection='abstract'):
    directory.mkdir(parents=True, exist_ok=True)
    capture = directory / 'capture.txt'
    capture.write_text('Helper source material only. This is not a real research finding.')
    qids = [q['question_id'] for q in load(questions_path)['questions'] if q.get('status') not in {'deferred', 'out_of_scope'}]
    record = {'schema_version': 1, 'status': 'limited', 'source_id': source['source_id'], 'title': source['title'],
              'source_url': source.get('article_url') or source['provenance'][0]['record_url'], 'retrieved_at': '2026-12-12',
              'version_label': 'Fixture material', 'inspection': inspection, 'inspected_ranges': ['fixture abstract'],
              'material': {'path': str(capture), 'sha256': file_hash(capture)},
              'items': [{'item_id': 'i001', 'locator': 'fixture abstract', 'attribution': 'Fixture source', 'kind': 'observation', 'basis': 'direct', 'question_ids': qids}],
              'coverage': [{'question_id': qid, 'status': 'addressed', 'item_ids': ['i001'], 'reason': 'Fixture item only'} for qid in qids],
              'appraisal': {'purpose': 'Fixture only', 'basis': 'Fixture only', 'scope': 'Fixture only', 'interests': 'Fixture only',
                            'independence': 'No real source corroboration', 'reliable_for': ['Mechanical helper fixture'], 'limitations': ['Test only']},
              'follow_up_questions': [], 'corrections': []}
    (directory / 'record.json').write_text(dump(record))
    (directory / 'dossier.md').write_text(f"# Source dossier: {source['title']}\n\n## Source and inspection\n\n{source['source_id']} {record['source_url']}\n\n## Relevant evidence\n\n### i001 {{#i001}}\n\nFixture finding from {source['source_id']}, fixture abstract.\n\n## Question coverage\n\nFixture question coverage only.\n\n## Critical appraisal and limits\n\nTest data only.\n\n## Follow-up questions\n\nNo actual research was performed.\n")
    with redirect_stdout(io.StringIO()):
        code = interrogate_main(['seal', '--directory', str(directory), '--questions', str(questions_path), '--replace'])
    if code:
        raise AssertionError('Fixture dossier sealing failed')
    return record


def prepare_dossiers(project):
    entries = []
    for number, source in enumerate(load(project / 'sources.json')['sources'], 1):
        relative = f'interrogations/source-{number:03d}/v001'
        make_dossier(project / relative, source, project / 'questions.json')
        entries.append({'source_id': source['source_id'], 'directory': relative})
    (project / 'interrogations.json').write_text(dump({'schema_version': 1, 'status': 'complete', 'entries': entries}))
    sync_interrogations(Namespace(project=project, replace=True))


def prepare_argument(project, number=1, decision='accept', gaps=None):
    argument = f'arguments/{number:02d}.md'
    critique = f'arguments/{number:02d}-review.json'
    (project / 'arguments').mkdir(exist_ok=True)
    sid = load(project / 'sources.json')['sources'][0]['source_id']
    (project / argument).write_text(f'# Argument fixture\n\nThe helper preserves a concrete fixture finding [[{sid}#i001]]. This is a conversion fixture, not research.\n')
    (project / critique).write_text(dump({'schema_version': 1, 'status': 'complete',
        'checks': {key: {'status': 'checked', 'evidence': ['Mechanical fixture only']} for key in CRITIQUE_CHECKS},
        'gaps': gaps or [], 'decision': decision, 'rationale': 'Fixture contract only'}))
    return record_argument(Namespace(project=project, argument=argument, critique=critique, search_pass=[]))


def reset_arguments(project):
    if (project / 'arguments').exists():
        shutil.rmtree(project / 'arguments')
    (project / 'iterations.json').write_text(dump({'schema_version': 1, 'status': 'pending', 'rounds': [], 'final_argument': None}))
