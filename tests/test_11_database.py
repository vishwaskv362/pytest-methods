"""
Test 11: Database Testing with SQLite In-Memory
================================================
This module demonstrates database testing:
- In-memory SQLite database
- Database fixtures with setup/teardown
- Testing CRUD operations
- Transaction rollback patterns
- SQLAlchemy integration
"""
import pytest
from src.database import Database, UserDB, ProductDB, OrderDB


# ============================================================================
# BASIC DATABASE FIXTURE USAGE (from conftest)
# ============================================================================

def test_database_creation(db):
    """Test database is created successfully."""
    assert db is not None
    assert db.engine is not None


def test_empty_database(db):
    """Test initially empty database."""
    session = db.get_session()
    users = session.query(UserDB).all()
    assert len(users) == 0


# ============================================================================
# CRUD OPERATIONS - CREATE
# ============================================================================

def test_create_user(db):
    """Test creating a user."""
    user = db.add_user("alice", "alice@example.com", 28)
    
    assert user.id is not None
    assert user.username == "alice"
    assert user.email == "alice@example.com"
    assert user.age == 28
    assert user.is_active is True


def test_create_multiple_users(db):
    """Test creating multiple users."""
    user1 = db.add_user("alice", "alice@example.com", 25)
    user2 = db.add_user("bob", "bob@example.com", 30)
    user3 = db.add_user("charlie", "charlie@example.com", 35)
    
    all_users = db.get_all_users()
    assert len(all_users) == 3


def test_create_product(db):
    """Test creating a product."""
    product = db.add_product("Laptop", 999.99, 10, "Electronics")
    
    assert product.id is not None
    assert product.name == "Laptop"
    assert product.price == 999.99
    assert product.stock == 10
    assert product.category == "Electronics"


def test_create_order(db):
    """Test creating an order."""
    # Create user and product first
    user = db.add_user("alice", "alice@example.com", 28)
    product = db.add_product("Laptop", 999.99, 5, "Electronics")
    
    # Create order
    order = db.add_order(user.id, product.id, 2, 1999.98)
    
    assert order.id is not None
    assert order.user_id == user.id
    assert order.product_id == product.id
    assert order.quantity == 2
    assert order.total_price == 1999.98


# ============================================================================
# CRUD OPERATIONS - READ
# ============================================================================

def test_get_user_by_id(db):
    """Test retrieving user by ID."""
    created_user = db.add_user("alice", "alice@example.com", 28)
    
    retrieved_user = db.get_user_by_id(created_user.id)
    
    assert retrieved_user is not None
    assert retrieved_user.id == created_user.id
    assert retrieved_user.username == "alice"


def test_get_nonexistent_user(db):
    """Test retrieving non-existent user returns None."""
    user = db.get_user_by_id(999)
    assert user is None


def test_get_all_users(db):
    """Test getting all users."""
    db.add_user("alice", "alice@example.com", 25)
    db.add_user("bob", "bob@example.com", 30)
    db.add_user("charlie", "charlie@example.com", 35)
    
    users = db.get_all_users()
    assert len(users) == 3
    
    usernames = [u.username for u in users]
    assert "alice" in usernames
    assert "bob" in usernames
    assert "charlie" in usernames


# ============================================================================
# CRUD OPERATIONS - UPDATE
# ============================================================================

def test_update_user(db):
    """Test updating user."""
    user = db.add_user("alice", "alice@example.com", 25)
    
    # Update user
    session = db.get_session()
    user.age = 26
    user.email = "newemail@example.com"
    session.commit()
    
    # Verify update
    updated_user = db.get_user_by_id(user.id)
    assert updated_user.age == 26
    assert updated_user.email == "newemail@example.com"


def test_update_product_stock(db):
    """Test updating product stock."""
    product = db.add_product("Laptop", 999.99, 10, "Electronics")
    
    # Update stock
    session = db.get_session()
    product.stock = 5
    session.commit()
    
    # Verify
    updated = session.query(ProductDB).filter_by(id=product.id).first()
    assert updated.stock == 5


# ============================================================================
# CRUD OPERATIONS - DELETE
# ============================================================================

def test_delete_user(db):
    """Test deleting a user."""
    user = db.add_user("alice", "alice@example.com", 28)
    user_id = user.id
    
    # Delete user
    result = db.delete_user(user_id)
    assert result is True
    
    # Verify deletion
    deleted_user = db.get_user_by_id(user_id)
    assert deleted_user is None


def test_delete_nonexistent_user(db):
    """Test deleting non-existent user returns False."""
    result = db.delete_user(999)
    assert result is False


# ============================================================================
# DATABASE QUERIES - Filtering
# ============================================================================

def test_filter_active_users(db):
    """Test filtering active users."""
    db.add_user("alice", "alice@example.com", 25, is_active=True)
    db.add_user("bob", "bob@example.com", 30, is_active=False)
    db.add_user("charlie", "charlie@example.com", 35, is_active=True)
    
    session = db.get_session()
    active_users = session.query(UserDB).filter_by(is_active=True).all()
    
    assert len(active_users) == 2
    active_usernames = [u.username for u in active_users]
    assert "alice" in active_usernames
    assert "charlie" in active_usernames
    assert "bob" not in active_usernames


def test_filter_products_by_category(db):
    """Test filtering products by category."""
    db.add_product("Laptop", 999.99, 5, "Electronics")
    db.add_product("Mouse", 29.99, 20, "Electronics")
    db.add_product("Desk", 299.99, 10, "Furniture")
    
    session = db.get_session()
    electronics = session.query(ProductDB).filter_by(category="Electronics").all()
    
    assert len(electronics) == 2


def test_query_with_conditions(db):
    """Test complex query conditions."""
    db.add_user("alice", "alice@example.com", 25)
    db.add_user("bob", "bob@example.com", 30)
    db.add_user("charlie", "charlie@example.com", 35)
    
    session = db.get_session()
    
    # Users older than 28
    older_users = session.query(UserDB).filter(UserDB.age > 28).all()
    assert len(older_users) == 2


# ============================================================================
# DATABASE RELATIONSHIPS - Foreign Keys
# ============================================================================

def test_user_orders_relationship(db):
    """Test user-order relationship."""
    user = db.add_user("alice", "alice@example.com", 28)
    product1 = db.add_product("Laptop", 999.99, 5, "Electronics")
    product2 = db.add_product("Mouse", 29.99, 20, "Electronics")
    
    # Create orders for user
    order1 = db.add_order(user.id, product1.id, 1, 999.99)
    order2 = db.add_order(user.id, product2.id, 2, 59.98)
    
    # Fetch user and access orders via relationship
    session = db.get_session()
    user_with_orders = session.query(UserDB).filter_by(id=user.id).first()
    
    assert len(user_with_orders.orders) == 2


def test_product_orders_relationship(db):
    """Test product-order relationship."""
    user1 = db.add_user("alice", "alice@example.com", 28)
    user2 = db.add_user("bob", "bob@example.com", 30)
    product = db.add_product("Laptop", 999.99, 5, "Electronics")
    
    # Multiple orders for same product
    db.add_order(user1.id, product.id, 1, 999.99)
    db.add_order(user2.id, product.id, 1, 999.99)
    
    session = db.get_session()
    product_with_orders = session.query(ProductDB).filter_by(id=product.id).first()
    
    assert len(product_with_orders.orders) == 2


# ============================================================================
# DATABASE WITH DATA FIXTURE (from conftest)
# ============================================================================

def test_preloaded_database(db_with_data):
    """Test using database with preloaded data."""
    users = db_with_data.get_all_users()
    assert len(users) >= 2  # alice and bob
    
    session = db_with_data.get_session()
    products = session.query(ProductDB).all()
    assert len(products) >= 2  # Laptop and Mouse


def test_query_preloaded_data(db_with_data):
    """Test querying preloaded data."""
    session = db_with_data.get_session()
    
    # Find user by username
    alice = session.query(UserDB).filter_by(username="alice").first()
    assert alice is not None
    assert alice.email == "alice@example.com"
    
    # Find orders for alice
    assert len(alice.orders) >= 1


# ============================================================================
# TRANSACTION ROLLBACK PATTERN
# ============================================================================

def test_transaction_rollback(db):
    """Test transaction rollback on error."""
    session = db.get_session()
    
    try:
        # Create user
        user = UserDB(username="test", email="test@example.com", age=25)
        session.add(user)
        session.commit()
        
        # Try to create user with same username (should fail)
        duplicate = UserDB(username="test", email="different@example.com", age=30)
        session.add(duplicate)
        session.commit()
        
    except Exception:
        session.rollback()
    
    # Verify only one user exists
    users = session.query(UserDB).filter_by(username="test").all()
    assert len(users) <= 1


# ============================================================================
# AGGREGATE QUERIES
# ============================================================================

def test_count_query(db):
    """Test count queries."""
    db.add_user("alice", "alice@example.com", 25)
    db.add_user("bob", "bob@example.com", 30)
    db.add_user("charlie", "charlie@example.com", 35)
    
    session = db.get_session()
    count = session.query(UserDB).count()
    
    assert count == 3


def test_aggregate_functions(db):
    """Test SQL aggregate functions."""
    from sqlalchemy import func
    
    db.add_product("Product1", 10.00, 5, "Category")
    db.add_product("Product2", 20.00, 10, "Category")
    db.add_product("Product3", 30.00, 15, "Category")
    
    session = db.get_session()
    
    # Get average price
    avg_price = session.query(func.avg(ProductDB.price)).scalar()
    assert avg_price == 20.0
    
    # Get max price
    max_price = session.query(func.max(ProductDB.price)).scalar()
    assert max_price == 30.0
    
    # Get sum of stock
    total_stock = session.query(func.sum(ProductDB.stock)).scalar()
    assert total_stock == 30


# ============================================================================
# ISOLATION BETWEEN TESTS
# ============================================================================

def test_database_isolation_1(db):
    """Test 1: Database isolation."""
    user = db.add_user("test1", "test1@example.com", 25)
    assert user.username == "test1"


def test_database_isolation_2(db):
    """Test 2: Database is fresh (no data from test 1)."""
    users = db.get_all_users()
    assert len(users) == 0  # Fresh database


# ============================================================================
# ORDERING AND LIMITING
# ============================================================================

def test_order_by_query(db):
    """Test ordering query results."""
    db.add_user("charlie", "c@example.com", 35)
    db.add_user("alice", "a@example.com", 25)
    db.add_user("bob", "b@example.com", 30)
    
    session = db.get_session()
    
    # Order by age
    users_by_age = session.query(UserDB).order_by(UserDB.age).all()
    ages = [u.age for u in users_by_age]
    assert ages == [25, 30, 35]
    
    # Order by username
    users_by_name = session.query(UserDB).order_by(UserDB.username).all()
    names = [u.username for u in users_by_name]
    assert names == ["alice", "bob", "charlie"]


def test_limit_query(db):
    """Test limiting query results."""
    db.add_user("user1", "1@example.com", 25)
    db.add_user("user2", "2@example.com", 30)
    db.add_user("user3", "3@example.com", 35)
    db.add_user("user4", "4@example.com", 40)
    
    session = db.get_session()
    
    # Get only first 2 users
    limited_users = session.query(UserDB).limit(2).all()
    assert len(limited_users) == 2
