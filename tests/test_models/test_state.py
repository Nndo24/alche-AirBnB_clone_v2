#!/usr/bin/python3
"""Unit tests for State."""
import unittest
from models.state import State


class TestState(unittest.TestCase):
    """Tests for State class."""

    def test_instantiation(self):
        """Test State instance."""
        self.assertIsInstance(State(), State)

    def test_name_attr_exists(self):
        """Test name attribute exists."""
        self.assertTrue(hasattr(State(), 'name'))

    def test_set_name(self):
        """Test set name."""
        s = State()
        s.name = 'California'
        self.assertEqual(s.name, 'California')

    def test_kwargs_name(self):
        """Test State initialized with name."""
        self.assertEqual(State(name='Texas').name, 'Texas')

    def test_str(self):
        """Test State str."""
        self.assertIn('[State]', str(State()))

    def test_to_dict_class(self):
        """Test State to_dict class."""
        self.assertEqual(State().to_dict()['__class__'], 'State')

    def test_id_str(self):
        """Test State id str."""
        self.assertIsInstance(State().id, str)

    def test_save_state(self):
        """Test saving State."""
        s = State(name='Oregon')
        s.save()
        self.assertIsNotNone(s.updated_at)
        s.delete()


if __name__ == '__main__':
    unittest.main()
