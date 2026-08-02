from sqlalchemy import Column, Integer, String, Text, Float, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Studio(Base):
    __tablename__ = "studios"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    city = Column(String, index=True, nullable=False)
    address = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    hourly_rate = Column(Float, nullable=False)
    gear = Column(Text, nullable=True)
    rating = Column(Float, default=5.0)

    bookings = relationship("Booking", back_populates="studio")
    reviews = relationship("Review", back_populates="studio")

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String, default="artist")
    genres = Column(String, nullable=True)

    bookings = relationship("Booking", back_populates="user")
    reviews = relationship("Review", back_populates="user")

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    studio_id = Column(Integer, ForeignKey("studios.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    user_name = Column(String, nullable=False)
    date_time = Column(String, nullable=False)
    hours = Column(Integer, default=1)
    total_price = Column(Float, default=0.0)
    status = Column(String, default="confirmed")

    studio = relationship("Studio", back_populates="bookings")
    user = relationship("User", back_populates="bookings")

class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    studio_id = Column(Integer, ForeignKey("studios.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    user_name = Column(String, nullable=False)
    rating = Column(Float, nullable=False)
    comment = Column(Text, nullable=True)

    studio = relationship("Studio", back_populates="reviews")
    user = relationship("User", back_populates="reviews")
