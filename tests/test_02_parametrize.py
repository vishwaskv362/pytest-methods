"""
Test 02: Parametrization Techniques
=====================================
This module demonstrates all parametrization methods in pytest:
- @pytest.mark.parametrize for single and multiple parameters
- pytest.param() for adding ids and marks
- Indirect parametrization
- Parametrizing fixtures
"""
import pytest
from src.calculator import Calculator, add_numbers, is_even, is_prime, factorial


# ============================================================================
# BASIC PARAMETRIZATION - Single Parameter
# ============================================================================

@pytest.mark.parametrize("number", [2, 4, 6, 8, 10])
def test_even_numbers(number):
    """Test that all these numbers are even."""
    assert is_even(number)


@pytest.mark.parametrize("number", [1, 3, 5, 7, 9])
def test_odd_numbers(number):
    """Test that all these numbers are odd."""
    assert not is_even(number)


# ============================================================================
# PARAMETRIZATION - Multiple Parameters (Cartesian Product)
# ============================================================================

@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (5, 5, 10),
    (10, -5, 5),
    (0, 0, 0),
    (-3, -7, -10),
])
def test_addition(a, b, expected):
    """Test addition with multiple parameter sets."""
    calc = Calculator()
    assert calc.add(a, b) == expected


@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (20, 4, 5),
    (100, 10, 10),
    (7, 2, 3.5),
])
def test_division(a, b, expected):
    """Test division with multiple parameter sets."""
    calc = Calculator()
    assert calc.divide(a, b) == pytest.approx(expected)


# ============================================================================
# PARAMETRIZATION WITH IDS - Custom Test Names
# ============================================================================

@pytest.mark.parametrize("base, exponent, expected", [
    (2, 3, 8),
    (5, 2, 25),
    (10, 0, 1),
    (3, 4, 81),
], ids=["2^3", "5^2", "10^0", "3^4"])
def test_power_with_ids(base, exponent, expected):
    """Test power function with custom IDs."""
    calc = Calculator()
    assert calc.power(base, exponent) == expected


# ============================================================================
# PYTEST.PARAM() - Advanced Parametrization
# ============================================================================

@pytest.mark.parametrize("n, expected", [
    pytest.param(0, 1, id="zero"),
    pytest.param(1, 1, id="one"),
    pytest.param(5, 120, id="five"),
    pytest.param(10, 3628800, id="ten"),
])
def test_factorial_with_param(n, expected):
    """Test factorial using pytest.param()."""
    assert factorial(n) == expected


# ============================================================================
# PARAMETRIZATION WITH MARKS - Skip/Xfail Specific Cases
# ============================================================================

@pytest.mark.parametrize("number, expected", [
    (2, True),
    (3, True),
    (4, False),
    pytest.param(17, True, marks=pytest.mark.slow),
    pytest.param(97, True, marks=pytest.mark.slow),
])
def test_prime_numbers(number, expected):
    """Test prime number detection with some slow tests marked."""
    assert is_prime(number) == expected


@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (20, 4, 5),
    pytest.param(10, 0, None, marks=pytest.mark.xfail(reason="Division by zero")),
])
def test_division_with_xfail(a, b, expected):
    """Test division with expected failure for division by zero."""
    calc = Calculator()
    result = calc.divide(a, b)
    assert result == expected


# ============================================================================
# MULTIPLE PARAMETRIZE DECORATORS - Cartesian Product
# ============================================================================

@pytest.mark.parametrize("x", [1, 2, 3])
@pytest.mark.parametrize("y", [10, 20])
def test_multiple_decorators(x, y):
    """Test with multiple @parametrize decorators - creates cartesian product."""
    # This will run 3 x 2 = 6 times
    result = x + y
    assert result > 0
    assert result == x + y


# ============================================================================
# PARAMETRIZING WITH COMPLEX DATA STRUCTURES
# ============================================================================

@pytest.mark.parametrize("input_dict, expected_sum", [
    ({"a": 1, "b": 2, "c": 3}, 6),
    ({"x": 10, "y": 20}, 30),
    ({"value": 100}, 100),
])
def test_dict_sum(input_dict, expected_sum):
    """Test with dictionary parameters."""
    assert sum(input_dict.values()) == expected_sum


@pytest.mark.parametrize("numbers, expected", [
    ([1, 2, 3], 6),
    ([10, 20, 30], 60),
    ([], 0),
    ([5], 5),
])
def test_list_sum(numbers, expected):
    """Test with list parameters."""
    assert sum(numbers) == expected


# ============================================================================
# PARAMETRIZING FIXTURES
# ============================================================================

@pytest.fixture(params=[1, 2, 3, 4, 5])
def number_fixture(request):
    """Fixture that provides different numbers."""
    return request.param


def test_with_parametrized_fixture(number_fixture):
    """Test using parametrized fixture - runs multiple times."""
    assert number_fixture > 0
    assert isinstance(number_fixture, int)


# ============================================================================
# INDIRECT PARAMETRIZATION - Parametrize Fixture Values
# ============================================================================

@pytest.fixture
def calculator_with_value(request):
    """Fixture that receives parameter indirectly."""
    calc = Calculator()
    calc.value = request.param
    return calc


@pytest.mark.parametrize("calculator_with_value", [10, 20, 30], indirect=True)
def test_indirect_parametrization(calculator_with_value):
    """Test with indirect parametrization."""
    assert calculator_with_value.value in [10, 20, 30]


# ============================================================================
# PARAMETRIZE CLASS - Apply to All Methods
# ============================================================================

@pytest.mark.parametrize("value", [1, 2, 3])
class TestParametrizedClass:
    """All test methods receive the parametrized value."""
    
    def test_positive(self, value):
        """Test that value is positive."""
        assert value > 0
    
    def test_small(self, value):
        """Test that value is small."""
        assert value < 10


# ============================================================================
# DYNAMIC PARAMETRIZATION - Using pytest_generate_tests Hook
# ============================================================================

def pytest_generate_tests(metafunc):
    """Dynamically generate test parameters."""
    if "dynamic_number" in metafunc.fixturenames:
        # Generate parameters dynamically
        metafunc.parametrize("dynamic_number", range(1, 6))


def test_dynamic_parametrization(dynamic_number):
    """Test with dynamically generated parameters."""
    assert dynamic_number in [1, 2, 3, 4, 5]


# ============================================================================
# PARAMETRIZATION WITH TUPLES AND UNPACKING
# ============================================================================

@pytest.mark.parametrize("operation, a, b, expected", [
    ("add", 5, 3, 8),
    ("subtract", 10, 4, 6),
    ("multiply", 6, 7, 42),
    ("divide", 20, 5, 4),
])
def test_calculator_operations(operation, a, b, expected):
    """Test different calculator operations."""
    calc = Calculator()
    
    if operation == "add":
        result = calc.add(a, b)
    elif operation == "subtract":
        result = calc.subtract(a, b)
    elif operation == "multiply":
        result = calc.multiply(a, b)
    elif operation == "divide":
        result = calc.divide(a, b)
    
    assert result == expected


# ============================================================================
# PARAMETRIZATION WITH STRINGS
# ============================================================================

@pytest.mark.parametrize("text, expected_length", [
    ("hello", 5),
    ("pytest", 6),
    ("testing", 7),
    ("", 0),
])
def test_string_length(text, expected_length):
    """Test string lengths."""
    assert len(text) == expected_length


@pytest.mark.parametrize("email", [
    "user@example.com",
    "test.user@domain.co.uk",
    "admin@company.org",
])
def test_email_format(email):
    """Test email format validation."""
    assert "@" in email
    assert "." in email


# ============================================================================
# COMBINING MULTIPLE PARAMETRIZATIONS
# ============================================================================

@pytest.mark.parametrize("multiplier", [1, 2, 3])
@pytest.mark.parametrize("base", [10, 100])
def test_multiplication_combinations(multiplier, base):
    """Test multiplication with combinations of parameters."""
    result = multiplier * base
    assert result == multiplier * base
    assert result >= multiplier
