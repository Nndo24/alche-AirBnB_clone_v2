#!/usr/bin/python3
"""FileStorage module for hbnb clone."""
import json
from models.base_model import BaseModel
from models.user import User
from models.state import State
from models.city import City
from models.amenity import Amenity
from models.place import Place
from models.review import Review


class FileStorage:
    """Manage storage in JSON file."""
    __file_path = 'file.json'
    __objects = {}

    def all(self, cls=None):
        """Return dictionary of objects, optionally filtered."""
        classes = {
            'BaseModel': BaseModel, 'User': User, 'State': State,
            'City': City, 'Amenity': Amenity, 'Place': Place,
            'Review': Review
        }
        if cls is None:
            return FileStorage.__objects
        if isinstance(cls, str):
            cls = classes.get(cls)
        if cls is None:
            return {}
        return {
            key: value for key, value in FileStorage.__objects.items()
            if isinstance(value, cls)
        }

    def new(self, obj):
        """Add new object to storage."""
        key = "{}.{}".format(obj.__class__.__name__, obj.id)
        FileStorage.__objects[key] = obj

    def save(self):
        """Save storage dictionary to file."""
        temp = {}
        for key, value in FileStorage.__objects.items():
            temp[key] = value.to_dict()
        with open(FileStorage.__file_path, 'w') as f:
            json.dump(temp, f)

    def reload(self):
        """Load storage dictionary from file."""
        classes = {
            'BaseModel': BaseModel, 'User': User, 'State': State,
            'City': City, 'Amenity': Amenity, 'Place': Place,
            'Review': Review
        }
        try:
            with open(FileStorage.__file_path, 'r') as f:
                temp = json.load(f)
            for key, value in temp.items():
                cls_name = value.get('__class__')
                if cls_name in classes:
                    self.new(classes[cls_name](**value))
        except FileNotFoundError:
            pass

    def delete(self, obj=None):
        """Delete obj from __objects if present."""
        if obj is not None:
            key = "{}.{}".format(obj.__class__.__name__, obj.id)
            if key in FileStorage.__objects:
                del FileStorage.__objects[key]

    def close(self):
        """Call reload() method for deserializing JSON file."""
        self.reload()
