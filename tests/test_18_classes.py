"""
Test 18: Class-Based Tests
============================
This module demonstrates class-based test organization.
"""
import pytest
from src.calculator import Calculator
from src.business_logic import UserService, ProductService


# ============================================================================
# BASIC TEST CLASS
# ============================================================================

class TestCalculator:
    """Group calculator tests in a class."""
    
    def test_addition(self):
        """Test addition."""
        calc = Calculator()
        assert calc.add(2, 3) == 5
    
    def test_subtraction(self):
        """Test subtraction."""
        calc = Calculator()
        assert calc.subtract(10, 4) == 6
    
    def test_multiplication(self):
        """Test multiplication."""
        calc = Calculator()
        assert calc.multiply(3, 4) == 12
    
    def test_division(self):
        """Test division."""
        calc = Calculator()
        assert calc.divide(10, 2) == 5


# ============================================================================
# CLASS WITH SETUP/TEARDOWN
# ============================================================================

class TestWithSetup:
    """Test class with setup and teardown methods."""
    
    def setup_method(self):
        """Run before each test method."""
        self.calc = Calculator()
        self.test_value = 10
    
    def teardown_method(self):
        """Run after each test method."""
        self.calc = None
    
    def test_using_setup(self):
        """Test using setup data."""
        result = self.calc.add(self.test_value, 5)
        assert result == 15
    
    def test_another_using_setup(self):
        """Another test using setup data."""
        result = self.calc.multiply(self.test_value, 2)
        assert result == 20


# ============================================================================
# CLASS-LEVEL SETUP/TEARDOWN
# ============================================================================

class TestWithClassSetup:
    """Test class with class-level setup."""
    
    @classmethod
    def setup_class(cls):
        """Run once before all tests in class."""
        cls.shared_calc = Calculator()
        print("\nSetup: Class-level calculator created")
    
    @classmethod
    def teardown_class(cls):
        """Run once after all tests in class."""
        cls.shared_calc = None
        print("\nTeardown: Class-level calculator destroyed")
    
    def test_first(self):
        """First test."""
        result = self.shared_calc.add(1, 1)
        assert result == 2
    
    def test_second(self):
        """Second test using same calculator."""
        result = self.shared_calc.add(2, 2)
        assert result == 4


# ============================================================================
# CLASS WITH FIXTURES
# ============================================================================

class TestWithFixtures:
    """Test class using fixtures."""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Fixture automatically used by all tests."""
        self.service = UserService()
        yield
        self.service = None
    
    def test_create_user(self):
        """Test creating user."""
        user = self.service.create_user("testuser", "test@example.com", 25)
        assert user.username == "testuser"
    
    def test_get_user(self):
        """Test getting user."""
        user = self.service.create_user("alice", "alice@example.com", 30)
        retrieved = self.service.get_user(user.id)
        assert retrieved.username == "alice"


# ============================================================================
# NESTED TEST CLASSES
# ============================================================================

class TestUserService:
    """Tests for UserService."""
    
    class TestUserCreation:
        """Nested tests for user creation."""
        
        def test_valid_user(self):
            """Test creating valid user."""
            service = UserService()
            user = service.create_user("testuser", "test@example.com", 25)
            assert user is not None
        
        def test_invalid_username(self):
            """Test invalid username."""
            service = UserService()
            with pytest.raises(ValueError):
                service.create_user("", "test@example.com", 25)
    
    class TestUserRetrieval:
        """Nested tests for user retrieval."""
        
        def test_existing_user(self):
            """Test retrieving existing user."""
            service = UserService()
            user = service.create_user("testuser", "test@example.com", 25)
            retrieved = service.get_user(user.id)
            assert retrieved is not None
        
        def test_nonexistent_user(self):
            """Test retrieving non-existent user."""
            service = UserService()
            user = service.get_user(999)
            assert user is None


# ============================================================================
# CLASS WITH PARAMETRIZED TESTS
# ============================================================================

@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (10, 20, 30),
    (-5, 5, 0),
])
class TestParametrizedClass:
    """Class with parametrized tests."""
    
    def test_addition(self, a, b, expected):
        """Test addition with parameters."""
        calc = Calculator()
        assert calc.add(a, b) == expected
    
    def test_commutative(self, a, b, expected):
        """Test commutativity with parameters."""
        calc = Calculator()
        assert calc.add(a, b) == calc.add(b, a)


# ============================================================================
# CLASS WITH MARKERS
# ============================================================================

@pytest.mark.unit
class TestMarkedClass:
    """All tests in this class have 'unit' marker."""
    
    def test_one(self):
        """Test one."""
        assert True
    
    def test_two(self):
        """Test two."""
        assert True
    
    @pytest.mark.slow
    def test_three(self):
        """Test three with additional marker."""
        assert True


# ============================================================================
# CLASS WITH SHARED STATE (use cautiously)
# ============================================================================

class TestSharedState:
    """Test class with shared state."""
    
    counter = 0
    
    def test_increment_1(self):
        """First increment test."""
        TestSharedState.counter += 1
        assert TestSharedState.counter >= 1
    
    def test_increment_2(self):
        """Second increment test."""
        TestSharedState.counter += 1
        assert TestSharedState.counter >= 1


# ============================================================================
# CLASS USING CLASS-SCOPED FIXTURE
# ============================================================================

class TestWithClassFixture:
    """Tests using class-scoped fixture."""
    
    @pytest.fixture(scope="class")
    def service(self):
        """Class-scoped service fixture."""
        return ProductService()
    
    def test_add_product(self, service):
        """Test adding product."""
        product = service.add_product("Test", 10.0, 5, "Category")
        assert product.name == "Test"
    
    def test_get_product(self, service):
        """Test getting product - shares service with previous test."""
        products = service.get_available_products()
        assert len(products) >= 0


# ============================================================================
# TEST INHERITANCE
# ============================================================================

class BaseTest:
    """Base test class with common functionality."""
    
    def setup_method(self):
        """Common setup."""
        self.calc = Calculator()


class TestAddition(BaseTest):
    """Tests that inherit from BaseTest."""
    
    def test_positive_numbers(self):
        """Test addition with positive numbers."""
        assert self.calc.add(5, 3) == 8
    
    def test_negative_numbers(self):
        """Test addition with negative numbers."""
        assert self.calc.add(-5, -3) == -8


class TestMultiplication(BaseTest):
    """Another class inheriting from BaseTest."""
    
    def test_positive_numbers(self):
        """Test multiplication with positive numbers."""
        assert self.calc.multiply(5, 3) == 15
    
    def test_by_zero(self):
        """Test multiplication by zero."""
        assert self.calc.multiply(5, 0) == 0
