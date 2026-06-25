"""Dish SQLAlchemy model."""

from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base


class Dish(Base):
    """Represents a dish in the database.

    Attributes:
        dishId: Unique identifier (auto-incremented primary key).
        dishName: Name of the dish.
        imageUrl: URL to the dish image.
        isPublished: Whether the dish is currently published.
    """

    __tablename__ = "dishes"

    dishId = Column(Integer, primary_key=True, index=True, autoincrement=True)
    dishName = Column(String(255), nullable=False)
    imageUrl = Column(String(500), nullable=False)
    isPublished = Column(Boolean, default=True, nullable=False)

    def to_dict(self) -> dict:
        """Convert model to dictionary for JSON serialization."""
        return {
            "dishId": self.dishId,
            "dishName": self.dishName,
            "imageUrl": self.imageUrl,
            "isPublished": self.isPublished,
        }
