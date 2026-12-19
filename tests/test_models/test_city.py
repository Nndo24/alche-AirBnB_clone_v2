#!/usr/bin/python3
"""Unit tests for City."""
import unittest
from models.city import City


class TestCity(unittest.TestCase):
    """Tests for City class."""

    def test_instantiation(self):
        """Test City instance."""
        self.assertIsInstance(City(), City)

    def test_name_attr(self):
        """Test default name."""
        self.assertEqual(City().name, '')

    def test_state_id_attr(self):
        """Test default state_id."""
        self.assertEqual(City().state_id, '')

    def test_set_attrs(self):
        """Test setting attrs."""
        c = City()
        c.name = 'San Francisco'
        c.state_id = '123'
        self.assertEqual(c.name, 'San Francisco')
        self.assertEqual(c.state_id, '123')

    def test_to_dict_class(self):
        """Test City to_dict class."""
        self.assertEqual(City().to_dict()['__class__'], 'City')


if __name__ == '__main__':
    unittest.main()
