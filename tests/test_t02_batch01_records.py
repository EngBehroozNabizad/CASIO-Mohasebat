import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'docs' / 'question-archive' / 'T02_BATCH_01_EXTRACTED.json'

class TestT02Batch01Records(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.payload = json.loads(DATA.read_text(encoding='utf-8'))
        cls.records = cls.payload['records']

    def test_batch_counts_and_unique_ids(self):
        self.assertEqual(len(self.records), 10)
        ids = [r['question_id'] for r in self.records]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(self.payload['batch_summary']['records_candidate_for_T02'], 9)
        self.assertEqual(self.payload['batch_summary']['not_T02_or_misclassified'], 1)

    def test_required_fields(self):
        fields = ('exam','question_no','source_pdf','source_pdf_sha256','source_page_pdf_1based','stem_transcription','geometry','material_section','supports_releases','loads','units','answer_key','t02_fit','ambiguities')
        for r in self.records:
            for field in fields:
                self.assertIn(field, r, (r['question_id'], field))
                self.assertIsNotNone(r[field], (r['question_id'], field))

    def test_q36_is_reclassified_to_f06_t17(self):
        q = next(r for r in self.records if r['question_id']=='T02-1398-Mehr-Q36')
        self.assertIn('F06_T17', q['t02_fit'])
        self.assertEqual(q['answer_key']['option'], 2)
        self.assertIn('نمی‌توان استفاده نمود', q['stem_transcription'])
        self.assertIn('320 mm', q['answer_key']['check'])
        self.assertEqual(len(q['ambiguities']), 0)

    def test_q4_answer_key_left_right_base_moments(self):
        q = next(r for r in self.records if r['question_id']=='T02-1399-Mehr-Q4')
        self.assertEqual(q['answer_key']['option'], 2)
        self.assertEqual(q['answer_key']['left_base_moment'], '4PL/3')
        self.assertEqual(q['answer_key']['right_base_moment'], '5PL/3')
        self.assertIn('swapped', q['answer_key']['source_correction'])

    def test_q17_answer_key_arithmetic(self):
        q = next(r for r in self.records if r['question_id']=='T02-1399-Mehr-Q17')['answer_key']
        L, qL, qD = 8.0, 36.0, 4.0
        v1 = (1.6*qL)*L/16 - 3*(1.2*qD)*L/8
        v2 = 7*(1.6*qL)*L/16 + 3*(1.2*qD)*L/8
        self.assertAlmostEqual(v1, q['case_live_right_kN'])
        self.assertAlmostEqual(v2, q['case_live_left_kN'])
        self.assertAlmostEqual(v2/v1, q['ratio_case2_to_case1'])
        self.assertIn('unverified', q['direction_mapping'])

    def test_q11_answer_key_arithmetic(self):
        q = next(r for r in self.records if r['question_id']=='T02-1400-Mordad-Q11')['answer_key']
        k = 6*35000/6**3
        drift = 0.64*(6.6+4.8)/k
        allowable = 0.0025*6
        self.assertAlmostEqual(k, q['lateral_stiffness_kN_per_m'], places=2)
        self.assertAlmostEqual(drift, q['calculated_drift_m'], places=4)
        self.assertAlmostEqual(100*drift/allowable, q['ratio_percent'], delta=0.1)

    def test_symbolic_answer_expressions(self):
        expected = {'T02-1398-Mehr-Q2':'M_max = (5/9) P h','T02-1398-Mehr-Q6':'M_A = P L / 7','T02-1399-Mehr-Q5':'Delta = P L^3 / (7 E I)','T02-1399-Mehr-Q6':'Delta_D = P L^3 / (5 E I)','T02-1400-Mordad-Q4':'Delta_B = P h^3 / (20 E I)'}
        for qid, expression in expected.items():
            q = next(r for r in self.records if r['question_id']==qid)
            self.assertEqual(q['answer_key']['expression'], expression)

if __name__ == '__main__':
    unittest.main(verbosity=2)
