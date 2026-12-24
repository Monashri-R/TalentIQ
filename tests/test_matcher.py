
import unittest

from app.matcher import detect_skills, calculate_match


class TestMatcher(unittest.TestCase):

    def test_detect_skills(self):
        text = "I know Python, Java and MySQL."
        skills = detect_skills(text)

        self.assertIn("python", skills)
        self.assertIn("java", skills)
        self.assertIn("mysql", skills)

    def test_matching_skills(self):
        resume = "Python, Java and MySQL"
        job = "Python, Java and HTML"

        result = calculate_match(resume, job)

        self.assertEqual(
            result["matching_skills"],
            ["java", "python"]
        )

        self.assertEqual(
            result["missing_skills"],
            ["html"]
        )

        self.assertEqual(result["score"], 67)

    def test_no_matching_skills(self):
        result = calculate_match(
            "I know Python",
            "Required skills: Java and HTML"
        )

        self.assertEqual(result["score"], 0)


if __name__ == "__main__":
    unittest.main()
