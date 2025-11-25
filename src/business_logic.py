"""
Business logic module for testing complex scenarios.
"""
from typing import List, Dict, Optional
from .models import User, Product, Order


class UserService:
    """Service for user-related business logic."""
    
    def __init__(self):
        self.users: Dict[int, User] = {}
        self._next_id = 1
    
    def create_user(self, username: str, email: str, age: int) -> User:
        """Create a new user."""
        if not username or not email:
            raise ValueError("Username and email are required")
        
        if age < 0:
            raise ValueError("Age cannot be negative")
        
        user = User(id=self._next_id, username=username, email=email, age=age)
        self.users[self._next_id] = user
        self._next_id += 1
        return user
    
    def get_user(self, user_id: int) -> Optional[User]:
        """Get user by ID."""
        return self.users.get(user_id)
    
    def update_user(self, user_id: int, **kwargs) -> Optional[User]:
        """Update user attributes."""
        user = self.users.get(user_id)
        if not user:
            return None
        
        for key, value in kwargs.items():
            if hasattr(user, key):
                setattr(user, key, value)
        return user
    
    def delete_user(self, user_id: int) -> bool:
        """Delete user."""
        if user_id in self.users:
            del self.users[user_id]
            return True
        return False
    
    def get_active_users(self) -> List[User]:
        """Get all active users."""
        return [u for u in self.users.values() if u.is_active]
    
    def get_adult_users(self) -> List[User]:
        """Get all adult users (18+)."""
        return [u for u in self.users.values() if u.is_adult()]


class ProductService:
    """Service for product-related business logic."""
    
    def __init__(self):
        self.products: Dict[int, Product] = {}
        self._next_id = 1
    
    def add_product(self, name: str, price: float, stock: int, category: str) -> Product:
        """Add a new product."""
        if not name:
            raise ValueError("Product name is required")
        
        if price < 0:
            raise ValueError("Price cannot be negative")
        
        if stock < 0:
            raise ValueError("Stock cannot be negative")
        
        product = Product(id=self._next_id, name=name, price=price, 
                         stock=stock, category=category)
        self.products[self._next_id] = product
        self._next_id += 1
        return product
    
    def get_product(self, product_id: int) -> Optional[Product]:
        """Get product by ID."""
        return self.products.get(product_id)
    
    def update_stock(self, product_id: int, quantity: int) -> bool:
        """Update product stock."""
        product = self.products.get(product_id)
        if not product:
            return False
        
        product.stock += quantity
        if product.stock < 0:
            product.stock = 0
        return True
    
    def get_available_products(self) -> List[Product]:
        """Get all products in stock."""
        return [p for p in self.products.values() if p.is_available()]
    
    def get_products_by_category(self, category: str) -> List[Product]:
        """Get products by category."""
        return [p for p in self.products.values() if p.category == category]


class OrderService:
    """Service for order-related business logic."""
    
    def __init__(self, user_service: UserService, product_service: ProductService):
        self.user_service = user_service
        self.product_service = product_service
        self.orders: Dict[int, Order] = {}
        self._next_id = 1
    
    def create_order(self, user_id: int, product_id: int, quantity: int) -> Order:
        """Create a new order."""
        user = self.user_service.get_user(user_id)
        if not user:
            raise ValueError("User not found")
        
        if not user.is_active:
            raise ValueError("User is not active")
        
        product = self.product_service.get_product(product_id)
        if not product:
            raise ValueError("Product not found")
        
        if product.stock < quantity:
            raise ValueError("Insufficient stock")
        
        total_price = product.price * quantity
        order = Order(id=self._next_id, user_id=user_id, product_id=product_id,
                     quantity=quantity, total_price=total_price)
        
        # Update product stock
        self.product_service.update_stock(product_id, -quantity)
        
        self.orders[self._next_id] = order
        self._next_id += 1
        return order
    
    def get_order(self, order_id: int) -> Optional[Order]:
        """Get order by ID."""
        return self.orders.get(order_id)
    
    def cancel_order(self, order_id: int) -> bool:
        """Cancel an order."""
        order = self.orders.get(order_id)
        if not order or not order.can_be_cancelled():
            return False
        
        # Return stock
        self.product_service.update_stock(order.product_id, order.quantity)
        order.status = 'cancelled'
        return True
    
    def get_user_orders(self, user_id: int) -> List[Order]:
        """Get all orders for a user."""
        return [o for o in self.orders.values() if o.user_id == user_id]
    
    def calculate_total_revenue(self) -> float:
        """Calculate total revenue from all completed orders."""
        return sum(o.total_price for o in self.orders.values() 
                  if o.status == 'completed')
