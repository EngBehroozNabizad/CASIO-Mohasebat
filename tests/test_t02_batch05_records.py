import json, unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/'docs'/'question-archive'/'T02_BATCH_05_EXTRACTED.json'
class TestT02Batch05Records(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.payload=json.loads(DATA.read_text(encoding='utf-8')); cls.records=cls.payload['records']
 def get(self,qid): return next(r for r in self.records if r['question_id']==qid)
 def test_counts_unique(self): self.assertEqual(len(self.records),16); ids=[r['question_id'] for r in self.records]; self.assertEqual(len(ids),len(set(ids))); self.assertEqual(self.payload['batch_summary']['candidate_for_2D_T02'],16)
 def test_required_fields(self):
  fields=('exam','question_no','source_pdf','source_pdf_sha256','source_page_pdf_1based','stem_transcription','geometry','material_section','supports_releases','loads','units','answer_key','t02_fit','ambiguities')
  for r in self.records:
   for f in fields: self.assertIn(f,r,(r['question_id'],f)); self.assertIsNotNone(r[f],(r['question_id'],f))
 def test_pdf_hashes(self):
  expected={'1403 - مرداد.pdf':'c9c2ed61b7edc3a642d0299f70b01b7dddbc5d46fa42571f2f9e5221b0e2a0ba','1404 - دی.pdf':'bab5944d319426c166033800776b2deb24f165047f9d6c63b0330b615011cd49','1404 - خرداد.pdf':'0452dd1e8177d055148b7a4597a5087485d5f70734623dd45bef1dbe4683699a','1405 - آبان.pdf':'2945ddb67f0b881c317bf0ac43d5692f8460e09809fd9e2ccbf768f55a5e7f27'}
  for r in self.records: self.assertEqual(r['source_pdf_sha256'],expected[r['source_pdf']])
 def test_mordad_q59(self): self.assertEqual(self.get('T02-1403-Mordad-Q59')['answer_key']['ratio_qL_to_P'],4)
 def test_mordad_q60(self): self.assertEqual(self.get('T02-1403-Mordad-Q60')['answer_key']['expression'],'Delta = 7 P L^3 / (12 E I)')
 def test_dey_q9_serviceability(self): self.assertAlmostEqual(.362*58,20.996,delta=.02); self.assertEqual(self.get('T02-1404-Dey-Q9')['answer_key']['option'],4)
 def test_dey_q56(self): self.assertEqual(self.get('T02-1404-Dey-Q56')['answer_key']['expression'],'Delta_H_A = 2 M0 L^2 / (3 E I)')
 def test_dey_q57(self): self.assertEqual(self.get('T02-1404-Dey-Q57')['answer_key']['expression'],'M_A = q L^2 / 72')
 def test_dey_q58(self): self.assertEqual(self.get('T02-1404-Dey-Q58')['answer_key']['expression'],'Delta_A = q L^4 / (64 E I)')
 def test_dey_q59(self): self.assertEqual(self.get('T02-1404-Dey-Q59')['answer_key']['expression'],'theta_BC = q L^3 / (120 E I)')
 def test_dey_q60(self): self.assertEqual(self.get('T02-1404-Dey-Q60')['answer_key']['expression'],'M_B = 4 P L / 3')
 def test_khordad_q2(self): self.assertEqual(self.get('T02-1404-Khordad-Q2')['answer_key']['expression'],'M_P = 11 P L / 56')
 def test_khordad_q3(self): self.assertEqual(self.get('T02-1404-Khordad-Q3')['answer_key']['expression'],'M_mid = q L^2 / 24')
 def test_khordad_q34(self): self.assertEqual(self.get('T02-1404-Khordad-Q34')['answer_key']['expression'],'Delta_A = P L^3 / (3 E I)')
 def test_khordad_q60(self): self.assertAlmostEqual((1+5/16)/3,7/16); self.assertEqual(self.get('T02-1404-Khordad-Q60')['answer_key']['expression'],'B_y = 7 M / (16 L)')
 def test_aban_q16(self): self.assertEqual(self.get('T02-1405-Aban-Q16')['answer_key']['ratio_MA_to_MC'],5)
 def test_aban_q18(self): self.assertEqual(self.get('T02-1405-Aban-Q18')['answer_key']['expression'],'Delta_B = 19 P L^3 / (2 E I)')
 def test_aban_q19(self): self.assertEqual(self.get('T02-1405-Aban-Q19')['answer_key']['ratio_I2_to_I1'],1.5)
 def test_aban_q20(self): self.assertEqual(self.get('T02-1405-Aban-Q20')['answer_key']['expression'],'E_x = 6 M / (7 L)')
if __name__=='__main__': unittest.main(verbosity=2)
