#!/usr/bin/python3
"""Unit tests for Review."""
import unittest
from models.review import Review


class TestReview(unittest.TestCase):
    """Tests for Review class."""

    def test_instantiation(self):
        """Test Review instance."""
        self.assertIsInstance(Review(), Review)

    def test_text_exists(self):
        """Test text exists."""
        self.assertTrue(hasattr(Review(), 'text'))

    def test_place_id_exists(self):
        """Test place_id exists."""
        self.assertTrue(hasattr(Review(), 'place_id'))

    def test_user_id_exists(self):
        """Test user_id exists."""
        self.assertTrue(hasattr(Review(), 'user_id'))

    def test_set_text(self):
        """Test setting text."""
        r = Review()
        r.text = 'Amazing place'
        self.assertEqual(r.text, 'Amazing place')

    def test_kwargs_text(self):
        """Test Review with kwargs."""
        self.assertEqual(Review(text='Good').text, 'Good')

    def test_to_dict_class(self):
        """Test Review to_dict class."""
        self.assertEqual(
            Review().to_dict()['__class__'], 'Review')


if __name__ == '__main__':
    unittest.main()
