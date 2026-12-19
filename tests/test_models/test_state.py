#!/usr/bin/python3
"""Unit tests for State."""
import unittest
from models.state import State


class TestState(unittest.TestCase):
    """Tests for State class."""

    def test_instantiation(self):
        """Test State instance."""
        self.assertIsInstance(State(), State)

    def test_name_attr(self):
        """Test default name."""
        self.assertEqual(State().name, '')

    def test_set_name(self):
        """Test set name."""
        s = State()
        s.name = 'California'
        self.assertEqual(s.name, 'California')

    def test_str(self):
        """Test State str."""
        s = State()
        self.assertIn('[State]', str(s))

    def test_to_dict_class(self):
        """Test State to_dict class."""
        s = State()
        self.assertEqual(s.to_dict()['__class__'], 'State')

    def test_id_str(self):
        """Test State id str."""
        s = State()
        self.assertIsInstance(s.id, str)


if __name__ == '__main__':
    unittest.main()
