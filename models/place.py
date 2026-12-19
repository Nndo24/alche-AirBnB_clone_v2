#!/usr/bin/python3
"""Place module for hbnb clone."""
from os import getenv
from sqlalchemy import (
    Column, String, Integer, Float, ForeignKey, Table)
from sqlalchemy.orm import relationship
from models.base_model import BaseModel, Base

place_amenity = Table(
    'place_amenity', Base.metadata,
    Column('place_id', String(60), ForeignKey('places.id'),
           primary_key=True, nullable=False),
    Column('amenity_id', String(60), ForeignKey('amenities.id'),
           primary_key=True, nullable=False)
)


class Place(BaseModel, Base):
    """Represent a place."""
    __tablename__ = 'places'
    city_id = Column(
        String(60), ForeignKey('cities.id'), nullable=False)
    user_id = Column(
        String(60), ForeignKey('users.id'), nullable=False)
    name = Column(String(128), nullable=False)
    description = Column(String(1024), nullable=True)
    number_rooms = Column(Integer, nullable=False, default=0)
    number_bathrooms = Column(Integer, nullable=False, default=0)
    max_guest = Column(Integer, nullable=False, default=0)
    price_by_night = Column(Integer, nullable=False, default=0)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)

    if getenv('HBNB_TYPE_STORAGE') == 'db':
        reviews = relationship(
            'Review', backref='place',
            cascade='all, delete, delete-orphan')
        amenities = relationship(
            'Amenity', secondary=place_amenity,
            back_populates='place_amenities', viewonly=False)
    else:
        def __init__(self, *args, **kwargs):
            """Initialize Place for FileStorage."""
            super().__init__(*args, **kwargs)
            if 'amenity_ids' not in kwargs:
                self.amenity_ids = []

        @property
        def reviews(self):
            """Getter reviews for FileStorage."""
            from models import storage
            from models.review import Review
            all_reviews = storage.all(Review)
            return [
                review for review in all_reviews.values()
                if review.place_id == self.id
            ]

        @property
        def amenities(self):
            """Getter amenities for FileStorage."""
            from models import storage
            from models.amenity import Amenity
            all_amenities = storage.all(Amenity)
            return [
                amenity for amenity in all_amenities.values()
                if amenity.id in self.amenity_ids
            ]

        @amenities.setter
        def amenities(self, obj):
            """Setter amenities for FileStorage."""
            from models.amenity import Amenity
            if isinstance(obj, Amenity):
                if obj.id not in self.amenity_ids:
                    self.amenity_ids.append(obj.id)
