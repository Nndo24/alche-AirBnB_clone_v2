#!/usr/bin/python3
"""BaseModel module for hbnb clone."""
import uuid
from datetime import datetime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, String, DateTime

Base = declarative_base()


class BaseModel:
    """Base class for all hbnb models."""
    id = Column(String(60), primary_key=True, nullable=False)
    created_at = Column(
        DateTime, nullable=False, default=datetime.utcnow())
    updated_at = Column(
        DateTime, nullable=False, default=datetime.utcnow())

    def __init__(self, *args, **kwargs):
        """Instantiate a new model."""
        if not kwargs:
            self.id = str(uuid.uuid4())
            self.created_at = datetime.now()
            self.updated_at = datetime.now()
        else:
            if 'id' not in kwargs:
                kwargs['id'] = str(uuid.uuid4())
            for key in ('created_at', 'updated_at'):
                if key not in kwargs:
                    kwargs[key] = datetime.now()
                elif isinstance(kwargs[key], str):
                    try:
                        kwargs[key] = datetime.strptime(
                            kwargs[key], '%Y-%m-%dT%H:%M:%S.%f')
                    except ValueError:
                        kwargs[key] = datetime.strptime(
                            kwargs[key], '%Y-%m-%dT%H:%M:%S')
            kwargs.pop('__class__', None)
            self.__dict__.update(kwargs)

    def __str__(self):
        """Return string representation."""
        cls = self.__class__.__name__
        return '[{}] ({}) {}'.format(cls, self.id, self.__dict__)

    def save(self):
        """Update updated_at and save to storage."""
        from models import storage
        self.updated_at = datetime.now()
        storage.new(self)
        storage.save()

    def to_dict(self):
        """Return dictionary representation."""
        dictionary = {}
        dictionary.update(self.__dict__)
        dictionary['__class__'] = self.__class__.__name__
        dictionary['created_at'] = self.created_at.isoformat()
        dictionary['updated_at'] = self.updated_at.isoformat()
        dictionary.pop('_sa_instance_state', None)
        return dictionary

    def delete(self):
        """Delete current instance from storage."""
        from models import storage
        storage.delete(self)
