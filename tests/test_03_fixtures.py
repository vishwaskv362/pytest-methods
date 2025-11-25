"""
Test 03: Fixture Patterns
===========================
This module demonstrates all fixture patterns and scopes:
- Fixture scopes (function, class, module, session)
- Fixture factories
- Parametrized fixtures
- Autouse fixtures
- Fixture finalization (teardown)
- Fixture dependencies
"""
import pytest
from src.calculator import Calculator
from src.models import User, Product


# ============================================================================
# FUNCTION SCOPE FIXTURES (default)
# ============================================================================

@pytest.fixture
def simple_list():
    """Simple fixture returning a list - recreated for each test."""
    return [1, 2, 3]


def test_list_modification_1(simple_list):
    """Test 1: Modify list."""
    simple_list.append(4)
    assert len(simple_list) == 4


def test_list_modification_2(simple_list):
    """Test 2: List is fresh (not affected by test 1)."""
    assert len(simple_list) == 3  # Fresh list each time


# ============================================================================
# FIXTURE WITH SETUP AND TEARDOWN (using yield)
# ============================================================================

@pytest.fixture
def resource_with_cleanup():
    """Fixture with setup and teardown."""
    # Setup: runs before test
    resource = {"status": "initialized"}
    print("\nSETUP: Resource initialized")
    
    yield resource  # Provide to test
    
    # Teardown: runs after test
    resource["status"] = "cleaned"
    print("\nTEARDOWN: Resource cleaned")


def test_resource_usage(resource_with_cleanup):
    """Test using resource with cleanup."""
    assert resource_with_cleanup["status"] == "initialized"
    resource_with_cleanup["value"] = 100


# ============================================================================
# CLASS SCOPE FIXTURES - Shared across test methods in a class
# ============================================================================

@pytest.fixture(scope="class")
def class_scoped_calculator():
    """Calculator shared across all tests in the class."""
    print("\nCREATING: Class-scoped calculator")
    calc = Calculator()
    yield calc
    print("\nDESTROYING: Class-scoped calculator")


class TestCalculatorClass:
    """Test class using class-scoped fixture."""
    
    def test_addition(self, class_scoped_calculator):
        """Test addition."""
        result = class_scoped_calculator.add(5, 3)
        assert result == 8
    
    def test_subtraction(self, class_scoped_calculator):
        """Test subtraction - uses same calculator instance."""
        result = class_scoped_calculator.subtract(10, 4)
        assert result == 6


# ============================================================================
# MODULE SCOPE FIXTURES - Shared across all tests in module
# ============================================================================

@pytest.fixture(scope="module")
def module_scoped_config():
    """Configuration shared across entire module."""
    print("\nCREATING: Module-scoped config")
    config = {"version": "1.0", "debug": True}
    yield config
    print("\nDESTROYING: Module-scoped config")


def test_config_access_1(module_scoped_config):
    """Test 1: Access config."""
    assert module_scoped_config["version"] == "1.0"


def test_config_access_2(module_scoped_config):
    """Test 2: Access same config instance."""
    assert module_scoped_config["debug"] is True


# ============================================================================
# SESSION SCOPE FIXTURES - Shared across entire test session
# ============================================================================
# Note: Session fixtures are defined in conftest.py
# Using the session_config fixture from conftest

def test_session_fixture_1(session_config):
    """Test 1: Using session-scoped fixture."""
    assert "api_url" in session_config


def test_session_fixture_2(session_config):
    """Test 2: Same session fixture."""
    assert session_config["timeout"] == 30


# ============================================================================
# FIXTURE FACTORIES - Fixtures that return functions
# ============================================================================

@pytest.fixture
def user_factory():
    """Factory that creates users with custom parameters."""
    def _make_user(name="user", age=25):
        return User(username=name, email=f"{name}@example.com", age=age)
    return _make_user


def test_user_factory(user_factory):
    """Test using user factory."""
    user1 = user_factory("alice", 30)
    user2 = user_factory("bob", 25)
    
    assert user1.username == "alice"
    assert user2.username == "bob"
    assert user1.age == 30


@pytest.fixture
def product_factory():
    """Factory for creating multiple products."""
    products = []
    
    def _make_product(name, price):
        product = Product(name=name, price=price, stock=10, category="Test")
        products.append(product)
        return product
    
    yield _make_product
    
    # Cleanup: clear all created products
    products.clear()


def test_product_factory(product_factory):
    """Test using product factory."""
    product1 = product_factory("Laptop", 999.99)
    product2 = product_factory("Mouse", 29.99)
    
    assert product1.name == "Laptop"
    assert product2.price == 29.99


# ============================================================================
# PARAMETRIZED FIXTURES - Fixture runs multiple times
# ============================================================================

@pytest.fixture(params=[1, 2, 3])
def number_param(request):
    """Parametrized fixture - test runs for each parameter."""
    return request.param


def test_with_param_fixture(number_param):
    """Test runs 3 times with different values."""
    assert number_param in [1, 2, 3]


@pytest.fixture(params=["small", "medium", "large"])
def size_param(request):
    """Parametrized size fixture."""
    sizes = {"small": 10, "medium": 50, "large": 100}
    return sizes[request.param]


def test_size_param(size_param):
    """Test with different sizes."""
    assert size_param in [10, 50, 100]


# ============================================================================
# AUTOUSE FIXTURES - Automatically used by all tests
# ============================================================================

@pytest.fixture(autouse=True)
def auto_setup_teardown():
    """Automatically runs before/after each test."""
    print("\n[AUTO] Setup before test")
    yield
    print("\n[AUTO] Teardown after test")


# ============================================================================
# FIXTURE DEPENDENCIES - Fixtures using other fixtures
# ============================================================================

@pytest.fixture
def base_user():
    """Base user fixture."""
    return User(username="baseuser", email="base@example.com", age=20)


@pytest.fixture
def authenticated_user(base_user):
    """Fixture that depends on base_user."""
    base_user.is_active = True
    return base_user


def test_fixture_dependency(authenticated_user):
    """Test using dependent fixture."""
    assert authenticated_user.username == "baseuser"
    assert authenticated_user.is_active is True


# ============================================================================
# FIXTURE WITH REQUEST - Access test details
# ============================================================================

@pytest.fixture
def custom_fixture_with_request(request):
    """Fixture that uses request to get test details."""
    test_name = request.node.name
    print(f"\nRunning test: {test_name}")
    return {"test_name": test_name}


def test_with_request_fixture(custom_fixture_with_request):
    """Test that gets its own name."""
    assert "test_with_request_fixture" in custom_fixture_with_request["test_name"]


# ============================================================================
# FIXTURE FINALIZATION - Using request.addfinalizer
# ============================================================================

@pytest.fixture
def resource_with_finalizer(request):
    """Fixture using addfinalizer for cleanup."""
    resource = []
    
    def cleanup():
        print("\nFinalizer: Cleaning up resource")
        resource.clear()
    
    request.addfinalizer(cleanup)
    return resource


def test_finalizer(resource_with_finalizer):
    """Test with finalizer cleanup."""
    resource_with_finalizer.append(1)
    assert len(resource_with_finalizer) == 1


# ============================================================================
# MULTIPLE FIXTURE USAGE
# ============================================================================

def test_multiple_fixtures(calculator, sample_user, sample_product):
    """Test using multiple fixtures at once."""
    # Using calculator fixture from conftest
    result = calculator.add(5, 5)
    assert result == 10
    
    # Using sample_user fixture from conftest
    assert sample_user.username == "testuser"
    
    # Using sample_product fixture from conftest
    assert sample_product.name == "Test Product"


# ============================================================================
# FIXTURE OVERRIDING - Override conftest fixtures
# ============================================================================

@pytest.fixture
def calculator():
    """Override calculator fixture from conftest for this module."""
    calc = Calculator()
    calc.custom = True
    return calc


def test_overridden_fixture(calculator):
    """Test using overridden fixture."""
    assert hasattr(calculator, 'custom')
    assert calculator.custom is True


# ============================================================================
# CONDITIONAL FIXTURE LOGIC
# ============================================================================

@pytest.fixture
def conditional_resource(request):
    """Fixture with conditional logic."""
    if hasattr(request, 'param'):
        return {"type": request.param}
    return {"type": "default"}


def test_default_conditional(conditional_resource):
    """Test conditional fixture with default."""
    assert conditional_resource["type"] == "default"


# ============================================================================
# FIXTURE CACHING - Same instance reused
# ============================================================================

_cached_expensive_resource = None

@pytest.fixture(scope="module")
def expensive_resource():
    """Expensive resource created once per module."""
    global _cached_expensive_resource
    if _cached_expensive_resource is None:
        print("\nCreating EXPENSIVE resource")
        _cached_expensive_resource = {"computed_value": sum(range(10000))}
    return _cached_expensive_resource


def test_cached_resource_1(expensive_resource):
    """Test 1: Use cached resource."""
    assert expensive_resource["computed_value"] == sum(range(10000))


def test_cached_resource_2(expensive_resource):
    """Test 2: Reuse cached resource (not recreated)."""
    assert expensive_resource["computed_value"] == sum(range(10000))
