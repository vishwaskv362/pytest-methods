"""
Test 05: Mocking with unittest.mock
=====================================
This module demonstrates unittest.mock patterns:
- Mock and MagicMock
- patch decorator and context manager
- patch.object
- patch.dict
- Mock specifications
- Return values and side effects
- Mock assertions
"""
import pytest
from unittest.mock import Mock, MagicMock, patch, call, PropertyMock
from src.api_client import APIClient, WeatherAPI, PaymentGateway
from src.business_logic import UserService, ProductService


# ============================================================================
# BASIC MOCK - Mock() and MagicMock()
# ============================================================================

def test_basic_mock():
    """Create a basic mock object."""
    mock = Mock()
    
    # Mock can be called
    mock()
    assert mock.called
    assert mock.call_count == 1
    
    # Mock can have attributes
    mock.some_attribute = "value"
    assert mock.some_attribute == "value"
    
    # Mock can have methods
    mock.some_method.return_value = 42
    assert mock.some_method() == 42


def test_magic_mock():
    """MagicMock supports magic methods."""
    mock = MagicMock()
    
    # Supports len()
    mock.__len__.return_value = 5
    assert len(mock) == 5
    
    # Supports iteration
    mock.__iter__.return_value = iter([1, 2, 3])
    assert list(mock) == [1, 2, 3]
    
    # Supports context manager
    with mock:
        pass
    assert mock.__enter__.called


# ============================================================================
# MOCK RETURN VALUES
# ============================================================================

def test_mock_return_value():
    """Set mock return value."""
    mock_func = Mock(return_value=42)
    
    assert mock_func() == 42
    assert mock_func() == 42  # Always returns same value


def test_mock_different_return_values():
    """Mock method with different return values."""
    service = Mock()
    service.get_data.return_value = {"status": "success"}
    
    result = service.get_data()
    assert result["status"] == "success"


# ============================================================================
# MOCK SIDE EFFECTS
# ============================================================================

def test_mock_side_effect_exception():
    """Mock that raises an exception."""
    mock_func = Mock(side_effect=ValueError("Something went wrong"))
    
    with pytest.raises(ValueError, match="Something went wrong"):
        mock_func()


def test_mock_side_effect_multiple_values():
    """Mock with multiple return values using side_effect."""
    mock_func = Mock(side_effect=[1, 2, 3, ValueError("Done")])
    
    assert mock_func() == 1
    assert mock_func() == 2
    assert mock_func() == 3
    
    with pytest.raises(ValueError, match="Done"):
        mock_func()


def test_mock_side_effect_function():
    """Mock with function as side effect."""
    def custom_side_effect(x):
        return x * 2
    
    mock_func = Mock(side_effect=custom_side_effect)
    
    assert mock_func(5) == 10
    assert mock_func(10) == 20


# ============================================================================
# MOCK ASSERTIONS - Verify Mock Calls
# ============================================================================

def test_mock_call_assertions():
    """Test various mock call assertions."""
    mock = Mock()
    
    mock("arg1", "arg2", keyword="value")
    
    # Verify mock was called
    assert mock.called
    mock.assert_called()
    
    # Verify call count
    assert mock.call_count == 1
    
    # Verify called with specific arguments
    mock.assert_called_with("arg1", "arg2", keyword="value")
    mock.assert_called_once_with("arg1", "arg2", keyword="value")


def test_mock_any_call():
    """Test mock was called with any of several patterns."""
    mock = Mock()
    
    mock("call1")
    mock("call2")
    mock("call3")
    
    # Verify any of these calls happened
    assert call("call1") in mock.call_args_list
    assert call("call2") in mock.call_args_list
    
    # Check total calls
    assert mock.call_count == 3


# ============================================================================
# PATCH DECORATOR - Patch During Test Execution
# ============================================================================

@patch('src.api_client.requests.get')
def test_patch_decorator(mock_get):
    """Test using @patch decorator."""
    # Configure mock response
    mock_response = Mock()
    mock_response.json.return_value = {"result": "success"}
    mock_response.status_code = 200
    mock_get.return_value = mock_response
    
    # Code that uses requests.get will use our mock
    import requests
    response = requests.get("https://api.example.com")
    
    assert response.json()["result"] == "success"
    mock_get.assert_called_once()


@patch('src.business_logic.UserService.create_user')
def test_patch_method(mock_create_user):
    """Patch a class method."""
    from src.models import User
    
    # Configure mock to return a user
    mock_user = User(id=1, username="testuser", email="test@example.com", age=25)
    mock_create_user.return_value = mock_user
    
    service = UserService()
    user = service.create_user("testuser", "test@example.com", 25)
    
    assert user.username == "testuser"
    mock_create_user.assert_called_once()


# ============================================================================
# PATCH CONTEXT MANAGER
# ============================================================================

def test_patch_context_manager():
    """Use patch as context manager."""
    with patch('src.calculator.add_numbers') as mock_add:
        mock_add.return_value = 100
        
        from src.calculator import add_numbers
        result = add_numbers(1, 2, 3)
        
        assert result == 100
        mock_add.assert_called_once_with(1, 2, 3)


def test_multiple_patches_context_manager():
    """Multiple patches with context manager."""
    with patch('src.business_logic.UserService') as mock_user_service, \
         patch('src.business_logic.ProductService') as mock_product_service:
        
        # Both are now mocked
        mock_user_service.return_value = Mock()
        mock_product_service.return_value = Mock()
        
        assert mock_user_service.called == False
        assert mock_product_service.called == False


# ============================================================================
# PATCH.OBJECT - Patch Specific Object
# ============================================================================

def test_patch_object():
    """Patch specific object or method."""
    service = UserService()
    
    with patch.object(service, 'create_user', return_value=Mock(username="mocked")):
        user = service.create_user("any", "any@example.com", 25)
        assert user.username == "mocked"


def test_patch_object_attribute():
    """Patch object attribute."""
    from src.calculator import Calculator
    
    calc = Calculator()
    
    with patch.object(calc, 'add', return_value=999):
        result = calc.add(1, 2)
        assert result == 999


# ============================================================================
# PATCH.DICT - Patch Dictionary
# ============================================================================

def test_patch_dict():
    """Patch dictionary values."""
    import os
    
    original_path = os.environ.get('PATH')
    
    with patch.dict(os.environ, {'TEST_VAR': 'test_value'}):
        assert os.environ['TEST_VAR'] == 'test_value'
    
    # After context, dictionary is restored
    assert 'TEST_VAR' not in os.environ


def test_patch_dict_clear():
    """Patch dictionary with clear."""
    my_dict = {'a': 1, 'b': 2}
    
    with patch.dict(my_dict, {'c': 3}, clear=True):
        # Original keys are cleared, only 'c' exists
        assert 'c' in my_dict
        assert 'a' not in my_dict
    
    # After context, dictionary is restored
    assert my_dict == {'a': 1, 'b': 2}


# ============================================================================
# MOCK SPECIFICATIONS - Type Safety
# ============================================================================

def test_mock_spec():
    """Mock with spec - only allows existing attributes."""
    from src.calculator import Calculator
    
    # Mock with spec based on Calculator class
    mock_calc = Mock(spec=Calculator)
    
    # Can access real Calculator methods
    mock_calc.add.return_value = 10
    assert mock_calc.add(5, 5) == 10
    
    # Cannot access non-existent methods (will raise AttributeError)
    with pytest.raises(AttributeError):
        mock_calc.nonexistent_method()


def test_mock_spec_set():
    """Mock with spec_set - stricter spec."""
    from src.calculator import Calculator
    
    mock_calc = Mock(spec_set=Calculator)
    
    # Cannot set attributes that don't exist in Calculator
    with pytest.raises(AttributeError):
        mock_calc.new_attribute = "value"


# ============================================================================
# CHAINING MOCKS
# ============================================================================

def test_chained_mock_calls():
    """Test chained method calls."""
    mock = Mock()
    mock.method1().method2().method3.return_value = "result"
    
    result = mock.method1().method2().method3()
    assert result == "result"


def test_nested_mock_attributes():
    """Test nested attribute access."""
    mock = Mock()
    mock.attr1.attr2.attr3 = "deep_value"
    
    assert mock.attr1.attr2.attr3 == "deep_value"


# ============================================================================
# MOCK PROPERTY
# ============================================================================

def test_property_mock():
    """Mock a property."""
    from src.models import User
    
    with patch.object(User, 'is_adult', new_callable=PropertyMock) as mock_property:
        mock_property.return_value = True
        
        user = User(username="test", email="test@example.com", age=15)
        # Even though age is 15, is_adult returns True (mocked)
        assert user.is_adult is True


# ============================================================================
# MOCK ARGUMENTS - ANY, call
# ============================================================================

def test_mock_with_any():
    """Use ANY to match any argument."""
    from unittest.mock import ANY
    
    mock = Mock()
    mock("arg1", 123, keyword="value")
    
    # ANY matches any value
    mock.assert_called_with("arg1", ANY, keyword="value")
    mock.assert_called_with(ANY, 123, keyword=ANY)


# ============================================================================
# RESETTING MOCKS
# ============================================================================

def test_reset_mock():
    """Reset mock state."""
    mock = Mock()
    
    mock("first call")
    assert mock.called
    assert mock.call_count == 1
    
    # Reset the mock
    mock.reset_mock()
    
    assert not mock.called
    assert mock.call_count == 0


# ============================================================================
# ATTACH MOCK - Adding Child Mocks
# ============================================================================

def test_attach_mock():
    """Attach child mocks to parent."""
    parent = Mock()
    child = Mock(return_value="child_result")
    
    parent.attach_mock(child, 'child_method')
    
    result = parent.child_method()
    assert result == "child_result"


# ============================================================================
# AUTOSPEC - Automatic Spec
# ============================================================================

@patch('src.calculator.Calculator', autospec=True)
def test_autospec(MockCalculator):
    """Test with autospec - automatically matches signature."""
    mock_instance = MockCalculator.return_value
    mock_instance.add.return_value = 15
    
    calc = MockCalculator()
    result = calc.add(5, 10)
    assert result == 15


# ============================================================================
# REALISTIC EXAMPLE - Mocking API Client
# ============================================================================

@patch('src.api_client.requests.Session')
def test_api_client_mocked(mock_session):
    """Test API client with mocked requests."""
    # Setup mock
    mock_response = Mock()
    mock_response.json.return_value = [{"id": 1, "username": "testuser"}]
    mock_response.status_code = 200
    
    mock_session_instance = Mock()
    mock_session_instance.get.return_value = mock_response
    mock_session.return_value = mock_session_instance
    
    # Test
    client = APIClient("https://api.example.com")
    users = client.get_users()
    
    assert len(users) == 1
    assert users[0]["username"] == "testuser"
