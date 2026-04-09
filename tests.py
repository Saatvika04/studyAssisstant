import os
import tempfile
import unittest

from data_store import load_json, save_json
from progress_tracker import get_revision_suggestions
from quiz_generator import get_quiz_questions, load_questions
from study_planner import create_personalized_schedule


class TestStudyAssistant(unittest.TestCase):
    def test_load_questions(self):
        questions = load_questions("questions.json")
        self.assertIn("Python", questions)
        self.assertGreaterEqual(len(questions["Python"]), 1)

    def test_get_quiz_questions_limit(self):
        questions = {
            "Math": [
                {"question": "Q1", "options": ["1", "2", "3", "4"], "answer": "A"},
                {"question": "Q2", "options": ["1", "2", "3", "4"], "answer": "B"},
            ]
        }
        selected = get_quiz_questions("Math", questions, 5)
        self.assertEqual(len(selected), 2)

    def test_revision_suggestions(self):
        progress = {
            "Math": {"correct": 2, "total": 5, "attempts": 1},
            "Python": {"correct": 4, "total": 5, "attempts": 1},
        }
        suggestions = get_revision_suggestions(progress)
        self.assertEqual(suggestions[0][0], "Math")

    def test_create_personalized_schedule(self):
        subjects = [
            {"name": "Math", "weakness": 5},
            {"name": "English", "weakness": 2},
        ]
        schedule = create_personalized_schedule(subjects)
        self.assertIn("Monday", schedule)
        self.assertIn("Morning", schedule["Monday"])

    def test_save_and_load_json(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = os.path.join(temp_dir, "sample.json")
            sample = {"name": "Study Assistant"}
            save_json(file_path, sample)
            loaded = load_json(file_path)
            self.assertEqual(loaded, sample)


if __name__ == "__main__":
    unittest.main()
