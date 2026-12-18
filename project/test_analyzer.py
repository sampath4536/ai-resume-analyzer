import unittest
from analyzer import analyze, extract_skills

class AnalyzerTests(unittest.TestCase):
    def test_skills(self):
        self.assertEqual(extract_skills('JavaScript, C++ and SQL'), {'JavaScript','C++','SQL'})
    def test_match(self):
        r = analyze('Python SQL project', 'Python SQL Docker')
        self.assertEqual(r['matched'], ['Python','SQL'])
        self.assertEqual(r['missing'], ['Docker'])
        self.assertAlmostEqual(r['coverage'], 66.7)
    def test_empty(self):
        with self.assertRaises(ValueError): analyze('', 'Python')
    def test_identical(self):
        self.assertEqual(analyze('Python SQL', 'Python SQL')['similarity'], 100.0)
    def test_no_catalog_skills(self):
        self.assertIsNone(analyze('writing', 'editing')['coverage'])
if __name__ == '__main__': unittest.main()
