#!/usr/bin/python3
"""Unit tests for State."""
import unittest
import os
from models import storage
from models.state import State


class TestState(unittest.TestCase):
    """Tests for State class."""

    def tearDown(self):
        """Clean up."""
        for obj in list(storage.all(State).values()):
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
        """Test State instance."""
        self.assertIsInstance(State(), State)

    def test_name_exists(self):
        """Test name exists."""
        self.assertTrue(hasattr(State(), "name"))

    def test_set_name(self):
        """Test set name."""
        s = State()
        s.name = "California"
        self.assertEqual(s.name, "California")

    def test_kwargs_name(self):
        """Test kwargs name."""
        self.assertEqual(State(name="Texas").name, "Texas")

    def test_save_state(self):
        """Test save State."""
        s = State(name="Oregon")
        s.save()
        self.assertIn("State." + s.id, storage.all())

    def test_to_dict_class(self):
        """Test to_dict class."""
        self.assertEqual(
            State().to_dict()["__class__"], "State")


if __name__ == "__main__":
    unittest.main()
