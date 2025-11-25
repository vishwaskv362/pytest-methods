"""
Test 01: Basic Pytest Features
=================================
This module demonstrates fundamental pytest testing concepts:
- Simple test functions
- Basic assertions with introspection
- Test organization
- pytest.approx() for float comparisons
"""
import pytest
from src.calculator import Calculator, add_numbers, is_even, is_prime


# ============================================================================
# BASIC TEST FUNCTIONS
# ============================================================================

def test_simple_assertion():
    """Most basic test - simple assertion."""
    assert 1 + 1 == 2


def test_string_operations():
    """Test string operations with assertions."""
    text = "pytest"
    assert text.upper() == "PYTEST"
    assert len(text) == 6
    assert "py" in text


def test_list_operations():
    """Test list operations."""
    my_list = [1, 2, 3, 4, 5]
    assert len(my_list) == 5
    assert 3 in my_list
    assert my_list[0] == 1
    assert my_list[-1] == 5


def test_dictionary_operations():
    """Test dictionary operations."""
    my_dict = {"name": "John", "age": 30}
    assert "name" in my_dict
    assert my_dict["name"] == "John"
    assert len(my_dict) == 2


# ============================================================================
# USING FIXTURES FROM CONFTEST
# ============================================================================

def test_calculator_fixture(calculator):
    """Test using calculator fixture from conftest."""
    result = calculator.add(5, 3)
    assert result == 8


def test_calculator_operations(calculator):
    """Test multiple calculator operations."""
    assert calculator.add(10, 5) == 15
    assert calculator.subtract(10, 5) == 5
    assert calculator.multiply(10, 5) == 50
    assert calculator.divide(10, 5) == 2


# ============================================================================
# PYTEST.APPROX() - Float Comparisons
# ============================================================================

def test_float_comparison_exact():
    """Float comparison can be tricky - this might fail."""
    result = 0.1 + 0.2
    # This works because we use pytest.approx()
    assert result == pytest.approx(0.3)


def test_calculator_division_float(calculator):
    """Test division with floating point results."""
    result = calculator.divide(10, 3)
    assert result == pytest.approx(3.333333, rel=1e-5)


def test_approximate_with_tolerance():
    """Test with custom tolerance."""
    assert 10.0 == pytest.approx(10.1, abs=0.2)  # Absolute tolerance
    assert 100.0 == pytest.approx(99.0, rel=0.02)  # Relative tolerance (2%)


# ============================================================================
# MULTIPLE ASSERTIONS IN ONE TEST
# ============================================================================

def test_multiple_assertions():
    """Test with multiple assertions - all must pass."""
    numbers = [1, 2, 3, 4, 5]
    
    # Multiple assertions
    assert len(numbers) == 5
    assert sum(numbers) == 15
    assert max(numbers) == 5
    assert min(numbers) == 1
    assert 3 in numbers


# ============================================================================
# TESTING BOOLEAN FUNCTIONS
# ============================================================================

def test_is_even_function():
    """Test is_even helper function."""
    assert is_even(2) is True
    assert is_even(3) is False
    assert is_even(0) is True
    assert is_even(-2) is True


def test_is_prime_function():
    """Test is_prime helper function."""
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False
    assert is_prime(17) is True
    assert is_prime(1) is False
    assert is_prime(0) is False


# ============================================================================
# TESTING WITH DIFFERENT DATA TYPES
# ============================================================================

def test_none_values():
    """Test None values."""
    value = None
    assert value is None
    assert not value


def test_boolean_values():
    """Test boolean values."""
    assert True
    assert not False
    assert bool(1)
    assert not bool(0)


def test_empty_collections():
    """Test empty collections."""
    assert [] == []
    assert len([]) == 0
    assert not []  # Empty list is falsy
    
    assert {} == {}
    assert len({}) == 0
    assert not {}  # Empty dict is falsy


# ============================================================================
# COMPARISON OPERATORS
# ============================================================================

def test_comparison_operators():
    """Test various comparison operators."""
    x = 10
    y = 20
    
    assert x < y
    assert y > x
    assert x <= 10
    assert y >= 20
    assert x != y
    assert x == 10


# ============================================================================
# SET OPERATIONS
# ============================================================================

def test_set_operations():
    """Test set operations."""
    set1 = {1, 2, 3}
    set2 = {3, 4, 5}
    
    assert set1 & set2 == {3}  # Intersection
    assert set1 | set2 == {1, 2, 3, 4, 5}  # Union
    assert set1 - set2 == {1, 2}  # Difference


# ============================================================================
# MEMBERSHIP TESTS
# ============================================================================

def test_membership():
    """Test membership operators."""
    fruits = ["apple", "banana", "cherry"]
    
    assert "apple" in fruits
    assert "grape" not in fruits
    
    text = "Hello World"
    assert "Hello" in text
    assert "Goodbye" not in text


# ============================================================================
# IDENTITY TESTS
# ============================================================================

def test_identity():
    """Test identity operators (is vs ==)."""
    a = [1, 2, 3]
    b = a  # Same object
    c = [1, 2, 3]  # Different object, same value
    
    assert a is b  # Same identity
    assert a == c  # Same value
    assert a is not c  # Different identity


# ============================================================================
# CUSTOM ASSERTION MESSAGES
# ============================================================================

def test_custom_assertion_message():
    """Test with custom assertion messages."""
    age = 25
    assert age >= 18, f"Age {age} is below minimum requirement of 18"


def test_informative_failure():
    """Test that shows informative failure message."""
    result = add_numbers(5, 3, 2)
    expected = 10
    assert result == expected, f"Expected {expected}, but got {result}"
