#!/usr/bin/python3
"""Unit tests for Amenity."""
import unittest
from models.amenity import Amenity


class TestAmenity(unittest.TestCase):
    """Tests for Amenity class."""

    def test_instantiation(self):
        """Test Amenity instance."""
        self.assertIsInstance(Amenity(), Amenity)

    def test_name_attr(self):
        """Test default name."""
        self.assertEqual(Amenity().name, '')

    def test_set_name(self):
        """Test set name."""
        a = Amenity()
        a.name = 'Wifi'
        self.assertEqual(a.name, 'Wifi')

    def test_str(self):
        """Test Amenity str."""
        self.assertIn('[Amenity]', str(Amenity()))

    def test_to_dict_class(self):
        """Test Amenity to_dict class."""
        self.assertEqual(Amenity().to_dict()['__class__'], 'Amenity')


if __name__ == '__main__':
    unittest.main()
