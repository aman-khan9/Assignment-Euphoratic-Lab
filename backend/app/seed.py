"""
Seed data for the dishes database.

Contains 30 realistic dishes (Indian + International cuisine) with
publicly available food images from Unsplash.
"""

from sqlalchemy.orm import Session
from app.models.dish import Dish

SEED_DISHES = [
    {
        "dishName": "Butter Chicken",
        "imageUrl": "https://images.unsplash.com/photo-1603894584373-5ac82b2ae398?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Paneer Tikka",
        "imageUrl": "https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Chicken Biryani",
        "imageUrl": "https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Masala Dosa",
        "imageUrl": "https://images.unsplash.com/photo-1630383249896-424e482df921?w=600&h=400&fit=crop",
        "isPublished": False,
    },
    {
        "dishName": "Chole Bhature",
        "imageUrl": "https://images.unsplash.com/photo-1626132647523-66f5bf380027?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Palak Paneer",
        "imageUrl": "https://images.unsplash.com/photo-1645177628172-a94c1f96e6db?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Tandoori Chicken",
        "imageUrl": "https://images.unsplash.com/photo-1599487488170-d11ec9c172f0?w=600&h=400&fit=crop",
        "isPublished": False,
    },
    {
        "dishName": "Samosa",
        "imageUrl": "https://images.unsplash.com/photo-1601050690597-df0568f70950?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Dal Makhani",
        "imageUrl": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Gulab Jamun",
        "imageUrl": "https://images.unsplash.com/photo-1666190020241-a4eb21a057be?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Margherita Pizza",
        "imageUrl": "https://images.unsplash.com/photo-1604382355076-af4b0eb60143?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Sushi Platter",
        "imageUrl": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600&h=400&fit=crop",
        "isPublished": False,
    },
    {
        "dishName": "Pad Thai",
        "imageUrl": "https://images.unsplash.com/photo-1559314809-0d155014e29e?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Tacos Al Pastor",
        "imageUrl": "https://images.unsplash.com/photo-1551504734-5ee1c4a1479b?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Tonkotsu Ramen",
        "imageUrl": "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Caesar Salad",
        "imageUrl": "https://images.unsplash.com/photo-1546793665-c74683f339c1?w=600&h=400&fit=crop",
        "isPublished": False,
    },
    {
        "dishName": "Fish and Chips",
        "imageUrl": "https://images.unsplash.com/photo-1579208030886-b1715a638709?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Kung Pao Chicken",
        "imageUrl": "https://images.unsplash.com/photo-1525755662778-989d0524087e?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Beef Burger",
        "imageUrl": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Tiramisu",
        "imageUrl": "https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=600&h=400&fit=crop",
        "isPublished": False,
    },
    {
        "dishName": "Tom Yum Soup",
        "imageUrl": "https://images.unsplash.com/photo-1548943487-a2e4e43b4853?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Falafel Wrap",
        "imageUrl": "https://images.unsplash.com/photo-1529006557810-274b9b2fc783?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Pasta Carbonara",
        "imageUrl": "https://images.unsplash.com/photo-1612874742237-6526221588e3?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Greek Salad",
        "imageUrl": "https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?w=600&h=400&fit=crop",
        "isPublished": False,
    },
    {
        "dishName": "Chicken Shawarma",
        "imageUrl": "https://images.unsplash.com/photo-1561651823-34feb02250e4?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Dim Sum",
        "imageUrl": "https://images.unsplash.com/photo-1496116218417-1a781b1c416c?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Panna Cotta",
        "imageUrl": "https://images.unsplash.com/photo-1488477181946-6428a0291777?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Hyderabadi Biryani",
        "imageUrl": "https://images.unsplash.com/photo-1589302168068-964664d93dc0?w=600&h=400&fit=crop",
        "isPublished": False,
    },
    {
        "dishName": "Chocolate Lava Cake",
        "imageUrl": "https://images.unsplash.com/photo-1624353365286-3f8d62daad51?w=600&h=400&fit=crop",
        "isPublished": True,
    },
    {
        "dishName": "Vada Pav",
        "imageUrl": "https://images.unsplash.com/photo-1606491956689-2ea866880049?w=600&h=400&fit=crop",
        "isPublished": True,
    },
]


def seed_dishes(db: Session) -> int:
    """Seed the database with initial dish data if the table is empty.

    Returns:
        Number of dishes inserted, or 0 if the table already has data.
    """
    existing_count = db.query(Dish).count()
    if existing_count > 0:
        return 0

    for dish_data in SEED_DISHES:
        dish = Dish(**dish_data)
        db.add(dish)

    db.commit()
    return len(SEED_DISHES)
