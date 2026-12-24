
import unittest

from app.job_analyzer import analyze_job_description
from app.resume_analyzer import analyze_resume

class TestAnalyzer(unittest.TestCase):

    def test_job_description_analysis(self):
        result = analyze_job_description(
            "Python and SQL required. "
            "Develop software applications. "
            "Bachelor degree preferred."
        )

        self.assertIn("python", result["required_skills"])
        self.assertIn("sql", result["required_skills"])
        self.assertGreater(result["total_required_skills"], 0)
        self.assertTrue(result["responsibilities"])
        self.assertTrue(result["qualifications"])

    def test_resume_analysis(self):
        result = analyze_resume(
            "Email: candidate@example.com\n"
            "Phone: 9876543210\n"
            "BCA graduate with Python and SQL skills.\n"
            "Completed a software development project."
        )

        self.assertEqual(
            result["email"],
            "candidate@example.com"
        )

        self.assertIn("python", result["skills"])
        self.assertIn("sql", result["skills"])
        self.assertTrue(result["education"])
        self.assertTrue(result["projects"])

    def test_empty_resume(self):
        with self.assertRaises(ValueError):
            analyze_resume("")


if __name__ == "__main__":
    unittest.main()
