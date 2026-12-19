#!/usr/bin/python3
"""Unit tests for User."""
import unittest
from models.user import User


class TestUser(unittest.TestCase):
    """Tests for User class."""

    def test_instantiation(self):
        """Test User instance."""
        self.assertIsInstance(User(), User)

    def test_email_attr(self):
        """Test default email."""
        self.assertEqual(User().email, '')

    def test_password_attr(self):
        """Test default password."""
        self.assertEqual(User().password, '')

    def test_first_name_attr(self):
        """Test default first_name."""
        self.assertEqual(User().first_name, '')

    def test_last_name_attr(self):
        """Test default last_name."""
        self.assertEqual(User().last_name, '')


if __name__ == '__main__':
    unittest.main()
