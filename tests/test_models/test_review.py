#!/usr/bin/python3
"""Unit tests for Review."""
import unittest
from models.review import Review


class TestReview(unittest.TestCase):
    """Tests for Review class."""

    def test_instantiation(self):
        """Test Review instance."""
        self.assertIsInstance(Review(), Review)

    def test_text_attr(self):
        """Test default text."""
        self.assertEqual(Review().text, '')

    def test_place_id_attr(self):
        """Test default place_id."""
        self.assertEqual(Review().place_id, '')

    def test_user_id_attr(self):
        """Test default user_id."""
        self.assertEqual(Review().user_id, '')

    def test_set_text(self):
        """Test setting text."""
        r = Review()
        r.text = 'Amazing place'
        self.assertEqual(r.text, 'Amazing place')


if __name__ == '__main__':
    unittest.main()
