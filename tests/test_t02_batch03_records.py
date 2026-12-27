import json
import unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/'docs'/'question-archive'/'T02_BATCH_03_EXTRACTED.json'
class TestT02Batch03Records(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.payload=json.loads(DATA.read_text(encoding='utf-8')); cls.records=cls.payload['records']
 def test_counts_unique(self):
  self.assertEqual(len(self.records),10); ids=[r['question_id'] for r in self.records]; self.assertEqual(len(ids),len(set(ids))); self.assertEqual(self.payload['batch_summary']['candidate_for_2D_T02'],10)
 def test_required_fields(self):
  fields=('exam','question_no','source_pdf','source_pdf_sha256','source_page_pdf_1based','stem_transcription','geometry','material_section','supports_releases','loads','units','answer_key','t02_fit','ambiguities')
  for r in self.records:
   for f in fields: self.assertIn(f,r,(r['question_id'],f)); self.assertIsNotNone(r[f],(r['question_id'],f))
 def test_source_hashes(self):
  expected={'1402 - اسفند.pdf':'15c15ec78dac9cda4f11d31aad14836f87827a3d4a4318a9e342a3e8279bac6a','1402 - مهر.pdf':'c7d731dce4937482207ded9994259233dea5700f52d143c217a8f6d4da0573d2','1402 - اردیبهشت.pdf':'4396dfce5403933715e5da348838d6968a39c880ae6037155f3c2983f99aa11c'}
  for r in self.records: self.assertEqual(r['source_pdf_sha256'],expected[r['source_pdf']])
 def test_esfand_q58_max_moment(self):
  q=next(r for r in self.records if r['question_id']=='T02-1402-Esfand-Q58')['answer_key']; self.assertAlmostEqual(3/16,.1875); self.assertEqual(q['M_max'],'3 P L / 16')
 def test_esfand_q59_reaction(self):
  q=next(r for r in self.records if r['question_id']=='T02-1402-Esfand-Q59')['answer_key']; self.assertEqual(q['expression'],'R_C = (1/2)(5 - 3α) P'); self.assertAlmostEqual(.5*(5-3*1),1)
 def test_esfand_q60_bmd_logic(self):
  q=next(r for r in self.records if r['question_id']=='T02-1402-Esfand-Q60')['answer_key']; self.assertEqual(q['option'],2); self.assertIn('مقاطع متغیر',q['statement'])
 def test_mehr_q1_slope_deflection(self):
  q=next(r for r in self.records if r['question_id']=='T02-1402-Mehr-Q1')['answer_key']; self.assertEqual(q['expression'],'M_A = -M/7')
 def test_mehr_q2_frame_comparison(self):
  q=next(r for r in self.records if r['question_id']=='T02-1402-Mehr-Q2')['answer_key']; self.assertGreater(5/6,2/3); self.assertEqual(q['option'],1)
 def test_mehr_q58_superposition(self):
  q=next(r for r in self.records if r['question_id']=='T02-1402-Mehr-Q58')['answer_key']; self.assertAlmostEqual((5/12)/(1/3),5/4); self.assertEqual(q['expression'],'P1 = 5P/4')
 def test_mehr_q59_zero_deflection(self):
  q=next(r for r in self.records if r['question_id']=='T02-1402-Mehr-Q59')['answer_key']; self.assertEqual(q['expression'],'x = 5L/6')
 def test_mehr_q60_ratio(self):
  q=next(r for r in self.records if r['question_id']=='T02-1402-Mehr-Q60')['answer_key']; self.assertAlmostEqual((1/3)/(1/12),4); self.assertEqual(q['ratio_delta1_to_delta2'],4)
 def test_ordibehesht_q1_stiffness_split(self):
  q=next(r for r in self.records if r['question_id']=='T02-1402-Ordibehesht-Q1')['answer_key']; self.assertAlmostEqual((8/9)/12,2/27); self.assertEqual(q['expression'],'Delta = 2 P h^3 / (27 E I)')
 def test_ordibehesht_q2_virtual_work(self):
  q=next(r for r in self.records if r['question_id']=='T02-1402-Ordibehesht-Q2')['answer_key']; self.assertEqual(q['expression'],'Delta_C = P L^3 / (3 E I)')
if __name__=='__main__': unittest.main(verbosity=2)
