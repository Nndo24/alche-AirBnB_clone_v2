#!/usr/bin/python3
"""Defines FileStorage class for JSON serialization."""
import json
from models.base_model import BaseModel
from models.user import User
from models.state import State
from models.city import City
from models.amenity import Amenity
from models.place import Place
from models.review import Review


class FileStorage:
    """Serialize instances to JSON and deserialize back."""
    __file_path = "file.json"
    __objects = {}

    def all(self, cls=None):
        """Return dict of objects, optionally filtered by class."""
        if cls is None:
            return FileStorage.__objects
        classes = {
            "BaseModel": BaseModel,
            "User": User,
            "State": State,
            "City": City,
            "Amenity": Amenity,
            "Place": Place,
            "Review": Review,
        }
        if isinstance(cls, str):
            cls = classes.get(cls)
        if cls is None:
            return {}
        return {
            k: v for k, v in FileStorage.__objects.items()
            if isinstance(v, cls)
        }

    def new(self, obj):
        """Add obj to __objects."""
        key = "{}.{}".format(obj.__class__.__name__, obj.id)
        FileStorage.__objects[key] = obj

    def save(self):
        """Serialize __objects to JSON file."""
        data = {}
        for key, obj in FileStorage.__objects.items():
            data[key] = obj.to_dict()
        with open(FileStorage.__file_path, "w", encoding="utf-8") as f:
            json.dump(data, f)

    def reload(self):
        """Deserialize JSON file to __objects if it exists."""
        classes = {
            "BaseModel": BaseModel,
            "User": User,
            "State": State,
            "City": City,
            "Amenity": Amenity,
            "Place": Place,
            "Review": Review,
        }
        try:
            with open(FileStorage.__file_path, "r",
                      encoding="utf-8") as f:
                data = json.load(f)
            for key, value in data.items():
                cls_name = value.get("__class__")
                if cls_name in classes:
                    self.new(classes[cls_name](**value))
        except FileNotFoundError:
            pass

    def delete(self, obj=None):
        """Delete obj from __objects if present."""
        if obj is not None:
            key = "{}.{}".format(obj.__class__.__name__, obj.id)
            FileStorage.__objects.pop(key, None)

    def close(self):
        """Call reload() to deserialize JSON file."""
        self.reload()
