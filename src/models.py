"""
Data models for testing with databases and factories.
"""
from datetime import datetime
from typing import Optional


class User:
    """User model."""
    
    def __init__(self, id: Optional[int] = None, username: str = "", 
                 email: str = "", age: int = 0, is_active: bool = True,
                 created_at: Optional[datetime] = None):
        self.id = id
        self.username = username
        self.email = email
        self.age = age
        self.is_active = is_active
        self.created_at = created_at or datetime.now()
    
    def __repr__(self):
        return f"User(id={self.id}, username='{self.username}', email='{self.email}')"
    
    def to_dict(self):
        """Convert user to dictionary."""
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'age': self.age,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def is_adult(self):
        """Check if user is 18 or older."""
        return self.age >= 18
    
    def validate_email(self):
        """Validate email format."""
        return '@' in self.email and '.' in self.email


class Product:
    """Product model."""
    
    def __init__(self, id: Optional[int] = None, name: str = "", 
                 price: float = 0.0, stock: int = 0, category: str = ""):
        self.id = id
        self.name = name
        self.price = price
        self.stock = stock
        self.category = category
    
    def __repr__(self):
        return f"Product(id={self.id}, name='{self.name}', price={self.price})"
    
    def to_dict(self):
        """Convert product to dictionary."""
        return {
            'id': self.id,
            'name': self.name,
            'price': self.price,
            'stock': self.stock,
            'category': self.category
        }
    
    def is_available(self):
        """Check if product is in stock."""
        return self.stock > 0
    
    def apply_discount(self, percentage: float):
        """Apply discount to product price."""
        if not 0 <= percentage <= 100:
            raise ValueError("Discount percentage must be between 0 and 100")
        self.price = self.price * (1 - percentage / 100)
        return self.price


class Order:
    """Order model."""
    
    def __init__(self, id: Optional[int] = None, user_id: int = 0,
                 product_id: int = 0, quantity: int = 1, 
                 total_price: float = 0.0, status: str = "pending"):
        self.id = id
        self.user_id = user_id
        self.product_id = product_id
        self.quantity = quantity
        self.total_price = total_price
        self.status = status
        self.created_at = datetime.now()
    
    def __repr__(self):
        return f"Order(id={self.id}, user_id={self.user_id}, total={self.total_price})"
    
    def to_dict(self):
        """Convert order to dictionary."""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'product_id': self.product_id,
            'quantity': self.quantity,
            'total_price': self.total_price,
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }
    
    def calculate_total(self, product_price: float):
        """Calculate total price based on quantity."""
        self.total_price = product_price * self.quantity
        return self.total_price
    
    def can_be_cancelled(self):
        """Check if order can be cancelled."""
        return self.status in ['pending', 'processing']
    
    def mark_as_completed(self):
        """Mark order as completed."""
        if self.status == 'shipped':
            self.status = 'completed'
            return True
        return False
