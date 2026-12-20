#!/usr/bin/python3
"""Unit tests for Amenity."""
import unittest
import os
from models import storage
from models.amenity import Amenity


class TestAmenity(unittest.TestCase):
    """Tests for Amenity class."""

    def tearDown(self):
        """Clean up."""
        for obj in list(storage.all(Amenity).values()):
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
        """Test Amenity instance."""
        self.assertIsInstance(Amenity(), Amenity)

    def test_name_exists(self):
        """Test name exists."""
        self.assertTrue(hasattr(Amenity(), "name"))

    def test_set_name(self):
        """Test set name."""
        a = Amenity()
        a.name = "Wifi"
        self.assertEqual(a.name, "Wifi")

    def test_save_amenity(self):
        """Test save Amenity."""
        a = Amenity(name="TV")
        a.save()
        self.assertIn("Amenity." + a.id, storage.all())

    def test_str(self):
        """Test str."""
        self.assertIn("[Amenity]", str(Amenity()))


if __name__ == "__main__":
    unittest.main()
