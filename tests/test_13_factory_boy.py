"""
Test 13: Factory Boy
=====================
This module demonstrates Factory Boy for creating test fixtures.
"""
import pytest
import factory
from src.models import User, Product, Order
from datetime import datetime


# ============================================================================
# FACTORY DEFINITIONS
# ============================================================================

class UserFactory(factory.Factory):
    """Factory for User model."""
    class Meta:
        model = User
    
    id = factory.Sequence(lambda n: n + 1)
    username = factory.Sequence(lambda n: f"user{n}")
    email = factory.LazyAttribute(lambda obj: f"{obj.username}@example.com")
    age = factory.Faker('random_int', min=18, max=80)
    is_active = True
    created_at = factory.LazyFunction(datetime.now)


class ProductFactory(factory.Factory):
    """Factory for Product model."""
    class Meta:
        model = Product
    
    id = factory.Sequence(lambda n: n + 1)
    name = factory.Faker('word')
    price = factory.Faker('pydecimal', left_digits=3, right_digits=2, positive=True)
    stock = factory.Faker('random_int', min=0, max=100)
    category = factory.Faker('word')


class OrderFactory(factory.Factory):
    """Factory for Order model."""
    class Meta:
        model = Order
    
    id = factory.Sequence(lambda n: n + 1)
    user_id = 1
    product_id = 1
    quantity = factory.Faker('random_int', min=1, max=10)
    total_price = 0.0
    status = "pending"


# ============================================================================
# BASIC FACTORY USAGE
# ============================================================================

def test_user_factory_basic():
    """Test basic user creation with factory."""
    user = UserFactory()
    
    assert user.id is not None
    assert len(user.username) > 0
    assert "@" in user.email
    assert 18 <= user.age <= 80


def test_user_factory_with_overrides():
    """Test factory with attribute overrides."""
    user = UserFactory(username="custom_user", age=25)
    
    assert user.username == "custom_user"
    assert user.age == 25
    assert "@" in user.email


def test_product_factory():
    """Test product factory."""
    product = ProductFactory()
    
    assert product.id is not None
    assert len(product.name) > 0
    assert product.price > 0
    assert product.stock >= 0


def test_order_factory():
    """Test order factory."""
    order = OrderFactory()
    
    assert order.id is not None
    assert order.quantity >= 1
    assert order.status == "pending"


# ============================================================================
# FACTORY SEQUENCES
# ============================================================================

def test_factory_sequence():
    """Test that sequences generate unique values."""
    user1 = UserFactory()
    user2 = UserFactory()
    user3 = UserFactory()
    
    # IDs should be different
    assert user1.id != user2.id
    assert user2.id != user3.id
    
    # Usernames should be different
    assert user1.username != user2.username


# ============================================================================
# BATCH CREATION
# ============================================================================

def test_create_multiple_users():
    """Test creating multiple instances."""
    users = UserFactory.build_batch(5)
    
    assert len(users) == 5
    
    usernames = [u.username for u in users]
    assert len(set(usernames)) == 5  # All unique


def test_create_multiple_products():
    """Test creating multiple products."""
    products = ProductFactory.build_batch(10)
    
    assert len(products) == 10


# ============================================================================
# LAZY ATTRIBUTES
# ============================================================================

def test_lazy_attribute_email():
    """Test lazy attribute (email based on username)."""
    user = UserFactory(username="testuser")
    
    assert user.email == "testuser@example.com"


# ============================================================================
# FACTORY WITH TRAITS
# ============================================================================

class UserWithTraitsFactory(UserFactory):
    """User factory with traits."""
    
    class Params:
        admin = factory.Trait(
            is_active=True,
            age=30
        )
        inactive = factory.Trait(
            is_active=False
        )


def test_factory_with_trait():
    """Test factory with trait."""
    admin_user = UserWithTraitsFactory(admin=True)
    assert admin_user.is_active is True
    assert admin_user.age == 30
    
    inactive_user = UserWithTraitsFactory(inactive=True)
    assert inactive_user.is_active is False


# ============================================================================
# SUBFACTORY - Related Objects
# ============================================================================

class OrderWithRelationsFactory(factory.Factory):
    """Order factory with related objects."""
    class Meta:
        model = Order
    
    id = factory.Sequence(lambda n: n + 1)
    user_id = factory.LazyFunction(lambda: UserFactory().id)
    product_id = factory.LazyFunction(lambda: ProductFactory().id)
    quantity = 1
    total_price = 100.0
    status = "pending"


def test_subfactory():
    """Test factory with related objects."""
    order = OrderWithRelationsFactory()
    
    assert order.user_id is not None
    assert order.product_id is not None


# ============================================================================
# FACTORY FIXTURES
# ============================================================================

@pytest.fixture
def user():
    """Fixture that provides a user via factory."""
    return UserFactory()


@pytest.fixture
def product():
    """Fixture that provides a product via factory."""
    return ProductFactory()


def test_with_factory_fixtures(user, product):
    """Test using factory-based fixtures."""
    assert user.username is not None
    assert product.name is not None


# ============================================================================
# FACTORY FOR TESTING BUSINESS LOGIC
# ============================================================================

def test_user_is_adult():
    """Test user business logic with factory."""
    adult = UserFactory(age=25)
    minor = UserFactory(age=15)
    
    assert adult.is_adult() is True
    assert minor.is_adult() is False


def test_product_availability():
    """Test product availability with factory."""
    available = ProductFactory(stock=10)
    unavailable = ProductFactory(stock=0)
    
    assert available.is_available() is True
    assert unavailable.is_available() is False


# ============================================================================
# FACTORY WITH DATABASE
# ============================================================================

def test_factory_with_database(db):
    """Test using factories with database."""
    # Create users with factory
    user1 = UserFactory()
    user2 = UserFactory()
    
    # Add to database
    db.add_user(user1.username, user1.email, user1.age)
    db.add_user(user2.username, user2.email, user2.age)
    
    # Verify
    all_users = db.get_all_users()
    assert len(all_users) == 2


# ============================================================================
# COMPLEX FACTORY SCENARIOS
# ============================================================================

def test_factory_complex_scenario():
    """Test complex scenario with multiple factories."""
    # Create user
    user = UserFactory(age=25, is_active=True)
    
    # Create products
    products = ProductFactory.build_batch(3)
    
    # Create orders
    orders = [
        OrderFactory(user_id=user.id, product_id=p.id, quantity=2)
        for p in products
    ]
    
    assert len(orders) == 3
    assert all(o.user_id == user.id for o in orders)
