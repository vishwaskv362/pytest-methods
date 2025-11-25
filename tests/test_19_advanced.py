"""
Test 19: Advanced Patterns
============================
This module demonstrates advanced pytest patterns and techniques.
"""
import pytest
import warnings


# ============================================================================
# CUSTOM MARKERS USAGE
# ============================================================================

@pytest.mark.priority("high")
@pytest.mark.smoke
def test_critical_functionality():
    """Critical test with custom markers."""
    assert True


# ============================================================================
# DYNAMIC TEST GENERATION
# ============================================================================

def pytest_generate_tests(metafunc):
    """Dynamically generate tests."""
    if "dynamic_value" in metafunc.fixturenames:
        metafunc.parametrize("dynamic_value", [1, 2, 3, 4, 5])


def test_dynamic_generation(dynamic_value):
    """Test with dynamically generated parameters."""
    assert dynamic_value in range(1, 6)


# ============================================================================
# CONDITIONAL SKIP AT MODULE LEVEL
# ============================================================================

import sys
pytestmark = pytest.mark.skipif(
    sys.version_info < (3, 7),
    reason="Requires Python 3.7+"
)


# ============================================================================
# TEST DATA CLASSES
# ============================================================================

@pytest.mark.dataclass
class TestData:
    """Using dataclass pattern for test data."""
    
    def test_with_data_structure(self):
        """Test using structured data."""
        test_data = {
            "users": [
                {"name": "Alice", "age": 25},
                {"name": "Bob", "age": 30}
            ],
            "products": [
                {"name": "Laptop", "price": 999.99}
            ]
        }
        
        assert len(test_data["users"]) == 2
        assert test_data["products"][0]["price"] < 1000


# ============================================================================
# FIXTURE FINALIZATION PATTERNS
# ============================================================================

@pytest.fixture
def resource_with_multiple_finalizers(request):
    """Fixture with multiple finalizers."""
    resource = []
    
    def finalizer1():
        resource.append("finalizer1")
    
    def finalizer2():
        resource.append("finalizer2")
    
    request.addfinalizer(finalizer1)
    request.addfinalizer(finalizer2)
    
    return resource


def test_multiple_finalizers(resource_with_multiple_finalizers):
    """Test with multiple finalizers."""
    assert isinstance(resource_with_multiple_finalizers, list)


# ============================================================================
# INDIRECT PARAMETRIZATION
# ============================================================================

@pytest.fixture
def computed_value(request):
    """Fixture that computes value from parameter."""
    return request.param * 2


@pytest.mark.parametrize("computed_value", [1, 2, 3], indirect=True)
def test_indirect_param(computed_value):
    """Test with indirect parametrization."""
    assert computed_value in [2, 4, 6]


# ============================================================================
# CUSTOM ASSERTION HELPERS
# ============================================================================

def assert_valid_user(user):
    """Custom assertion helper."""
    assert user.username is not None
    assert "@" in user.email
    assert user.age >= 0


def test_with_custom_assertion():
    """Test using custom assertion."""
    from src.models import User
    user = User(username="test", email="test@example.com", age=25)
    assert_valid_user(user)


# ============================================================================
# WARNINGS TESTING
# ============================================================================

def test_warning_context():
    """Test with warnings context."""
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        warnings.warn("test warning", UserWarning)
        
        assert len(w) == 1
        assert issubclass(w[0].category, UserWarning)


# ============================================================================
# APPROX WITH DIFFERENT TOLERANCES
# ============================================================================

def test_approx_relative():
    """Test approx with relative tolerance."""
    assert 100 == pytest.approx(99, rel=0.02)  # 2% tolerance


def test_approx_absolute():
    """Test approx with absolute tolerance."""
    assert 100 == pytest.approx(100.5, abs=1)  # ±1 tolerance


# ============================================================================
# RAISES WITH MULTIPLE EXCEPTIONS
# ============================================================================

def test_multiple_exception_types():
    """Test expecting multiple exception types."""
    def risky_function():
        import random
        if random.choice([True, False]):
            raise ValueError("Value error")
        else:
            raise TypeError("Type error")
    
    with pytest.raises((ValueError, TypeError)):
        risky_function()


# ============================================================================
# DOCTEST INTEGRATION
# ============================================================================

def add(a, b):
    """
    Add two numbers.
    
    >>> add(2, 3)
    5
    >>> add(-1, 1)
    0
    """
    return a + b


# Run with: pytest --doctest-modules


# ============================================================================
# CUSTOM MARKERS WITH DATA
# ============================================================================

@pytest.mark.issue(ticket="JIRA-123", description="Bug fix")
def test_with_issue_marker():
    """Test linked to specific issue."""
    assert True


# ============================================================================
# COLLECTING TEST METADATA
# ============================================================================

def test_collect_metadata(request):
    """Test that collects its own metadata."""
    test_name = request.node.name
    module_name = request.module.__name__
    
    assert "metadata" in test_name
    assert "test_19" in module_name


# ============================================================================
# FIXTURE CACHING STRATEGIES
# ============================================================================

@pytest.fixture(scope="session")
def expensive_session_resource():
    """Expensive resource created once per session."""
    print("\nCreating expensive resource...")
    return {"data": "expensive"}


def test_uses_expensive_resource_1(expensive_session_resource):
    """Test using expensive resource."""
    assert expensive_session_resource["data"] == "expensive"


def test_uses_expensive_resource_2(expensive_session_resource):
    """Another test using same resource."""
    assert "data" in expensive_session_resource


# ============================================================================
# TEST ORDERING (requires pytest-ordering plugin, but showing pattern)
# ============================================================================

def test_should_run_first():
    """Test that should run first."""
    assert True


def test_should_run_last():
    """Test that should run last."""
    assert True


# ============================================================================
# STDOUT/STDERR COMPARISON
# ============================================================================

def test_print_comparison(capsys):
    """Test comparing multiple prints."""
    print("Line 1")
    print("Line 2")
    print("Line 3")
    
    captured = capsys.readouterr()
    lines = captured.out.strip().split('\n')
    
    assert len(lines) == 3
    assert lines == ["Line 1", "Line 2", "Line 3"]


# ============================================================================
# CONDITIONAL FIXTURES
# ============================================================================

@pytest.fixture
def conditional_fixture(request):
    """Fixture with conditional behavior."""
    if hasattr(request, 'param') and request.param == 'special':
        return "special_value"
    return "normal_value"


def test_normal_fixture(conditional_fixture):
    """Test with normal fixture behavior."""
    assert conditional_fixture == "normal_value"


# ============================================================================
# MULTIPLE FIXTURE SCOPES IN ONE TEST
# ============================================================================

def test_multiple_scopes(session_config, calculator, tmp_path):
    """Test using fixtures with different scopes."""
    # session_config: session scope
    # calculator: function scope  
    # tmp_path: function scope
    
    assert "api_url" in session_config
    assert calculator is not None
    assert tmp_path.exists()


# ============================================================================
# ADVANCED PARAMETRIZATION
# ============================================================================

@pytest.mark.parametrize("x", [1, 2])
@pytest.mark.parametrize("y", [3, 4])
@pytest.mark.parametrize("z", [5, 6])
def test_triple_parametrization(x, y, z):
    """Test with triple parametrization - creates 2x2x2=8 tests."""
    assert x + y + z > 0


# ============================================================================
# USING FIXTURES AS DECORATORS
# ============================================================================

@pytest.fixture
def important_data():
    """Important data fixture."""
    return {"key": "value"}


@pytest.mark.usefixtures("important_data")
def test_uses_fixture_via_decorator():
    """Test using fixture via decorator."""
    # Fixture runs but value not directly accessible unless stored elsewhere
    assert True


# ============================================================================
# ERROR ON FIXTURE
# ============================================================================

@pytest.fixture
def might_fail():
    """Fixture that might fail setup."""
    # Could fail during setup
    return "success"


def test_with_potentially_failing_fixture(might_fail):
    """Test with fixture that might fail."""
    assert might_fail == "success"
