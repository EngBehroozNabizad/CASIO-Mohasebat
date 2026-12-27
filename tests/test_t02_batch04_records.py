import json, math, unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/'docs'/'question-archive'/'T02_BATCH_04_EXTRACTED.json'
class TestT02Batch04Records(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.payload=json.loads(DATA.read_text(encoding='utf-8')); cls.records=cls.payload['records']
 def test_counts_unique(self):
  self.assertEqual(len(self.records),10); ids=[r['question_id'] for r in self.records]; self.assertEqual(len(ids),len(set(ids))); self.assertEqual(self.payload['batch_summary']['candidate_for_2D_T02'],10); self.assertEqual(self.payload['batch_summary']['source_answer_option_mismatch'],1)
 def test_required_fields(self):
  fields=('exam','question_no','source_pdf','source_pdf_sha256','source_page_pdf_1based','stem_transcription','geometry','material_section','supports_releases','loads','units','answer_key','t02_fit','ambiguities')
  for r in self.records:
   for f in fields: self.assertIn(f,r,(r['question_id'],f)); self.assertIsNotNone(r[f],(r['question_id'],f))
 def test_pdf_hashes(self):
  expected={'1402 - اردیبهشت.pdf':'4396dfce5403933715e5da348838d6968a39c880ae6037155f3c2983f99aa11c','1403 - آبان.pdf':'0d3a2767d33ffb94dfa0b6740ed171dff1e6036218cae9caa3f183b311d87c20','1403 - مرداد.pdf':'c9c2ed61b7edc3a642d0299f70b01b7dddbc5d46fa42571f2f9e5221b0e2a0ba'}
  for r in self.records: self.assertEqual(r['source_pdf_sha256'],expected[r['source_pdf']])
 def test_ordibehesht_q3_zero_moments(self):
  q=next(r for r in self.records if r['question_id']=='T02-1402-Ordibehesht-Q3')['answer_key']; self.assertEqual(q['option'],4); self.assertIn('هر سه تکیه‌گاه',q['statement'])
 def test_ordibehesht_q59_virtual_work(self):
  q=next(r for r in self.records if r['question_id']=='T02-1402-Ordibehesht-Q59')['answer_key']; self.assertAlmostEqual(1/3+1/2,5/6); self.assertEqual(q['expression'],'Delta_A = 5 P h^3 / (6 E I)')
 def test_ordibehesht_q60_zero_rotation(self):
  q=next(r for r in self.records if r['question_id']=='T02-1402-Ordibehesht-Q60')['answer_key']; self.assertEqual(q['expression'],'x = 3L/4')
 def test_aban_q1_support_displacement(self):
  q=next(r for r in self.records if r['question_id']=='T02-1403-Aban-Q1')['answer_key']; self.assertAlmostEqual(1/3-3/16,7/48); self.assertEqual(q['expression'],'Delta_C = 7 P L^3 / (48 E I)')
 def test_aban_q2_vertical_displacement(self):
  q=next(r for r in self.records if r['question_id']=='T02-1403-Aban-Q2')['answer_key']; self.assertEqual(q['expression'],'Delta_C = 13 M L^2 / (22 E I)')
 def test_aban_q3_height_ratio(self):
  q=next(r for r in self.records if r['question_id']=='T02-1403-Aban-Q3')['answer_key']; self.assertEqual(q['ratio_h1_to_h2'],1)
 def test_aban_q60_span_height_ratio(self):
  q=next(r for r in self.records if r['question_id']=='T02-1403-Aban-Q60')['answer_key']; self.assertEqual(q['ratio_L_to_h'],1.5)
 def test_mordad_q1_displacement(self):
  q=next(r for r in self.records if r['question_id']=='T02-1403-Mordad-Q1')['answer_key']; self.assertEqual(q['expression'],'Delta_B = 3 P L^3 / (2 E I)')
 def test_mordad_q2_conflict_preserved(self):
  r=next(r for r in self.records if r['question_id']=='T02-1403-Mordad-Q2'); q=r['answer_key']; self.assertIsNone(q['option']); self.assertEqual(q['expression'],'L/h = 4/3'); self.assertTrue(any('گزینه‌های چاپ‌شده' in x for x in r['ambiguities']))
 def test_mordad_q3_brace_force_ratio(self):
  ratio=(5/math.sqrt(52))*((6/math.sqrt(52))/(3/5)); q=next(r for r in self.records if r['question_id']=='T02-1403-Mordad-Q3')['answer_key']; self.assertAlmostEqual(ratio,0.96,delta=.01); self.assertAlmostEqual(q['ratio_compression_to_tension'],.96)
if __name__=='__main__': unittest.main(verbosity=2)
