from argparse import Namespace
from contextlib import redirect_stdout
import io
from pathlib import Path
import tempfile
import unittest

import research
from research_common import dump, load, file_hash
from research_pipeline import (validate_interrogations, validate_iterations, validate_questions,
                               record_argument, record_method, methods_note, refinement_budget, sync_interrogations, CRITIQUE_CHECKS)
from pipeline_fixture import prepare_questions, prepare_dossiers, prepare_argument, make_dossier
from test_source_gate import refresh_project_gate, verified_fixture
from interrogate import validate_dossier, check_content
from literature_gate import verification


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='research-pipeline-test-')
        self.addCleanup(self.temp.cleanup)
        self.project = Path(self.temp.name) / 'project'
        with redirect_stdout(io.StringIO()):
            self.assertEqual(research.main(['init', '--project', str(self.project), '--topic', 'Pipeline fixture']), 0)
        prepare_questions(self.project)
        source = {'source_id': 'fixture-source', 'title': 'Pipeline Fixture', 'publication_type': 'book',
                  'authors': ['Fixture Author'], 'year': 2020,
                  'provenance': [{'provider': 'fixture', 'record_url': 'https://example.test/fixture-source'}]}
        self.save('sources.json', {'schema_version': 1, 'search_receipt': {'status': 'complete', 'requested_inputs': []}, 'sources': [source, {**source, 'source_id': 'other-fixture', 'title': 'Other Pipeline Fixture'}]})
        refresh_project_gate(self.project)
        prepare_dossiers(self.project)
        self.directory = self.project / 'interrogations/source-001/v001'

    def save(self, name, value):
        (self.project / name).write_text(dump(value))

    def test_only_dossier_derived_appraisals_can_support_synthesis(self):
        validate_interrogations(self.project)
        data = load(self.project / 'appraisals.json')
        data['appraisals'][0]['findings'][0]['text'] = 'An unsupported replacement'
        self.save('appraisals.json', data)
        with self.assertRaisesRegex(Exception, 'cache differs'):
            validate_interrogations(self.project)

    def test_dossier_and_material_mutations_invalidate_receipts(self):
        capture = self.directory / 'capture.txt'
        original = capture.read_bytes()
        capture.write_text('Changed material')
        with self.assertRaisesRegex(ValueError, 'material changed'):
            validate_dossier(self.directory, self.project / 'questions.json')
        capture.write_bytes(original)
        with (self.directory / 'dossier.md').open('a') as stream:
            stream.write('\nChanged appraisal\n')
        with self.assertRaisesRegex(ValueError, 'receipt is missing or stale'):
            validate_dossier(self.directory, self.project / 'questions.json')

    def test_new_questions_need_dossier_coverage_rechecking(self):
        questions = load(self.project / 'questions.json')
        questions['questions'][0]['text'] = 'Changed contextual question'
        self.save('questions.json', questions)
        with self.assertRaisesRegex(ValueError, 'receipt is missing or stale'):
            validate_interrogations(self.project)

    def test_items_need_original_locators_and_metadata_cannot_supply_findings(self):
        record = load(self.directory / 'record.json')
        record['items'][0]['locator'] = 'A locator absent from the source item'
        (self.directory / 'record.json').write_text(dump(record))
        with self.assertRaisesRegex(ValueError, 'source/locator citation'):
            check_content(self.directory, self.project / 'questions.json')
        record['items'][0]['locator'] = 'fixture abstract'
        record['inspection'] = 'metadata'
        (self.directory / 'record.json').write_text(dump(record))
        with self.assertRaisesRegex(ValueError, 'Metadata-only'):
            check_content(self.directory, self.project / 'questions.json')

    def test_written_argument_history_is_preserved_and_checked(self):
        prepare_argument(self.project, decision='refine')
        prepare_argument(self.project, number=2)
        validate_iterations(self.project)
        with (self.project / 'arguments/01.md').open('a') as stream:
            stream.write('\nChanged after acceptance\n')
        with self.assertRaisesRegex(Exception, 'snapshot changed'):
            validate_iterations(self.project)

    def test_unknown_dossier_item_cannot_enter_an_argument_snapshot(self):
        (self.project / 'arguments').mkdir()
        (self.project / 'arguments/01.md').write_text('A fabricated item [[fixture-source#i999]].')
        critique = {'schema_version': 1, 'status': 'complete', 'checks': {key: {'status': 'checked', 'evidence': ['Fixture only']} for key in CRITIQUE_CHECKS},
                    'gaps': [], 'decision': 'accept', 'rationale': 'Fixture only'}
        self.save('arguments/01-review.json', critique)
        with self.assertRaisesRegex(Exception, 'actual dossier items'):
            record_argument(Namespace(project=self.project, argument='arguments/01.md', critique='arguments/01-review.json', search_pass=[]))
        self.assertFalse((self.project / 'arguments/01-questions.json').exists())

    def test_quick_refinement_budget_is_distinct_from_report_repairs(self):
        brief = load(self.project / 'brief.json')
        brief['depth'] = 'quick'
        brief['constraints']['argument_refinements'] = {'value': 1, 'source': 'skill_default'}
        self.save('brief.json', brief)
        prepare_argument(self.project, decision='refine')
        prepare_argument(self.project, number=2)
        data = load(self.project / 'iterations.json')
        data.update(status='pending', final_argument=None)
        self.save('iterations.json', data)
        with self.assertRaisesRegex(Exception, 'depth budget'):
            prepare_argument(self.project, number=3)

    def test_new_question_cycle_preserves_old_dossier_and_question_snapshots(self):
        gap = {'question_id': 'q1', 'proposed_question_id': 'q2', 'question': 'Which context is missing?',
               'evidence_needed': 'Fixture context', 'route': 'interrogate', 'disposition': 'reinterrogate', 'reason': 'Fixture gap'}
        prepare_argument(self.project, decision='refine', gaps=[gap])
        old_hash = file_hash(self.directory / 'dossier.md')
        questions = load(self.project / 'questions.json')
        questions['questions'].append({**questions['questions'][0], 'question_id': 'q2', 'text': 'Which context is missing?',
                                       'parent_id': 'q1', 'role': 'contextual', 'priority': 'supporting'})
        self.save('questions.json', questions)
        index = load(self.project / 'interrogations.json')
        sources = {row['source_id']: row for row in load(self.project / 'sources.json')['sources']}
        for entry in index['entries']:
            entry['directory'] = entry['directory'].replace('/v001', '/v002')
            make_dossier(self.project / entry['directory'], sources[entry['source_id']], self.project / 'questions.json')
        self.save('interrogations.json', index)
        sync_interrogations(Namespace(project=self.project, replace=True))
        prepare_argument(self.project, number=2)
        validate_iterations(self.project)
        self.assertEqual(file_hash(self.directory / 'dossier.md'), old_hash)
        self.assertEqual(len(load(self.project / 'arguments/01-questions.json')['questions']), 1)
        self.assertEqual(len(load(self.project / 'arguments/02-questions.json')['questions']), 2)

    def test_explicit_refinement_override_preserves_request_provenance(self):
        brief = load(self.project / 'brief.json')
        brief['constraints']['argument_refinements'] = {'value': 5, 'source': 'request'}
        self.save('brief.json', brief)
        self.assertEqual(refinement_budget(self.project), 5)
        brief['constraints']['argument_refinements']['source'] = 'skill_default'
        self.save('brief.json', brief)
        with self.assertRaisesRegex(Exception, 'overrides need request provenance'):
            refinement_budget(self.project)

    def test_methods_versions_are_read_from_actual_instructions(self):
        result = record_method(Namespace(project=self.project, skill='write', use='Fixture contract inspection'))
        entry = next(row for row in result['skills'] if row['name'] == 'write')
        self.assertEqual(entry['instruction_sha256'], file_hash(Path(__file__).resolve().parents[2] / 'write/SKILL.md.tmpl'))
        self.assertIn('write v' + entry['version'], methods_note(self.project))
        self.assertIn('https://github.com/josuamittels/agent-stack', methods_note(self.project))

    def test_question_parent_cycles_are_rejected(self):
        questions = load(self.project / 'questions.json')
        second = {**questions['questions'][0], 'question_id': 'q2', 'parent_id': 'q1'}
        questions['questions'][0]['parent_id'] = 'q2'
        questions['questions'].append(second)
        self.save('questions.json', questions)
        with self.assertRaisesRegex(Exception, 'cycle'):
            validate_questions(self.project)

    def test_non_journal_primary_identity_never_bypasses_journal_verification(self):
        source = verified_fixture({'source_id': 'primary', 'title': 'Original institutional record', 'publication_type': 'report'})
        source['verification'] = {'status': 'primary_record_confirmed', 'primary_record': {
            'publisher_or_archive': 'Fixture institution', 'record_url': source['provenance'][0]['record_url'],
            'retrieved_at': '2026-12-12', 'version_or_date': 'Fixture version', 'metadata': {'title': source['title']},
            'identity_basis': 'Fixture metadata match', 'authority_for_question': 'Fixture original publisher',
            'authenticity_checks': ['Fixture institutional record checked'], 'limitations': ['Fixture only']}}
        self.assertTrue(verification(source)[0])
        source['publication_type'] = 'journal_article'
        self.assertFalse(verification(source)[0])
        source['publication_type'] = 'webpage'
        source['csl'] = {'type': 'article-journal'}
        self.assertFalse(verification(source)[0])
