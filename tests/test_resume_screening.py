import os
import tempfile
import unittest

from app import analyze_resume
from resume_parser import extract_text_from_resume
from skill_extractor import extract_skills


class ResumeScreeningTests(unittest.TestCase):
    def test_extract_text_from_resume(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as handle:
            handle.write("Python developer experienced in Flask and PostgreSQL.\n")
            temp_path = handle.name

        try:
            text = extract_text_from_resume(temp_path)
            self.assertIn("Python", text)
            self.assertIn("Flask", text)
        finally:
            os.unlink(temp_path)

    def test_extract_skills_from_resume(self):
        text = "Built APIs in Python and Flask, used PostgreSQL and AWS."
        skills = extract_skills(text)
        self.assertIn("python", skills)
        self.assertIn("flask", skills)
        self.assertIn("postgresql", skills)

    def test_analyze_resume_returns_score_and_matches(self):
        result = analyze_resume(
            "Python developer with Flask and PostgreSQL experience",
            ["python", "flask", "postgresql", "docker"],
        )
        self.assertGreaterEqual(result["score"], 60)
        self.assertEqual(result["matched_skills"], ["python", "flask", "postgresql"])


if __name__ == "__main__":
    unittest.main()
