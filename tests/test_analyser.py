# Test results:
# test_analyse_twice (tests.test_analyser.TestAnalyser.test_analyse_twice) ... ok
# test_result_has_required_keys (tests.test_analyser.TestAnalyser.test_result_has_required_keys) ... ok
# test_result_is_not_empty (tests.test_analyser.TestAnalyser.test_result_is_not_empty) ... ok
# test_total_students (tests.test_analyser.TestAnalyser.test_total_students) ... ok
#
# ----------------------------------------------------------------------
# Ran 4 tests in 0.001s
#
# OK
import unittest
from analytics.analyser import TopStudentsAnalyser


class TestAnalyser(unittest.TestCase):
    def setUp(self):
        self.sample = [
            {"GPA": "3.8", "sleep_hours": "7", "country": "USA", "major": "CS", "student_id": "S1",
             "final_exam_score": "95", "study_hours_per_day": "4", "assignment_score": "91"},
            {"GPA": "2.5", "sleep_hours": "5", "country": "India", "major": "Math", "student_id": "S2",
             "final_exam_score": "72", "study_hours_per_day": "2", "assignment_score": "65"},
            {"GPA": "3.9", "sleep_hours": "8", "country": "USA", "major": "Physics", "student_id": "S3",
             "final_exam_score": "98", "study_hours_per_day": "5", "assignment_score": "94"},
            {"GPA": "1.8", "sleep_hours": "4", "country": "Canada", "major": "Biology", "student_id": "S4",
             "final_exam_score": "55", "study_hours_per_day": "1", "assignment_score": "40"},
            {"GPA": "3.5", "sleep_hours": "6", "country": "India", "major": "Law", "student_id": "S5",
             "final_exam_score": "88", "study_hours_per_day": "3", "assignment_score": "89"},
        ]

    def test_result_is_not_empty(self):
        analyser = TopStudentsAnalyser(self.sample)
        analyser.analyse()
        self.assertNotEqual(analyser.result, {})

    def test_total_students(self):
        analyser = TopStudentsAnalyser(self.sample)
        analyser.analyse()
        self.assertEqual(analyser.result['total_students'], 5)

    def test_result_has_required_keys(self):
        analyser = TopStudentsAnalyser(self.sample)
        analyser.analyse()
        self.assertIn('top_10', analyser.result)

    def test_analyse_twice(self):
        analyser = TopStudentsAnalyser(self.sample)
        analyser.analyse()
        result1 = analyser.result.copy()
        analyser.analyse()
        self.assertEqual(analyser.result, result1)


if __name__ == '__main__':
    unittest.main()
