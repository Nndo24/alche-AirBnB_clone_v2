#!/usr/bin/python3
"""Unit tests for User."""
import unittest
import os
from models import storage
from models.user import User


class TestUser(unittest.TestCase):
    """Tests for User class."""

    def tearDown(self):
        """Clean up."""
        for obj in list(storage.all(User).values()):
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
        """Test User instance."""
        self.assertIsInstance(User(), User)

    def test_email_attr_exists(self):
        """Test email exists."""
        self.assertTrue(hasattr(User(), "email"))

    def test_password_attr_exists(self):
        """Test password exists."""
        self.assertTrue(hasattr(User(), "password"))

    def test_first_name_exists(self):
        """Test first_name exists."""
        self.assertTrue(hasattr(User(), "first_name"))

    def test_last_name_exists(self):
        """Test last_name exists."""
        self.assertTrue(hasattr(User(), "last_name"))

    def test_save_user(self):
        """Test saving User."""
        u = User(email="a@b.c", password="pwd")
        u.save()
        self.assertIn("User." + u.id, storage.all())


if __name__ == "__main__":
    unittest.main()
