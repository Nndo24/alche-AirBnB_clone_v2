#!/usr/bin/python3
"""Unit tests for FileStorage."""
import unittest
import os
from models.engine.file_storage import FileStorage
from models.base_model import BaseModel
from models.state import State


class TestFileStorage(unittest.TestCase):
    """Tests for FileStorage class."""

    def setUp(self):
        """Set up clean FileStorage."""
        self.fs = FileStorage()
        self.fs._FileStorage__objects.clear()
        if os.path.exists('file.json'):
            os.remove('file.json')

    def tearDown(self):
        """Clean up."""
        self.fs._FileStorage__objects.clear()
        if os.path.exists('file.json'):
            os.remove('file.json')

    def test_all_returns_dict(self):
        """Test all() returns dict."""
        self.assertIsInstance(self.fs.all(), dict)

    def test_new_adds_object(self):
        """Test new() adds object."""
        obj = BaseModel()
        self.fs.new(obj)
        key = 'BaseModel.' + obj.id
        self.assertIn(key, self.fs.all())

    def test_save_creates_file(self):
        """Test save() creates file.json."""
        obj = BaseModel()
        self.fs.new(obj)
        self.fs.save()
        self.assertTrue(os.path.exists('file.json'))

    def test_reload_loads_object(self):
        """Test reload() loads object."""
        obj = BaseModel()
        self.fs.new(obj)
        self.fs.save()
        self.fs._FileStorage__objects.clear()
        self.fs.reload()
        self.assertIn('BaseModel.' + obj.id, self.fs.all())

    def test_delete_removes_object(self):
        """Test delete() removes object."""
        obj = BaseModel()
        self.fs.new(obj)
        self.fs.delete(obj)
        self.assertNotIn('BaseModel.' + obj.id, self.fs.all())

    def test_delete_none_does_nothing(self):
        """Test delete(None) does nothing."""
        obj = BaseModel()
        self.fs.new(obj)
        self.fs.delete(None)
        self.assertIn('BaseModel.' + obj.id, self.fs.all())

    def test_all_filter_by_class(self):
        """Test all(State) filters."""
        s = State(name='Test')
        self.fs.new(s)
        res = self.fs.all(State)
        self.assertEqual(len(res), 1)

    def test_all_filter_by_class_name(self):
        """Test all('State') filters."""
        s = State(name='Test')
        self.fs.new(s)
        res = self.fs.all('State')
        self.assertEqual(len(res), 1)

    def test_all_unknown_class_empty(self):
        """Test all('Unknown') returns empty."""
        self.assertEqual(self.fs.all('Unknown'), {})

    def test_multiple_objects(self):
        """Test saving multiple objects."""
        obj1 = BaseModel()
        obj2 = BaseModel()
        self.fs.new(obj1)
        self.fs.new(obj2)
        self.assertEqual(len(self.fs.all()), 2)


if __name__ == '__main__':
    unittest.main()
