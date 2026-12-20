#!/usr/bin/python3
"""Unit tests for BaseModel."""
import unittest
import os
from datetime import datetime
from models.base_model import BaseModel


class TestBaseModel(unittest.TestCase):
    """Tests for BaseModel."""

    def setUp(self):
        """Create BaseModel."""
        self.model = BaseModel()
        self.model.name = "My_First_Model"
        self.model.my_number = 89

    def tearDown(self):
        """Clean up file.json if created."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_id_is_str(self):
        """Test id is string."""
        self.assertIsInstance(self.model.id, str)

    def test_created_at_datetime(self):
        """Test created_at is datetime."""
        self.assertIsInstance(self.model.created_at, datetime)

    def test_updated_at_datetime(self):
        """Test updated_at is datetime."""
        self.assertIsInstance(self.model.updated_at, datetime)

    def test_str_format(self):
        """Test string representation."""
        expected = "[BaseModel] ({}) {}".format(
            self.model.id, self.model.__dict__)
        self.assertEqual(str(self.model), expected)

    @unittest.skipIf(
        os.getenv("HBNB_TYPE_STORAGE") == "db",
        "BaseModel not mapped in DB mode")
    def test_save_updates_updated_at(self):
        """Test save updates updated_at."""
        old = self.model.updated_at
        self.model.save()
        self.assertGreaterEqual(self.model.updated_at, old)

    def test_to_dict_class(self):
        """Test to_dict class."""
        d = self.model.to_dict()
        self.assertEqual(d["__class__"], "BaseModel")

    def test_to_dict_id(self):
        """Test to_dict id."""
        d = self.model.to_dict()
        self.assertEqual(d["id"], self.model.id)

    def test_to_dict_iso(self):
        """Test to_dict ISO strings."""
        d = self.model.to_dict()
        self.assertIsInstance(d["created_at"], str)
        self.assertIsInstance(d["updated_at"], str)

    def test_init_from_dict_id(self):
        """Test init from dict id."""
        d = self.model.to_dict()
        new = BaseModel(**d)
        self.assertEqual(new.id, self.model.id)

    def test_init_from_dict_datetime(self):
        """Test init from dict datetime."""
        d = self.model.to_dict()
        new = BaseModel(**d)
        self.assertIsInstance(new.created_at, datetime)

    def test_init_from_dict_extra(self):
        """Test init from dict extra attr."""
        d = self.model.to_dict()
        new = BaseModel(**d)
        self.assertEqual(new.name, "My_First_Model")

    def test_init_no_kwargs(self):
        """Test init without kwargs."""
        model = BaseModel()
        self.assertIsInstance(model.id, str)


if __name__ == "__main__":
    unittest.main()
