"""
Database utilities using SQLAlchemy with in-memory SQLite.
"""
from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime

Base = declarative_base()


class UserDB(Base):
    """SQLAlchemy User model."""
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    age = Column(Integer)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    
    orders = relationship("OrderDB", back_populates="user")
    
    def __repr__(self):
        return f"<UserDB(id={self.id}, username='{self.username}')>"


class ProductDB(Base):
    """SQLAlchemy Product model."""
    __tablename__ = 'products'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
    stock = Column(Integer, default=0)
    category = Column(String(50))
    
    orders = relationship("OrderDB", back_populates="product")
    
    def __repr__(self):
        return f"<ProductDB(id={self.id}, name='{self.name}', price={self.price})>"


class OrderDB(Base):
    """SQLAlchemy Order model."""
    __tablename__ = 'orders'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    quantity = Column(Integer, default=1)
    total_price = Column(Float)
    status = Column(String(20), default='pending')
    created_at = Column(DateTime, default=datetime.now)
    
    user = relationship("UserDB", back_populates="orders")
    product = relationship("ProductDB", back_populates="orders")
    
    def __repr__(self):
        return f"<OrderDB(id={self.id}, user_id={self.user_id}, total={self.total_price})>"


class Database:
    """Database manager for testing."""
    
    def __init__(self, connection_string='sqlite:///:memory:'):
        """Initialize database with connection string."""
        self.engine = create_engine(connection_string, echo=False)
        self.Session = sessionmaker(bind=self.engine)
        self.session = None
    
    def create_tables(self):
        """Create all tables."""
        Base.metadata.create_all(self.engine)
    
    def drop_tables(self):
        """Drop all tables."""
        Base.metadata.drop_all(self.engine)
    
    def get_session(self):
        """Get database session."""
        if self.session is None:
            self.session = self.Session()
        return self.session
    
    def close(self):
        """Close database session."""
        if self.session:
            self.session.close()
            self.session = None
    
    def add_user(self, username, email, age, is_active=True):
        """Add a user to database."""
        session = self.get_session()
        user = UserDB(username=username, email=email, age=age, is_active=is_active)
        session.add(user)
        session.commit()
        return user
    
    def add_product(self, name, price, stock, category):
        """Add a product to database."""
        session = self.get_session()
        product = ProductDB(name=name, price=price, stock=stock, category=category)
        session.add(product)
        session.commit()
        return product
    
    def add_order(self, user_id, product_id, quantity, total_price):
        """Add an order to database."""
        session = self.get_session()
        order = OrderDB(user_id=user_id, product_id=product_id, 
                       quantity=quantity, total_price=total_price)
        session.add(order)
        session.commit()
        return order
    
    def get_user_by_id(self, user_id):
        """Get user by ID."""
        session = self.get_session()
        return session.query(UserDB).filter_by(id=user_id).first()
    
    def get_all_users(self):
        """Get all users."""
        session = self.get_session()
        return session.query(UserDB).all()
    
    def delete_user(self, user_id):
        """Delete user by ID."""
        session = self.get_session()
        user = session.query(UserDB).filter_by(id=user_id).first()
        if user:
            session.delete(user)
            session.commit()
            return True
        return False
