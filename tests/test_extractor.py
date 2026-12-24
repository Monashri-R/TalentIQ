
import unittest
import tempfile
from pathlib import Path

from docx import Document
from app.extractor import extract_resume_text


class TestExtractor(unittest.TestCase):

    def test_extract_docx_text(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            file_path = Path(temp_dir) / "sample.docx"

            document = Document()
            document.add_paragraph(
                "Python developer with SQL knowledge."
            )
            document.save(file_path)

            text = extract_resume_text(file_path)

            self.assertIn("Python developer", text)
            self.assertIn("SQL", text)

    def test_unsupported_format(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            file_path = Path(temp_dir) / "sample.txt"
            file_path.write_text("Sample resume")

            with self.assertRaises(ValueError):
                extract_resume_text(file_path)

    def test_empty_docx(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            file_path = Path(temp_dir) / "empty.docx"

            document = Document()
            document.save(file_path)

            text = extract_resume_text(file_path)

            self.assertEqual(text, "")


if __name__ == "__main__":
    unittest.main()
