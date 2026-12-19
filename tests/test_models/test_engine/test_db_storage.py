#!/usr/bin/python3
"""Unit tests for DBStorage."""
import unittest
import os
from models import storage
from models.engine.db_storage import DBStorage
from models.state import State


@unittest.skipIf(
    os.getenv('HBNB_TYPE_STORAGE') != 'db',
    'DBStorage tests only in DB mode')
class TestDBStorage(unittest.TestCase):
    """Tests for DBStorage class."""

    def tearDown(self):
        """Clean up DB objects."""
        objs = storage.all(State)
        for obj in list(objs.values()):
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
        """Test all() returns dict."""
        self.assertIsInstance(storage.all(), dict)

    def test_all_state_dict(self):
        """Test all(State) returns dict."""
        self.assertIsInstance(storage.all(State), dict)

    def test_all_str_class(self):
        """Test all('State') returns dict."""
        self.assertIsInstance(storage.all('State'), dict)

    def test_new_and_save_state(self):
        """Test new and save State."""
        s = State(name='DBTestState')
        storage.new(s)
        storage.save()
        key = 'State.' + s.id
        self.assertIn(key, storage.all())

    def test_delete_state(self):
        """Test delete State."""
        s = State(name='DBTestState2')
        storage.new(s)
        storage.save()
        storage.delete(s)
        storage.save()
        key = 'State.' + s.id
        self.assertNotIn(key, storage.all())

    def test_obj_delete(self):
        """Test obj.delete() removes from DB."""
        s = State(name='DBTestState3')
        s.save()
        key = 'State.' + s.id
        self.assertIn(key, storage.all())
        s.delete()
        storage.save()
        self.assertNotIn(key, storage.all())

    def test_all_unknown_empty(self):
        """Test all('Unknown') empty."""
        self.assertEqual(storage.all('Unknown'), {})

    def test_count_states(self):
        """Test adding multiple states."""
        s1 = State(name='S1')
        s2 = State(name='S2')
        s1.save()
        s2.save()
        objs = storage.all(State)
        self.assertGreaterEqual(len(objs), 2)


if __name__ == '__main__':
    unittest.main()
