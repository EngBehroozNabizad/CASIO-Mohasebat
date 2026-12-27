import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / 'docs' / 'question-archive' / 'T02_TYPE_RECLASSIFICATION_2026-12-28.json'
INDEX = ROOT / 'docs' / 'question-archive' / 'T02_QUESTION_BANK_55_INDEX.csv'
BATCH1 = ROOT / 'docs' / 'question-archive' / 'T02_BATCH_01_EXTRACTED.json'
M98 = ROOT / 'docs' / 'question-archive' / 'QUESTION_MATRIX_1398_MEHR.md'
M99 = ROOT / 'docs' / 'question-archive' / 'QUESTION_MATRIX_1399_MEHR.md'
S99 = ROOT / 'docs' / 'question-archive' / 'SOLUTION_MAPPING_1399_MEHR_DRAFT.md'
S98 = ROOT / 'docs' / 'question-archive' / 'SOLUTION_INDEX_1398_MEHR_DRAFT.md'
M03 = ROOT / 'docs' / 'question-archive' / 'QUESTION_MATRIX_1403_MORDAD.md'
M05 = ROOT / 'docs' / 'question-archive' / 'QUESTION_MATRIX_1405_ABAN.md'
M01S = ROOT / 'docs' / 'question-archive' / 'QUESTION_MATRIX_1401_SHAHRIVAR.md'

class TestT02TypeReclassification(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = json.loads(AUDIT.read_text(encoding='utf-8'))
        with INDEX.open(encoding='utf-8', newline='') as f:
            cls.rows = list(csv.DictReader(f))
        cls.ids = {r['question_id'] for r in cls.rows}
        cls.batch = json.loads(BATCH1.read_text(encoding='utf-8'))
        cls.q36 = next(r for r in cls.batch['records'] if r['question_id']=='T02-1398-Mehr-Q36')

    def test_corrected_index_has_55_unique_f01_t02_rows(self):
        self.assertEqual(len(self.rows), 55)
        self.assertEqual(len(self.ids), 55)
        self.assertNotIn('T02-1398-Mehr-Q36', self.ids)
        self.assertIn('T02-1399-Mehr-Q6', self.ids)
        for r in self.rows:
            self.assertEqual(r['family'], 'F01')
            self.assertEqual(r['algorithm_type'], 'T02')

    def test_q36_is_f06_t17_and_answer_key_is_consistent(self):
        self.assertIn('F06_T17', self.q36['t02_fit'])
        self.assertEqual(self.q36['answer_key']['option'], 2)
        self.assertIn('نمی‌توان استفاده نمود', self.q36['stem_transcription'])
        self.assertIn('320 mm', self.q36['answer_key']['check'])
        self.assertIn('| 36 | کنترل حداقل ابعاد هندسی مقطع ستون بتن‌آرمه', M98.read_text(encoding='utf-8'))
        self.assertIn('| F06 | T17 |', M98.read_text(encoding='utf-8'))

    def test_q6_1399_is_t02_in_matrix_and_solution_map(self):
        self.assertIn('| 6 | 6 | جابه‌جایی نقطه D در قاب نامعین', M99.read_text(encoding='utf-8'))
        self.assertIn('| F01 | T02 |', M99.read_text(encoding='utf-8'))
        self.assertIn('| 6 | 6 | جابه‌جایی نقطه D در قاب نامعین', S99.read_text(encoding='utf-8'))
        self.assertIn('| F01 | T02 |', S99.read_text(encoding='utf-8'))

    def test_prior_confirmed_exits_remain_correct(self):
        s98 = S98.read_text(encoding='utf-8')
        self.assertIn('| S38 | 39 |', s98)
        self.assertIn('| F06 | T31 |', s98[s98.index('| S38 | 39 |'):s98.index('| S38 | 39 |')+500])
        s45 = s98[s98.index('| S45 | 47 |'):s98.index('| S45 | 47 |')+800]
        self.assertIn('| F06 | T32 |', s45)
        self.assertIn('| 28 | 37 |', M03.read_text(encoding='utf-8'))
        self.assertIn('| F03 | T09 |', M03.read_text(encoding='utf-8'))

    def test_cross_family_and_3d_items_are_not_misclassified(self):
        self.assertIn('| 28 | اثر تغییر یکنواخت دما', M05.read_text(encoding='utf-8'))
        self.assertIn('| F02 | T02 |', M05.read_text(encoding='utf-8'))
        self.assertNotIn('1405-Aban-Q28', self.ids)
        q3d = next(r for r in json.loads((ROOT/'docs/question-archive/T02_BATCH_02_EXTRACTED.json').read_text(encoding='utf-8'))['records'] if r['question_id']=='T02-1401-Shahrivar-Q4')
        self.assertIn('out_of_scope_current_2D_frame2d', q3d['t02_fit'])
        self.assertIn('| 4 | تغییرمکان قائم مجموعه تیرها', M01S.read_text(encoding='utf-8'))
        self.assertIn('| F01 | T02 |', M01S.read_text(encoding='utf-8'))

    def test_audit_summary_counts(self):
        self.assertEqual(self.audit['counts']['previous_F01_T02_index_rows'], 56)
        self.assertEqual(self.audit['counts']['current_F01_T02_index_rows'], 55)
        self.assertEqual(self.audit['counts']['total_T02_assignments_in_780_archive'], 56)
        self.assertEqual(self.audit['counts']['historical_frequency']['T03'], 10)
        self.assertEqual(self.audit['counts']['historical_frequency']['T17'], 43)
        self.assertEqual(len(self.audit['confirmed_exits']), 4)

if __name__ == '__main__':
    unittest.main(verbosity=2)
