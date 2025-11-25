"""
Test 14: Hypothesis (Property-Based Testing)
==============================================
This module demonstrates property-based testing with Hypothesis.
"""
import pytest
from hypothesis import given, strategies as st, assume, example
from src.calculator import Calculator, add_numbers, is_even, is_prime


# ============================================================================
# BASIC HYPOTHESIS TESTS
# ============================================================================

@given(st.integers())
def test_addition_commutative(x):
    """Test that addition is commutative: a + b = b + a."""
    y = 5
    calc = Calculator()
    assert calc.add(x, y) == calc.add(y, x)


@given(st.integers(), st.integers())
def test_addition_associative(x, y):
    """Test that addition is associative."""
    z = 10
    calc = Calculator()
    assert calc.add(calc.add(x, y), z) == calc.add(x, calc.add(y, z))


@given(st.integers())
def test_addition_identity(x):
    """Test that 0 is additive identity."""
    calc = Calculator()
    assert calc.add(x, 0) == x


@given(st.integers(), st.integers())
def test_subtraction_inverse_of_addition(x, y):
    """Test that subtraction undoes addition."""
    calc = Calculator()
    assert calc.subtract(calc.add(x, y), y) == x


@given(st.integers(), st.integers())
def test_multiplication_commutative(x, y):
    """Test multiplication commutativity."""
    calc = Calculator()
    assert calc.multiply(x, y) == calc.multiply(y, x)


# ============================================================================
# HYPOTHESIS WITH CONSTRAINTS
# ============================================================================

@given(st.integers(min_value=1, max_value=100))
def test_positive_numbers(x):
    """Test with positive numbers only."""
    assert x > 0
    assert x <= 100


@given(st.integers(min_value=-100, max_value=-1))
def test_negative_numbers(x):
    """Test with negative numbers only."""
    assert x < 0


@given(st.floats(min_value=0.0, max_value=1000.0, allow_nan=False, allow_infinity=False))
def test_float_operations(x):
    """Test with float values."""
    calc = Calculator()
    result = calc.add(x, 10.0)
    assert result >= 10.0


# ============================================================================
# HYPOTHESIS WITH ASSUME
# ============================================================================

@given(st.integers(), st.integers())
def test_division_with_assume(x, y):
    """Test division, assuming y is not zero."""
    assume(y != 0)  # Skip test cases where y is 0
    
    calc = Calculator()
    result = calc.divide(x, y)
    assert result == x / y


@given(st.integers())
def test_even_or_odd(x):
    """Test that every integer is either even or odd."""
    assert is_even(x) or is_even(x + 1)


# ============================================================================
# HYPOTHESIS WITH EXAMPLES
# ============================================================================

@given(st.integers())
@example(0)
@example(1)
@example(-1)
def test_with_specific_examples(x):
    """Test with hypothesis-generated and specific examples."""
    calc = Calculator()
    result = calc.add(x, x)
    assert result == 2 * x


# ============================================================================
# HYPOTHESIS WITH LISTS
# ============================================================================

@given(st.lists(st.integers()))
def test_list_sum(numbers):
    """Test sum of list."""
    result = add_numbers(*numbers)
    assert result == sum(numbers)


@given(st.lists(st.integers(), min_size=1, max_size=10))
def test_non_empty_list(numbers):
    """Test with non-empty lists."""
    assert len(numbers) >= 1
    assert len(numbers) <= 10


# ============================================================================
# HYPOTHESIS WITH STRINGS
# ============================================================================

@given(st.text())
def test_string_length(s):
    """Test string operations."""
    assert len(s) >= 0
    assert len(s + s) == 2 * len(s)


@given(st.text(min_size=1))
def test_non_empty_string(s):
    """Test with non-empty strings."""
    assert len(s) > 0
    assert s[0] is not None


# ============================================================================
# HYPOTHESIS WITH TUPLES
# ============================================================================

@given(st.tuples(st.integers(), st.integers()))
def test_tuple_unpacking(pair):
    """Test tuple unpacking."""
    x, y = pair
    calc = Calculator()
    assert calc.add(x, y) == x + y


# ============================================================================
# HYPOTHESIS WITH DICTIONARIES
# ============================================================================

@given(st.dictionaries(st.text(), st.integers()))
def test_dictionary_operations(d):
    """Test dictionary operations."""
    assert isinstance(d, dict)
    assert len(d) >= 0


# ============================================================================
# HYPOTHESIS COMPOSITE STRATEGIES
# ============================================================================

@st.composite
def user_data(draw):
    """Composite strategy for user data."""
    return {
        "username": draw(st.text(min_size=1, max_size=20)),
        "age": draw(st.integers(min_value=0, max_value=120)),
        "email": draw(st.emails())
    }


@given(user_data())
def test_user_data_structure(data):
    """Test with composite user data."""
    assert "username" in data
    assert "age" in data
    assert "email" in data
    assert 0 <= data["age"] <= 120


# ============================================================================
# HYPOTHESIS FOR INVARIANTS
# ============================================================================

@given(st.lists(st.integers()))
def test_sorted_list_invariant(numbers):
    """Test that sorted list maintains order."""
    sorted_numbers = sorted(numbers)
    
    # Check that list is sorted
    for i in range(len(sorted_numbers) - 1):
        assert sorted_numbers[i] <= sorted_numbers[i + 1]


@given(st.lists(st.integers(), min_size=1))
def test_max_in_list(numbers):
    """Test that max element is in list."""
    max_val = max(numbers)
    assert max_val in numbers


# ============================================================================
# HYPOTHESIS WITH STRATEGIES COMBINATIONS
# ============================================================================

@given(st.one_of(st.integers(), st.floats(allow_nan=False)))
def test_numeric_types(x):
    """Test with either int or float."""
    assert isinstance(x, (int, float))


# ============================================================================
# PROPERTY-BASED TESTING FOR CALCULATOR
# ============================================================================

@given(st.integers(), st.integers(), st.integers())
def test_distributive_property(a, b, c):
    """Test distributive property: a * (b + c) = a*b + a*c."""
    calc = Calculator()
    left = calc.multiply(a, calc.add(b, c))
    right = calc.add(calc.multiply(a, b), calc.multiply(a, c))
    assert left == right


@given(st.integers(min_value=0, max_value=10))
def test_power_properties(n):
    """Test power function properties."""
    calc = Calculator()
    # Any number to power 0 is 1
    assert calc.power(n, 0) == 1
    # Any number to power 1 is itself
    assert calc.power(n, 1) == n


# ============================================================================
# HYPOTHESIS FOR EDGE CASES
# ============================================================================

@given(st.integers(min_value=-1000, max_value=1000))
def test_square_root_squared(n):
    """Test that squaring a square root gives original (for positive)."""
    assume(n >= 0)
    calc = Calculator()
    sqrt_n = calc.square_root(n)
    assert abs(sqrt_n * sqrt_n - n) < 0.0001  # Floating point tolerance
