#!/usr/bin/python3
"""Unit tests for User."""
import unittest
from models.user import User


class TestUser(unittest.TestCase):
    """Tests for User class."""

    def test_instantiation(self):
        """Test User instance."""
        self.assertIsInstance(User(), User)

    def test_email_attr_exists(self):
        """Test email attribute exists."""
        self.assertTrue(hasattr(User(), 'email'))

    def test_password_attr_exists(self):
        """Test password attribute exists."""
        self.assertTrue(hasattr(User(), 'password'))

    def test_first_name_exists(self):
        """Test first_name attribute exists."""
        self.assertTrue(hasattr(User(), 'first_name'))

    def test_last_name_exists(self):
        """Test last_name attribute exists."""
        self.assertTrue(hasattr(User(), 'last_name'))

    def test_kwargs_init(self):
        """Test User initialized with kwargs."""
        u = User(
            email='a@b.c', password='pwd',
            first_name='John', last_name='Doe')
        self.assertEqual(u.email, 'a@b.c')
        self.assertEqual(u.first_name, 'John')

    def test_str_format(self):
        """Test User string format."""
        self.assertIn('[User]', str(User()))

    def test_to_dict_class(self):
        """Test to_dict class name."""
        self.assertEqual(User().to_dict()['__class__'], 'User')


if __name__ == '__main__':
    unittest.main()
