#!/usr/bin/python3
"""Unit tests for DBStorage."""
import unittest
import os
from models import storage
from models.engine.db_storage import DBStorage
from models.state import State
from models.user import User


@unittest.skipIf(
    os.getenv("HBNB_TYPE_STORAGE") != "db",
    "DBStorage tests only in DB mode")
class TestDBStorage(unittest.TestCase):
    """Tests for DBStorage class."""

    def tearDown(self):
        """Clean up DB objects."""
        for cls in (State, User):
            for obj in list(storage.all(cls).values()):
                try:
                    storage.delete(obj)
                except Exception:
                    pass
        try:
            storage.save()
        except Exception:
            pass

    def test_storage_is_db(self):
        """Test storage is DBStorage."""
        self.assertIsInstance(storage, DBStorage)

    def test_all_returns_dict(self):
        """Test all returns dict."""
        self.assertIsInstance(storage.all(), dict)

    def test_all_state_dict(self):
        """Test all State returns dict."""
        self.assertIsInstance(storage.all(State), dict)

    def test_all_str_class(self):
        """Test all string class returns dict."""
        self.assertIsInstance(storage.all("State"), dict)

    def test_new_and_save_state(self):
        """Test new and save State."""
        s = State(name="DBTestState")
        storage.new(s)
        storage.save()
        self.assertIn("State." + s.id, storage.all())

    def test_delete_state(self):
        """Test delete State."""
        s = State(name="DBTestState2")
        storage.new(s)
        storage.save()
        storage.delete(s)
        storage.save()
        self.assertNotIn("State." + s.id, storage.all())

    def test_obj_delete(self):
        """Test obj.delete removes from DB."""
        s = State(name="DBTestState3")
        s.save()
        key = "State." + s.id
        self.assertIn(key, storage.all())
        s.delete()
        storage.save()
        self.assertNotIn(key, storage.all())

    def test_all_unknown_empty(self):
        """Test all unknown empty."""
        self.assertEqual(storage.all("Unknown"), {})

    def test_close_session(self):
        """Test close does not raise."""
        storage.close()


if __name__ == "__main__":
    unittest.main()
