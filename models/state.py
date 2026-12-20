#!/usr/bin/python3
"""Defines State class."""
from os import getenv
from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from models.base_model import BaseModel, Base


class State(BaseModel, Base):
    """Represents a state."""
    __tablename__ = "states"
    name = Column(String(128), nullable=False)

    if getenv("HBNB_TYPE_STORAGE") == "db":
        cities = relationship(
            "City", backref="state",
            cascade="all, delete-orphan")
    else:
        @property
        def cities(self):
            """Return list of City instances linked to State."""
            from models import storage
            from models.city import City
            all_cities = storage.all(City).values()
            return [
                city for city in all_cities
                if city.state_id == self.id
            ]
