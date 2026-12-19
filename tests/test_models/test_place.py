#!/usr/bin/python3
"""Unit tests for Place."""
import unittest
from models.place import Place


class TestPlace(unittest.TestCase):
    """Tests for Place class."""

    def test_instantiation(self):
        """Test Place instance."""
        self.assertIsInstance(Place(), Place)

    def test_city_id_exists(self):
        """Test city_id exists."""
        self.assertTrue(hasattr(Place(), 'city_id'))

    def test_user_id_exists(self):
        """Test user_id exists."""
        self.assertTrue(hasattr(Place(), 'user_id'))

    def test_name_exists(self):
        """Test name exists."""
        self.assertTrue(hasattr(Place(), 'name'))

    def test_description_exists(self):
        """Test description exists."""
        self.assertTrue(hasattr(Place(), 'description'))

    def test_numbers_exist(self):
        """Test numeric attrs exist."""
        p = Place()
        self.assertTrue(hasattr(p, 'number_rooms'))
        self.assertTrue(hasattr(p, 'number_bathrooms'))

    def test_kwargs_attrs(self):
        """Test Place with kwargs."""
        p = Place(
            name='House', number_rooms=3,
            latitude=37.7, longitude=-122.4)
        self.assertEqual(p.name, 'House')
        self.assertEqual(p.number_rooms, 3)

    def test_to_dict_class(self):
        """Test Place to_dict class."""
        self.assertEqual(Place().to_dict()['__class__'], 'Place')

    def test_str_format(self):
        """Test Place str."""
        self.assertIn('[Place]', str(Place()))


if __name__ == '__main__':
    unittest.main()
