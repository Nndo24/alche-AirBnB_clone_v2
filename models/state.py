#!/usr/bin/python3
"""State module for hbnb clone."""
from os import getenv
from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from models.base_model import BaseModel, Base


class State(BaseModel, Base):
    """Represent a state."""
    __tablename__ = 'states'
    name = Column(String(128), nullable=False)

    if getenv('HBNB_TYPE_STORAGE') == 'db':
        cities = relationship(
            'City', backref='state',
            cascade='all, delete, delete-orphan')
    else:
        @property
        def cities(self):
            """Return list of City instances linked to this State."""
            from models import storage
            from models.city import City
            all_cities = storage.all(City)
            return [
                city for city in all_cities.values()
                if city.state_id == self.id
            ]
