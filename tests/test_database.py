
import unittest
import tempfile
from pathlib import Path

import database
from unittest.mock import patch


class TestDatabase(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_database_dir = Path(self.temp_dir.name)

        self.dir_patch = patch.object(
            database, "DATABASE_DIR", self.test_database_dir
        )
        self.path_patch = patch.object(
            database,
            "DATABASE_PATH",
            self.test_database_dir / "test_simulation.db"
        )

        self.dir_patch.start()
        self.path_patch.start()

        self.addCleanup(self.path_patch.stop)
        self.addCleanup(self.dir_patch.stop)
        self.addCleanup(self.temp_dir.cleanup)

        database.initialize_database()

    def test_database_initialization(self):
        self.assertTrue(database.DATABASE_PATH.exists())

    def test_save_and_retrieve_interaction(self):
        database.save_interaction(
            email_id=999,
            sender="Test Sender",
            subject="Test Email",
            action="opened",
            is_phishing=True,
            is_correct=None
        )

        records = database.get_all_interactions()

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["subject"], "Test Email")

    def test_interaction_fields(self):
        database.save_interaction(
            email_id=998,
            sender="Security Team",
            subject="Security Alert",
            action="reported",
            is_phishing=True,
            is_correct=1
        )

        records = database.get_all_interactions()

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["action"], "reported")
        self.assertEqual(records[0]["is_correct"], 1)


if __name__ == "__main__":
    unittest.main()
