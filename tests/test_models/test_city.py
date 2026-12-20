#!/usr/bin/python3
"""Unit tests for City."""
import unittest
import os
from models import storage
from models.state import State
from models.city import City


class TestCity(unittest.TestCase):
    """Tests for City class."""

    def tearDown(self):
        """Clean up."""
        for cls in (City, State):
            for obj in list(storage.all(cls).values()):
                try:
                    storage.delete(obj)
                except Exception:
                    pass
        try:
            storage.save()
        except Exception:
            pass
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_instantiation(self):
        """Test City instance."""
        self.assertIsInstance(City(), City)

    def test_name_exists(self):
        """Test name exists."""
        self.assertTrue(hasattr(City(), "name"))

    def test_state_id_exists(self):
        """Test state_id exists."""
        self.assertTrue(hasattr(City(), "state_id"))

    def test_set_attrs(self):
        """Test set attrs."""
        c = City()
        c.name = "San Francisco"
        c.state_id = "123"
        self.assertEqual(c.name, "San Francisco")
        self.assertEqual(c.state_id, "123")

    def test_save_city(self):
        """Test save City with State."""
        s = State(name="California")
        s.save()
        c = City(state_id=s.id, name="LA")
        c.save()
        self.assertIn("City." + c.id, storage.all())

    def test_to_dict_class(self):
        """Test to_dict class."""
        self.assertEqual(
            City().to_dict()["__class__"], "City")


if __name__ == "__main__":
    unittest.main()
