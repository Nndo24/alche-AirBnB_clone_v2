#!/usr/bin/python3
"""Unit tests for City."""
import unittest
from models.city import City


class TestCity(unittest.TestCase):
    """Tests for City class."""

    def test_instantiation(self):
        """Test City instance."""
        self.assertIsInstance(City(), City)

    def test_name_exists(self):
        """Test name exists."""
        self.assertTrue(hasattr(City(), 'name'))

    def test_state_id_exists(self):
        """Test state_id exists."""
        self.assertTrue(hasattr(City(), 'state_id'))

    def test_set_attrs(self):
        """Test setting attrs."""
        c = City()
        c.name = 'San Francisco'
        c.state_id = '123'
        self.assertEqual(c.name, 'San Francisco')
        self.assertEqual(c.state_id, '123')

    def test_kwargs_attrs(self):
        """Test City with kwargs."""
        c = City(name='LA', state_id='999')
        self.assertEqual(c.name, 'LA')
        self.assertEqual(c.state_id, '999')

    def test_to_dict_class(self):
        """Test City to_dict class."""
        self.assertEqual(City().to_dict()['__class__'], 'City')

    def test_str_format(self):
        """Test City str."""
        self.assertIn('[City]', str(City()))


if __name__ == '__main__':
    unittest.main()
