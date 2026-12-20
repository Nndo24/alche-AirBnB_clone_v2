#!/usr/bin/python3
"""Defines BaseModel class for hbnb clone."""
import uuid
from datetime import datetime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, String, DateTime
import models

Base = declarative_base()


class BaseModel:
    """Base class for all hbnb models."""
    id = Column(String(60), primary_key=True, nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    def __init__(self, *args, **kwargs):
        """Initialize BaseModel instance."""
        if kwargs:
            for key, value in kwargs.items():
                if key == "__class__":
                    continue
                if key == "_sa_instance_state":
                    continue
                if key in ("created_at", "updated_at"):
                    if isinstance(value, str):
                        try:
                            value = datetime.strptime(
                                value, "%Y-%m-%dT%H:%M:%S.%f"
                            )
                        except ValueError:
                            value = datetime.strptime(
                                value, "%Y-%m-%dT%H:%M:%S"
                            )
                    setattr(self, key, value)
                else:
                    setattr(self, key, value)
            if "id" not in kwargs:
                self.id = str(uuid.uuid4())
            if "created_at" not in kwargs:
                self.created_at = datetime.now()
            if "updated_at" not in kwargs:
                self.updated_at = datetime.now()
        else:
            self.id = str(uuid.uuid4())
            self.created_at = datetime.now()
            self.updated_at = datetime.now()

    def __str__(self):
        """Return string representation."""
        d = self.__dict__.copy()
        d.pop("_sa_instance_state", None)
        return "[{}] ({}) {}".format(
            self.__class__.__name__, self.id, d
        )

    def save(self):
        """Update updated_at and save to storage."""
        self.updated_at = datetime.now()
        models.storage.new(self)
        models.storage.save()

    def to_dict(self):
        """Return dictionary representation."""
        d = self.__dict__.copy()
        d.pop("_sa_instance_state", None)
        d["__class__"] = self.__class__.__name__
        d["created_at"] = self.created_at.isoformat()
        d["updated_at"] = self.updated_at.isoformat()
        return d

    def delete(self):
        """Delete instance from storage."""
        models.storage.delete(self)
