#!/usr/bin/python3
"""Unit tests for Place."""
import unittest
from models.place import Place


class TestPlace(unittest.TestCase):
    """Tests for Place class."""

    def test_instantiation(self):
        """Test Place instance."""
        self.assertIsInstance(Place(), Place)

    def test_city_id_attr(self):
        """Test default city_id."""
        self.assertEqual(Place().city_id, '')

    def test_user_id_attr(self):
        """Test default user_id."""
        self.assertEqual(Place().user_id, '')

    def test_name_attr(self):
        """Test default name."""
        self.assertEqual(Place().name, '')

    def test_description_attr(self):
        """Test default description."""
        self.assertEqual(Place().description, '')

    def test_numbers_attrs(self):
        """Test numeric default attrs."""
        p = Place()
        self.assertEqual(p.number_rooms, 0)
        self.assertEqual(p.number_bathrooms, 0)

    def test_to_dict_class(self):
        """Test Place to_dict class."""
        self.assertEqual(Place().to_dict()['__class__'], 'Place')


if __name__ == '__main__':
    unittest.main()
