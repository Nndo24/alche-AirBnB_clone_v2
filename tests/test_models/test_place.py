#!/usr/bin/python3
"""Unit tests for Place."""
import unittest
import os
from models import storage
from models.state import State
from models.city import City
from models.user import User
from models.place import Place


class TestPlace(unittest.TestCase):
    """Tests for Place class."""

    def tearDown(self):
        """Clean up."""
        for cls in (Place, City, State, User):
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
        """Test Place instance."""
        self.assertIsInstance(Place(), Place)

    def test_city_id_exists(self):
        """Test city_id exists."""
        self.assertTrue(hasattr(Place(), "city_id"))

    def test_user_id_exists(self):
        """Test user_id exists."""
        self.assertTrue(hasattr(Place(), "user_id"))

    def test_name_exists(self):
        """Test name exists."""
        self.assertTrue(hasattr(Place(), "name"))

    def test_description_exists(self):
        """Test description exists."""
        self.assertTrue(hasattr(Place(), "description"))

    def test_numbers_exist(self):
        """Test numeric attrs."""
        p = Place()
        self.assertTrue(hasattr(p, "number_rooms"))
        self.assertTrue(hasattr(p, "number_bathrooms"))

    def test_save_place(self):
        """Test save Place with valid parents."""
        s = State(name="S")
        s.save()
        c = City(state_id=s.id, name="C")
        c.save()
        u = User(email="a@b.c", password="p")
        u.save()
        p = Place(city_id=c.id, user_id=u.id, name="House")
        p.save()
        self.assertIn("Place." + p.id, storage.all())

    def test_to_dict_class(self):
        """Test to_dict class."""
        self.assertEqual(
            Place().to_dict()["__class__"], "Place")


if __name__ == "__main__":
    unittest.main()
