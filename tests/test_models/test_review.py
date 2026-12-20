#!/usr/bin/python3
"""Unit tests for Review."""
import unittest
import os
from models import storage
from models.state import State
from models.city import City
from models.user import User
from models.place import Place
from models.review import Review


class TestReview(unittest.TestCase):
    """Tests for Review class."""

    def tearDown(self):
        """Clean up."""
        for cls in (Review, Place, City, State, User):
            for obj in list(storage.all(cls).values()):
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
        """Test Review instance."""
        self.assertIsInstance(Review(), Review)

    def test_text_exists(self):
        """Test text exists."""
        self.assertTrue(hasattr(Review(), "text"))

    def test_place_id_exists(self):
        """Test place_id exists."""
        self.assertTrue(hasattr(Review(), "place_id"))

    def test_user_id_exists(self):
        """Test user_id exists."""
        self.assertTrue(hasattr(Review(), "user_id"))

    def test_save_review(self):
        """Test save Review with valid parents."""
        s = State(name="S")
        s.save()
        c = City(state_id=s.id, name="C")
        c.save()
        u = User(email="a@b.c", password="p")
        u.save()
        p = Place(city_id=c.id, user_id=u.id, name="House")
        p.save()
        r = Review(
            place_id=p.id, user_id=u.id, text="Great")
        r.save()
        self.assertIn("Review." + r.id, storage.all())


if __name__ == "__main__":
    unittest.main()
