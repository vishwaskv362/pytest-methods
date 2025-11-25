"""
Test 08: Exception Testing
============================
This module demonstrates exception testing in pytest:
- pytest.raises() - basic exception testing
- pytest.raises() with match - regex matching
- Exception attributes testing
- Multiple exception types
- pytest.warns() - warning testing
- pytest.deprecated_call() - deprecation testing
"""
import pytest
import warnings
from src.calculator import Calculator, factorial
from src.business_logic import UserService, ProductService, OrderService


# ============================================================================
# BASIC EXCEPTION TESTING - pytest.raises()
# ============================================================================

def test_division_by_zero():
    """Test that division by zero raises ValueError."""
    calc = Calculator()
    
    with pytest.raises(ValueError):
        calc.divide(10, 0)


def test_factorial_negative():
    """Test that factorial of negative raises ValueError."""
    with pytest.raises(ValueError):
        factorial(-5)


def test_square_root_negative():
    """Test that square root of negative raises ValueError."""
    calc = Calculator()
    
    with pytest.raises(ValueError):
        calc.square_root(-10)


# ============================================================================
# EXCEPTION WITH MESSAGE MATCHING
# ============================================================================

def test_exception_with_exact_message():
    """Test exception with exact message match."""
    calc = Calculator()
    
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calc.divide(10, 0)


def test_exception_with_regex_match():
    """Test exception with regex pattern matching."""
    calc = Calculator()
    
    with pytest.raises(ValueError, match=r"Cannot.*zero"):
        calc.divide(5, 0)


def test_exception_message_contains():
    """Test exception message contains specific text."""
    with pytest.raises(ValueError, match="negative"):
        factorial(-1)


# ============================================================================
# ACCESSING EXCEPTION OBJECT
# ============================================================================

def test_exception_object_access():
    """Access the exception object for detailed testing."""
    calc = Calculator()
    
    with pytest.raises(ValueError) as exc_info:
        calc.divide(10, 0)
    
    # Access exception details
    assert "divide by zero" in str(exc_info.value)
    assert exc_info.type is ValueError


def test_exception_attributes():
    """Test exception attributes."""
    service = UserService()
    
    with pytest.raises(ValueError) as exc_info:
        service.create_user("", "email@test.com", 25)
    
    # Check exception message
    exception_message = str(exc_info.value)
    assert "Username and email are required" in exception_message


# ============================================================================
# MULTIPLE EXCEPTION TYPES
# ============================================================================

def test_multiple_exception_types():
    """Test that one of multiple exception types is raised."""
    calc = Calculator()
    
    # Expecting ValueError or ZeroDivisionError
    with pytest.raises((ValueError, ZeroDivisionError)):
        calc.divide(10, 0)


def test_specific_exception_type():
    """Ensure specific exception type is raised, not base Exception."""
    service = ProductService()
    
    # Should raise ValueError, not just any Exception
    with pytest.raises(ValueError):
        service.add_product("", -10, 5, "Electronics")


# ============================================================================
# TESTING NO EXCEPTION IS RAISED
# ============================================================================

def test_no_exception_raised():
    """Ensure no exception is raised for valid input."""
    calc = Calculator()
    
    # This should not raise any exception
    result = calc.divide(10, 2)
    assert result == 5


def test_valid_user_creation():
    """Test valid user creation doesn't raise exception."""
    service = UserService()
    
    # Should work without exception
    user = service.create_user("testuser", "test@example.com", 25)
    assert user.username == "testuser"


# ============================================================================
# EXCEPTION IN PARAMETRIZED TESTS
# ============================================================================

@pytest.mark.parametrize("a, b, exception", [
    (10, 0, ValueError),
    (5, 0, ValueError),
    (100, 0, ValueError),
])
def test_parametrized_exceptions(a, b, exception):
    """Test exceptions with parametrization."""
    calc = Calculator()
    
    with pytest.raises(exception):
        calc.divide(a, b)


@pytest.mark.parametrize("n, exception, message", [
    (-1, ValueError, "negative"),
    (-10, ValueError, "negative"),
    (-100, ValueError, "negative"),
])
def test_parametrized_exception_messages(n, exception, message):
    """Test exception messages with parametrization."""
    with pytest.raises(exception, match=message):
        factorial(n)


# ============================================================================
# TESTING EXCEPTION NOT RAISED - Should Fail Test
# ============================================================================

def test_expected_exception_not_raised():
    """Test fails if expected exception is not raised."""
    calc = Calculator()
    
    # This will pass because exception IS raised
    with pytest.raises(ValueError):
        calc.divide(10, 0)


# ============================================================================
# CUSTOM EXCEPTIONS
# ============================================================================

class CustomError(Exception):
    """Custom exception for testing."""
    pass


def function_that_raises_custom():
    """Function that raises custom exception."""
    raise CustomError("Custom error occurred")


def test_custom_exception():
    """Test custom exception."""
    with pytest.raises(CustomError, match="Custom error"):
        function_that_raises_custom()


# ============================================================================
# PYTEST.WARNS - Testing Warnings
# ============================================================================

def test_warning_raised():
    """Test that a warning is raised."""
    with pytest.warns(UserWarning):
        warnings.warn("This is a user warning", UserWarning)


def test_warning_with_message():
    """Test warning with specific message."""
    with pytest.warns(UserWarning, match="specific warning"):
        warnings.warn("This is a specific warning", UserWarning)


def test_deprecation_warning():
    """Test deprecation warning."""
    with pytest.warns(DeprecationWarning):
        warnings.warn("This feature is deprecated", DeprecationWarning)


# ============================================================================
# PYTEST.WARNS - Accessing Warning Details
# ============================================================================

def test_warning_details():
    """Access warning details."""
    with pytest.warns(UserWarning) as warning_info:
        warnings.warn("Test warning", UserWarning)
    
    # Check warning details
    assert len(warning_info) == 1
    assert "Test warning" in str(warning_info[0].message)


def test_multiple_warnings():
    """Test multiple warnings."""
    with pytest.warns(UserWarning) as warning_list:
        warnings.warn("Warning 1", UserWarning)
        warnings.warn("Warning 2", UserWarning)
        warnings.warn("Warning 3", UserWarning)
    
    assert len(warning_list) == 3


# ============================================================================
# PYTEST.DEPRECATED_CALL - Testing Deprecated Functions
# ============================================================================

def deprecated_function():
    """Function that triggers deprecation warning."""
    warnings.warn("This function is deprecated", DeprecationWarning)
    return "result"


def test_deprecated_function():
    """Test that function triggers deprecation warning."""
    with pytest.deprecated_call():
        result = deprecated_function()
        assert result == "result"


# ============================================================================
# EXCEPTION CHAINING
# ============================================================================

def function_with_chained_exception():
    """Function that raises chained exceptions."""
    try:
        raise ValueError("Original error")
    except ValueError as e:
        raise RuntimeError("Wrapped error") from e


def test_chained_exception():
    """Test chained exceptions."""
    with pytest.raises(RuntimeError) as exc_info:
        function_with_chained_exception()
    
    # Check the cause
    assert exc_info.value.__cause__ is not None
    assert isinstance(exc_info.value.__cause__, ValueError)


# ============================================================================
# EXCEPTION IN FIXTURE
# ============================================================================

@pytest.fixture
def fixture_that_raises():
    """Fixture that raises exception."""
    raise ValueError("Fixture error")


def test_exception_in_fixture(fixture_that_raises):
    """Test that uses fixture that raises."""
    # This test will error during fixture setup
    pass


# ============================================================================
# BUSINESS LOGIC EXCEPTION TESTING
# ============================================================================

def test_order_service_user_not_found():
    """Test order creation with non-existent user."""
    user_service = UserService()
    product_service = ProductService()
    order_service = OrderService(user_service, product_service)
    
    with pytest.raises(ValueError, match="User not found"):
        order_service.create_order(999, 1, 1)


def test_order_service_product_not_found():
    """Test order creation with non-existent product."""
    user_service = UserService()
    product_service = ProductService()
    order_service = OrderService(user_service, product_service)
    
    # Create user first
    user_service.create_user("testuser", "test@example.com", 25)
    
    with pytest.raises(ValueError, match="Product not found"):
        order_service.create_order(1, 999, 1)


def test_order_service_insufficient_stock():
    """Test order creation with insufficient stock."""
    user_service = UserService()
    product_service = ProductService()
    order_service = OrderService(user_service, product_service)
    
    # Setup
    user_service.create_user("testuser", "test@example.com", 25)
    product_service.add_product("Laptop", 999.99, 2, "Electronics")
    
    with pytest.raises(ValueError, match="Insufficient stock"):
        order_service.create_order(1, 1, 10)  # Requesting 10, only 2 available


def test_order_service_inactive_user():
    """Test order creation with inactive user."""
    user_service = UserService()
    product_service = ProductService()
    order_service = OrderService(user_service, product_service)
    
    # Create inactive user
    user = user_service.create_user("testuser", "test@example.com", 25)
    user.is_active = False
    product_service.add_product("Laptop", 999.99, 10, "Electronics")
    
    with pytest.raises(ValueError, match="User is not active"):
        order_service.create_order(1, 1, 1)


# ============================================================================
# VALIDATION EXCEPTIONS
# ============================================================================

def test_product_negative_price():
    """Test that negative price raises ValueError."""
    service = ProductService()
    
    with pytest.raises(ValueError, match="Price cannot be negative"):
        service.add_product("Product", -10.0, 5, "Category")


def test_product_negative_stock():
    """Test that negative stock raises ValueError."""
    service = ProductService()
    
    with pytest.raises(ValueError, match="Stock cannot be negative"):
        service.add_product("Product", 10.0, -5, "Category")


def test_user_negative_age():
    """Test that negative age raises ValueError."""
    service = UserService()
    
    with pytest.raises(ValueError, match="Age cannot be negative"):
        service.create_user("testuser", "test@example.com", -5)
