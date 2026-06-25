"""Pydantic schemas for Dish API request/response models."""

from pydantic import BaseModel


class DishResponse(BaseModel):
    """Schema for dish data returned by the API."""

    dishId: int
    dishName: str
    imageUrl: str
    isPublished: bool

    model_config = {"from_attributes": True}


class DishToggleResponse(BaseModel):
    """Schema for the response after toggling a dish's published status."""

    dishId: int
    dishName: str
    imageUrl: str
    isPublished: bool
    message: str

    model_config = {"from_attributes": True}


class DishListResponse(BaseModel):
    """Schema for the list of all dishes."""

    dishes: list[DishResponse]
    total: int
