"""
Database Schemas

Define your MongoDB collection schemas here using Pydantic models.
These schemas are used for data validation in your application.

Each Pydantic model represents a collection in your database.
Model name is converted to lowercase for the collection name:
- User -> "user" collection
- Product -> "product" collection
- BlogPost -> "blogs" collection
"""

from pydantic import BaseModel, Field
from typing import Optional

# Example schemas (replace with your own):

class User(BaseModel):
    """
    Users collection schema
    Collection name: "user" (lowercase of class name)
    """
    name: str = Field(..., description="Full name")
    email: str = Field(..., description="Email address")
    address: str = Field(..., description="Address")
    age: Optional[int] = Field(None, ge=0, le=120, description="Age in years")
    is_active: bool = Field(True, description="Whether user is active")

class Product(BaseModel):
    """
    Products collection schema
    Collection name: "product" (lowercase of class name)
    """
    title: str = Field(..., description="Product title")
    description: Optional[str] = Field(None, description="Product description")
    price: float = Field(..., ge=0, description="Price in dollars")
    category: str = Field(..., description="Product category")
    in_stock: bool = Field(True, description="Whether product is in stock")

# Inventory management schema
class InventoryItem(BaseModel):
    """
    Inventory items collection schema
    Collection name: "inventoryitem" (lowercase of class name)
    """
    name: str = Field(..., description="Item name")
    sku: Optional[str] = Field(None, description="Stock keeping unit / identifier")
    category: Optional[str] = Field(None, description="Category or type")
    quantity: int = Field(0, ge=0, description="Available stock quantity")
    unit_cost: Optional[float] = Field(0, ge=0, description="Cost per unit")
    location: Optional[str] = Field(None, description="Shelf/bin/location notes")
    notes: Optional[str] = Field(None, description="Extra notes")
    low_stock_threshold: Optional[int] = Field(0, ge=0, description="When at or below this, item is considered low stock")
