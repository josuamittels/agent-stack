import unittest
import literature_policy


class JournalPolicyTests(unittest.TestCase):
    def test_journal_preset_thresholds_are_inclusive(self):
        row = {'article_influence': '2.5', 'influence_percentile': '79.9', 'category': 'CS'}
        self.assertEqual(literature_policy.journal_qualification(
            [{'article_influence': '0.9', 'influence_percentile': '59', 'category': 'CS'}],
            **literature_policy.JOURNAL_PRESETS['lenient'])['status'], 'fail')
        self.assertEqual(literature_policy.journal_qualification(
            [row], **literature_policy.JOURNAL_PRESETS['default'])['status'], 'pass')
        self.assertEqual(literature_policy.journal_qualification(
            [row], **literature_policy.JOURNAL_PRESETS['strict'])['status'], 'fail')

    def test_journal_override_can_use_one_branch(self):
        row = {'article_influence': 'bad', 'influence_percentile': '60', 'category': 'CS'}
        result = literature_policy.journal_qualification([row], influence_percentile=60)
        self.assertEqual(result['status'], 'pass')
        self.assertEqual(result['branch'], ['influence_percentile'])

    def test_missing_journal_score_is_unverified(self):
        row = {'article_influence': '', 'influence_percentile': '', 'category': 'CS'}
        self.assertEqual(literature_policy.journal_qualification(
            [row], **literature_policy.JOURNAL_PRESETS['strict'])['status'], 'unverified')

    def test_or_rule_needs_unknown_branch_before_confirming_failure(self):
        row = {'article_influence': '1', 'influence_percentile': '', 'category': 'CS'}
        result = literature_policy.journal_qualification([row], article_influence=5, influence_percentile=90)
        self.assertEqual(result['status'], 'unverified')

    def test_and_rule_can_fail_on_one_known_below_threshold_metric(self):
        row = {'article_influence': '1', 'influence_percentile': '', 'category': 'CS'}
        result = literature_policy.journal_qualification(
            [row], article_influence=5, influence_percentile=90, combination='and')
        self.assertEqual(result['status'], 'fail')

    def test_journal_category_restriction_is_respected(self):
        rows = [
            {'article_influence': '10', 'influence_percentile': '99', 'category': 'A'},
            {'article_influence': '1', 'influence_percentile': '20', 'category': 'B'},
        ]
        result = literature_policy.journal_qualification(rows, article_influence=5, category='B')
        self.assertEqual(result['status'], 'fail')

    def test_journal_matching_prefers_issn(self):
        rows = [{'journal': 'Example Journal', 'issn_print': '1234-567X', 'issn_online': '', 'category': 'A'}]
        self.assertEqual(literature_policy.journal_rows(rows, title='Different Title', issns=['1234 567x'])['status'], 'matched')


if __name__ == "__main__":
    unittest.main()
