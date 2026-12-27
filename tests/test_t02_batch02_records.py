import json
import unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/'docs'/'question-archive'/'T02_BATCH_02_EXTRACTED.json'
class TestT02Batch02Records(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.payload=json.loads(DATA.read_text(encoding='utf-8')); cls.records=cls.payload['records']
 def test_counts_unique(self):
  self.assertEqual(len(self.records),10); ids=[r['question_id'] for r in self.records]; self.assertEqual(len(ids),len(set(ids))); self.assertEqual(self.payload['batch_summary']['candidate_for_2D_T02'],9); self.assertEqual(self.payload['batch_summary']['out_of_scope_current_2D_frame2d'],1)
 def test_required_fields(self):
  fields=('exam','question_no','source_pdf','source_pdf_sha256','source_page_pdf_1based','stem_transcription','geometry','material_section','supports_releases','loads','units','answer_key','t02_fit','ambiguities')
  for r in self.records:
   for f in fields: self.assertIn(f,r,(r['question_id'],f)); self.assertIsNotNone(r[f],(r['question_id'],f))
 def test_grillage_excluded(self):
  q=next(r for r in self.records if r['question_id']=='T02-1401-Shahrivar-Q4'); self.assertIn('out_of_scope_current_2D_frame2d',q['t02_fit']); self.assertTrue(any('فضایی' in x for x in q['ambiguities']))
 def test_dey_q6_distribution(self):
  mnear=(4/5)/((4/3)+(4/5))*2; self.assertAlmostEqual(mnear,.75); self.assertAlmostEqual(.5*mnear,3/8); q=next(r for r in self.records if r['question_id']=='T02-1401-Dey-Q6')['answer_key']; self.assertEqual(q['expression'],'M_B = 3 P h / 8')
 def test_dey_q59_ratio(self):
  ratio=2.; self.assertAlmostEqual((3*ratio)/(3*ratio+2),.75); q=next(r for r in self.records if r['question_id']=='T02-1401-Dey-Q59')['answer_key']; self.assertEqual(q['ratio_EIc_to_EIb'],2)
 def test_grillage_delta(self):
  self.assertAlmostEqual(1/(36/5),5/36); q=next(r for r in self.records if r['question_id']=='T02-1401-Shahrivar-Q4')['answer_key']; self.assertEqual(q['expression'],'Delta_C = 5 P L^3 / (36 E I)')
 def test_shahrivar_q5_equilibrium(self):
  self.assertAlmostEqual((1200*10+900)/6,2150); q=next(r for r in self.records if r['question_id']=='T02-1401-Shahrivar-Q5')['answer_key']; self.assertEqual(q['reaction_D_y_kN'],2150)
 def test_shahrivar_q6_stiffness(self):
  self.assertAlmostEqual(1/(15/2),2/15); q=next(r for r in self.records if r['question_id']=='T02-1401-Shahrivar-Q6')['answer_key']; self.assertEqual(q['expression'],'Delta_max = 2 P h^3 / (15 E I)')
 def test_esfand_q56_carryover(self):
  self.assertAlmostEqual(.5*(2/3),1/3); q=next(r for r in self.records if r['question_id']=='T02-1402-Esfand-Q56')['answer_key']; self.assertEqual(q['expression'],'M_A = P L / 3')
 def test_esfand_q57_zero_displacement(self):
  self.assertAlmostEqual((1/3)/(1/2),2/3); q=next(r for r in self.records if r['question_id']=='T02-1402-Esfand-Q57')['answer_key']; self.assertEqual(q['expression'],'x = 2L/3')
if __name__=='__main__': unittest.main(verbosity=2)
