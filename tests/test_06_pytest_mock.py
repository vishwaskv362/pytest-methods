"""
Test 06: pytest-mock Plugin
=============================
This module demonstrates pytest-mock (mocker fixture):
- mocker.patch()
- mocker.spy()
- mocker.stub()
- mocker.Mock() and mocker.MagicMock()
- Easier syntax than unittest.mock
"""
import pytest
from src.calculator import Calculator
from src.business_logic import UserService, OrderService
from src.api_client import APIClient


# Note: pytest-mock provides 'mocker' fixture automatically


# ============================================================================
# MOCKER.PATCH - Simpler than unittest.mock.patch
# ============================================================================

def test_mocker_patch_simple(mocker):
    """Basic patch using mocker fixture."""
    # Patch with simple syntax
    mock_add = mocker.patch('src.calculator.add_numbers', return_value=100)
    
    from src.calculator import add_numbers
    result = add_numbers(1, 2, 3)
    
    assert result == 100
    mock_add.assert_called_once()


def test_mocker_patch_object(mocker):
    """Patch object method using mocker."""
    service = UserService()
    
    # Patch method on specific object
    mocker.patch.object(service, 'create_user', return_value=mocker.Mock(username="mocked"))
    
    user = service.create_user("test", "test@example.com", 25)
    assert user.username == "mocked"


def test_mocker_patch_multiple(mocker):
    """Patch multiple targets."""
    # Patch multiple things at once
    mocker.patch('src.calculator.add_numbers', return_value=10)
    mocker.patch('src.calculator.is_even', return_value=True)
    
    from src.calculator import add_numbers, is_even
    
    assert add_numbers(1, 2) == 10
    assert is_even(7) is True  # Mocked to always return True


# ============================================================================
# MOCKER.SPY - Monitor Real Object Calls
# ============================================================================

def test_mocker_spy(mocker):
    """Spy on real object - still works but records calls."""
    calc = Calculator()
    
    # Spy on the add method - method still works normally
    spy = mocker.spy(calc, 'add')
    
    result = calc.add(5, 3)
    
    # Real method was called and works
    assert result == 8
    
    # But we can verify it was called
    spy.assert_called_once_with(5, 3)
    assert spy.call_count == 1


def test_mocker_spy_on_function(mocker):
    """Spy on module-level function."""
    from src import calculator
    
    # Spy on the function
    spy = mocker.spy(calculator, 'add_numbers')
    
    # Call the real function
    result = calculator.add_numbers(1, 2, 3, 4)
    
    # Works normally
    assert result == 10
    
    # But we tracked the call
    spy.assert_called_once_with(1, 2, 3, 4)


# ============================================================================
# MOCKER.STUB - Create Stub (Mock without spec)
# ============================================================================

def test_mocker_stub(mocker):
    """Create a stub object."""
    stub = mocker.stub(name='my_stub')
    
    # Configure the stub
    stub.return_value = 42
    
    assert stub() == 42
    stub.assert_called_once()


# ============================================================================
# MOCKER.MOCK and MOCKER.MAGICMOCK
# ============================================================================

def test_mocker_mock(mocker):
    """Create Mock using mocker."""
    mock = mocker.Mock()
    mock.method.return_value = "result"
    
    assert mock.method() == "result"
    mock.method.assert_called_once()


def test_mocker_magic_mock(mocker):
    """Create MagicMock using mocker."""
    magic_mock = mocker.MagicMock()
    
    # Supports magic methods
    magic_mock.__len__.return_value = 5
    assert len(magic_mock) == 5


# ============================================================================
# MOCKER.PATCH with RETURN_VALUE
# ============================================================================

def test_mocker_patch_return_value(mocker):
    """Patch with return value directly."""
    mocker.patch('src.calculator.is_prime', return_value=True)
    
    from src.calculator import is_prime
    
    # Now always returns True
    assert is_prime(4) is True  # 4 is not prime, but mocked
    assert is_prime(100) is True


# ============================================================================
# MOCKER.PATCH with SIDE_EFFECT
# ============================================================================

def test_mocker_patch_side_effect(mocker):
    """Patch with side effect."""
    mocker.patch('src.calculator.factorial', side_effect=[1, 2, 6, 24, 120])
    
    from src.calculator import factorial
    
    assert factorial(0) == 1
    assert factorial(1) == 2
    assert factorial(2) == 6
    assert factorial(3) == 24
    assert factorial(4) == 120


def test_mocker_patch_side_effect_exception(mocker):
    """Patch to raise exception."""
    mocker.patch('src.calculator.factorial', side_effect=ValueError("Error"))
    
    from src.calculator import factorial
    
    with pytest.raises(ValueError, match="Error"):
        factorial(5)


# ============================================================================
# MOCKER.PATCH.DICT
# ============================================================================

def test_mocker_patch_dict(mocker):
    """Patch dictionary using mocker."""
    import os
    
    mocker.patch.dict(os.environ, {'TEST_KEY': 'test_value'})
    
    assert os.environ['TEST_KEY'] == 'test_value'


def test_mocker_patch_dict_clear(mocker):
    """Patch dictionary with clear."""
    my_dict = {'a': 1, 'b': 2}
    
    mocker.patch.dict(my_dict, {'c': 3}, clear=True)
    
    assert 'c' in my_dict
    assert 'a' not in my_dict


# ============================================================================
# MOCKER with CLASS METHODS
# ============================================================================

def test_mocker_patch_class_method(mocker):
    """Patch class method."""
    # Patch the entire class method
    mocker.patch.object(Calculator, 'add', return_value=999)
    
    calc = Calculator()
    assert calc.add(1, 2) == 999


def test_mocker_patch_class_init(mocker):
    """Mock class initialization."""
    mock_service = mocker.Mock()
    mocker.patch('src.business_logic.UserService', return_value=mock_service)
    
    from src.business_logic import UserService
    
    service = UserService()
    assert service is mock_service


# ============================================================================
# MOCKER.RESETALL - Reset All Mocks
# ============================================================================

def test_mocker_resetall(mocker):
    """Reset all mocks created by mocker."""
    mock1 = mocker.Mock()
    mock2 = mocker.Mock()
    
    mock1()
    mock2()
    
    assert mock1.called
    assert mock2.called
    
    mocker.resetall()
    
    # All mocks are reset
    assert not mock1.called
    assert not mock2.called


# ============================================================================
# MOCKER.STOPALL - Stop All Patches
# ============================================================================

def test_mocker_stopall(mocker):
    """Stop all patches."""
    mocker.patch('src.calculator.add_numbers', return_value=100)
    
    from src.calculator import add_numbers
    assert add_numbers(1, 2) == 100
    
    mocker.stopall()
    
    # After stopall, function works normally
    # Note: imports may need to be refreshed in real scenarios


# ============================================================================
# REALISTIC EXAMPLE - Service with Dependencies
# ============================================================================

def test_order_service_with_mocker(mocker):
    """Test OrderService with mocked dependencies."""
    # Create mock services
    mock_user_service = mocker.Mock()
    mock_product_service = mocker.Mock()
    
    # Configure mocks
    mock_user = mocker.Mock()
    mock_user.is_active = True
    mock_user_service.get_user.return_value = mock_user
    
    mock_product = mocker.Mock()
    mock_product.price = 100.0
    mock_product.stock = 10
    mock_product_service.get_product.return_value = mock_product
    mock_product_service.update_stock.return_value = True
    
    # Create service with mocked dependencies
    order_service = OrderService(mock_user_service, mock_product_service)
    
    # Create order
    order = order_service.create_order(user_id=1, product_id=1, quantity=2)
    
    # Verify order was created correctly
    assert order.user_id == 1
    assert order.product_id == 1
    assert order.quantity == 2
    assert order.total_price == 200.0
    
    # Verify mocks were called
    mock_user_service.get_user.assert_called_once_with(1)
    mock_product_service.get_product.assert_called_once_with(1)
    mock_product_service.update_stock.assert_called_once_with(1, -2)


# ============================================================================
# MOCKER with API CLIENT
# ============================================================================

def test_api_client_with_mocker(mocker):
    """Test API client with mocker."""
    # Mock requests module
    mock_response = mocker.Mock()
    mock_response.json.return_value = {"id": 1, "name": "Test User"}
    mock_response.status_code = 200
    
    mock_session = mocker.Mock()
    mock_session.get.return_value = mock_response
    
    # Patch requests.Session
    mocker.patch('src.api_client.requests.Session', return_value=mock_session)
    
    # Test the client
    client = APIClient("https://api.example.com")
    result = client.get("users/1")
    
    assert result["name"] == "Test User"


# ============================================================================
# MOCKER.SPY - Real-World Example
# ============================================================================

def test_spy_on_calculator_operations(mocker):
    """Spy on multiple calculator operations."""
    calc = Calculator()
    
    # Spy on multiple methods
    add_spy = mocker.spy(calc, 'add')
    multiply_spy = mocker.spy(calc, 'multiply')
    
    # Use the calculator
    result1 = calc.add(10, 5)
    result2 = calc.multiply(4, 3)
    result3 = calc.add(20, 30)
    
    # Verify results are correct
    assert result1 == 15
    assert result2 == 12
    assert result3 == 50
    
    # Verify calls
    assert add_spy.call_count == 2
    assert multiply_spy.call_count == 1
    
    add_spy.assert_any_call(10, 5)
    add_spy.assert_any_call(20, 30)


# ============================================================================
# MOCKER - Convenience Methods
# ============================================================================

def test_mocker_create_autospec(mocker):
    """Create autospec mock."""
    mock_calc = mocker.create_autospec(Calculator)
    
    # Configure mock
    mock_calc.add.return_value = 100
    
    assert mock_calc.add(1, 2) == 100


def test_mocker_async(mocker):
    """Mock async function (for async testing)."""
    async_mock = mocker.AsyncMock()
    async_mock.return_value = "async result"
    
    # Can be used with async/await
    import asyncio
    result = asyncio.run(async_mock())
    assert result == "async result"
