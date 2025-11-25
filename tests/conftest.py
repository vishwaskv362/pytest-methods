"""
conftest.py - Shared fixtures and configuration for all tests.

This file contains fixtures that are available to all test files.
Fixtures defined here don't need to be imported in test files.
"""
import pytest
import asyncio
from pathlib import Path
from datetime import datetime

# Import source modules
from src.calculator import Calculator
from src.models import User, Product, Order
from src.database import Database
from src.business_logic import UserService, ProductService, OrderService
from src.api_client import APIClient
from src.file_processor import FileProcessor, ConfigManager
from src.async_service import AsyncDataFetcher, AsyncProcessor


# ============================================================================
# SCOPE: FUNCTION (default) - Created for each test function
# ============================================================================

@pytest.fixture
def calculator():
    """Provide a Calculator instance for each test."""
    return Calculator()


@pytest.fixture
def sample_user():
    """Provide a sample user for testing."""
    return User(id=1, username="testuser", email="test@example.com", age=25)


@pytest.fixture
def sample_product():
    """Provide a sample product for testing."""
    return Product(id=1, name="Test Product", price=99.99, stock=10, category="Electronics")


@pytest.fixture
def sample_order():
    """Provide a sample order for testing."""
    return Order(id=1, user_id=1, product_id=1, quantity=2, total_price=199.98)


@pytest.fixture
def user_service():
    """Provide a UserService instance."""
    return UserService()


@pytest.fixture
def product_service():
    """Provide a ProductService instance."""
    return ProductService()


@pytest.fixture
def order_service(user_service, product_service):
    """Provide an OrderService instance with dependencies."""
    return OrderService(user_service, product_service)


# ============================================================================
# FIXTURE FACTORIES - Return functions that create objects
# ============================================================================

@pytest.fixture
def user_factory():
    """Factory fixture that returns a function to create users."""
    def _create_user(username="user", email="user@example.com", age=25, **kwargs):
        return User(username=username, email=email, age=age, **kwargs)
    return _create_user


@pytest.fixture
def product_factory():
    """Factory fixture that returns a function to create products."""
    def _create_product(name="Product", price=10.0, stock=100, category="General", **kwargs):
        return Product(name=name, price=price, stock=stock, category=category, **kwargs)
    return _create_product


# ============================================================================
# DATABASE FIXTURES - In-memory SQLite
# ============================================================================

@pytest.fixture
def db():
    """Provide a fresh database for each test."""
    database = Database('sqlite:///:memory:')
    database.create_tables()
    yield database
    database.close()
    database.drop_tables()


@pytest.fixture
def db_with_data(db):
    """Provide a database with sample data."""
    # Add sample users
    user1 = db.add_user("alice", "alice@example.com", 28)
    user2 = db.add_user("bob", "bob@example.com", 35)
    
    # Add sample products
    product1 = db.add_product("Laptop", 999.99, 5, "Electronics")
    product2 = db.add_product("Mouse", 29.99, 20, "Accessories")
    
    # Add sample orders
    db.add_order(user1.id, product1.id, 1, 999.99)
    db.add_order(user2.id, product2.id, 2, 59.98)
    
    return db


# ============================================================================
# SCOPE: CLASS - Shared across all methods in a test class
# ============================================================================

@pytest.fixture(scope="class")
def class_calculator():
    """Calculator shared across all tests in a class."""
    return Calculator()


# ============================================================================
# SCOPE: MODULE - Shared across all tests in a module
# ============================================================================

@pytest.fixture(scope="module")
def module_database():
    """Database shared across all tests in a module."""
    db = Database('sqlite:///:memory:')
    db.create_tables()
    yield db
    db.close()
    db.drop_tables()


# ============================================================================
# SCOPE: SESSION - Shared across all tests in the entire test session
# ============================================================================

@pytest.fixture(scope="session")
def session_config():
    """Configuration shared across entire test session."""
    return {
        'api_url': 'https://api.example.com',
        'timeout': 30,
        'max_retries': 3
    }


# ============================================================================
# AUTOUSE FIXTURES - Automatically used by all tests
# ============================================================================

@pytest.fixture(autouse=True)
def reset_environment():
    """Automatically reset environment before each test."""
    # Setup code runs before each test
    yield
    # Teardown code runs after each test
    pass


# ============================================================================
# PARAMETRIZED FIXTURES - Fixtures with multiple values
# ============================================================================

@pytest.fixture(params=[1, 2, 3, 4, 5])
def number(request):
    """Parametrized fixture providing different numbers."""
    return request.param


@pytest.fixture(params=["admin", "user", "guest"])
def user_role(request):
    """Parametrized fixture providing different user roles."""
    return request.param


# ============================================================================
# FILE SYSTEM FIXTURES
# ============================================================================

@pytest.fixture
def temp_json_file(tmp_path):
    """Create a temporary JSON file."""
    file_path = tmp_path / "test.json"
    return file_path


@pytest.fixture
def temp_csv_file(tmp_path):
    """Create a temporary CSV file."""
    file_path = tmp_path / "test.csv"
    return file_path


@pytest.fixture
def file_processor():
    """Provide FileProcessor instance."""
    return FileProcessor()


@pytest.fixture
def config_manager(tmp_path):
    """Provide ConfigManager with temp config file."""
    config_path = tmp_path / "config.json"
    return ConfigManager(str(config_path))


# ============================================================================
# API CLIENT FIXTURES
# ============================================================================

@pytest.fixture
def api_client():
    """Provide API client for testing."""
    return APIClient("https://api.example.com", "test-api-key")


# ============================================================================
# ASYNC FIXTURES - For testing async code
# ============================================================================

@pytest.fixture
def event_loop():
    """Create event loop for async tests."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def async_fetcher():
    """Provide AsyncDataFetcher instance."""
    return AsyncDataFetcher()


@pytest.fixture
def async_processor():
    """Provide AsyncProcessor instance."""
    return AsyncProcessor()


# ============================================================================
# MOCK DATA FIXTURES
# ============================================================================

@pytest.fixture
def mock_user_data():
    """Provide mock user data."""
    return {
        'id': 1,
        'username': 'testuser',
        'email': 'test@example.com',
        'age': 25,
        'is_active': True
    }


@pytest.fixture
def mock_api_response():
    """Provide mock API response."""
    return {
        'status': 'success',
        'data': {
            'id': 1,
            'name': 'Test Item'
        }
    }


# ============================================================================
# CLEANUP FIXTURES - Using yield for setup/teardown
# ============================================================================

@pytest.fixture
def temp_directory(tmp_path):
    """Create and cleanup temporary directory."""
    dir_path = tmp_path / "test_dir"
    dir_path.mkdir()
    yield dir_path
    # Cleanup happens automatically with tmp_path


# ============================================================================
# REQUEST FIXTURE - Access to test function details
# ============================================================================

@pytest.fixture
def test_metadata(request):
    """Provide metadata about the current test."""
    return {
        'test_name': request.node.name,
        'module': request.module.__name__,
        'function': request.function.__name__
    }


# ============================================================================
# HOOKS - Customize pytest behavior
# ============================================================================

def pytest_configure(config):
    """Configure pytest with custom settings."""
    config.addinivalue_line(
        "markers", "slow: marks tests as slow"
    )
    config.addinivalue_line(
        "markers", "integration: marks tests as integration tests"
    )


def pytest_collection_modifyitems(config, items):
    """Modify test items during collection."""
    for item in items:
        # Add marker to all async tests
        if asyncio.iscoroutinefunction(item.function):
            item.add_marker(pytest.mark.asyncio)


# ============================================================================
# CUSTOM ASSERTIONS
# ============================================================================

@pytest.fixture
def assert_valid_email():
    """Provide email validation assertion."""
    def _assert(email):
        assert '@' in email, f"Invalid email: {email}"
        assert '.' in email, f"Invalid email: {email}"
    return _assert
