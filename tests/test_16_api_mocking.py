"""
Test 16: API Mocking with requests-mock
=========================================
This module demonstrates HTTP API testing and mocking.
"""
import pytest
import requests
import requests_mock
from src.api_client import APIClient, WeatherAPI, PaymentGateway


# ============================================================================
# BASIC REQUESTS-MOCK USAGE
# ============================================================================

def test_mock_get_request(requests_mock):
    """Test mocking a GET request."""
    # Setup mock
    requests_mock.get(
        "https://api.example.com/users",
        json=[{"id": 1, "name": "John"}],
        status_code=200
    )
    
    # Make request
    response = requests.get("https://api.example.com/users")
    
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "John"


def test_mock_post_request(requests_mock):
    """Test mocking a POST request."""
    requests_mock.post(
        "https://api.example.com/users",
        json={"id": 1, "name": "Alice", "status": "created"},
        status_code=201
    )
    
    response = requests.post("https://api.example.com/users", json={"name": "Alice"})
    
    assert response.status_code == 201
    assert response.json()["status"] == "created"


def test_mock_put_request(requests_mock):
    """Test mocking a PUT request."""
    requests_mock.put(
        "https://api.example.com/users/1",
        json={"id": 1, "name": "Updated Name"},
        status_code=200
    )
    
    response = requests.put("https://api.example.com/users/1", json={"name": "Updated Name"})
    
    assert response.status_code == 200


def test_mock_delete_request(requests_mock):
    """Test mocking a DELETE request."""
    requests_mock.delete(
        "https://api.example.com/users/1",
        status_code=204
    )
    
    response = requests.delete("https://api.example.com/users/1")
    
    assert response.status_code == 204


# ============================================================================
# API CLIENT TESTING
# ============================================================================

def test_api_client_get_users(requests_mock):
    """Test APIClient get_users method."""
    requests_mock.get(
        "https://api.example.com/users",
        json=[
            {"id": 1, "username": "alice"},
            {"id": 2, "username": "bob"}
        ]
    )
    
    client = APIClient("https://api.example.com", "test-key")
    users = client.get_users()
    
    assert len(users) == 2
    assert users[0]["username"] == "alice"


def test_api_client_get_user(requests_mock):
    """Test APIClient get_user method."""
    requests_mock.get(
        "https://api.example.com/users/1",
        json={"id": 1, "username": "alice", "email": "alice@example.com"}
    )
    
    client = APIClient("https://api.example.com")
    user = client.get_user(1)
    
    assert user["username"] == "alice"


def test_api_client_create_user(requests_mock):
    """Test APIClient create_user method."""
    requests_mock.post(
        "https://api.example.com/users",
        json={"id": 3, "username": "charlie", "email": "charlie@example.com"},
        status_code=201
    )
    
    client = APIClient("https://api.example.com")
    user = client.create_user("charlie", "charlie@example.com")
    
    assert user["id"] == 3


def test_api_client_update_user(requests_mock):
    """Test APIClient update_user method."""
    requests_mock.put(
        "https://api.example.com/users/1",
        json={"id": 1, "username": "alice_updated"}
    )
    
    client = APIClient("https://api.example.com")
    updated = client.update_user(1, username="alice_updated")
    
    assert updated["username"] == "alice_updated"


def test_api_client_delete_user(requests_mock):
    """Test APIClient delete_user method."""
    requests_mock.delete(
        "https://api.example.com/users/1",
        status_code=204
    )
    
    client = APIClient("https://api.example.com")
    result = client.delete_user(1)
    
    assert result is True


# ============================================================================
# WEATHER API TESTING
# ============================================================================

def test_weather_api_current(requests_mock):
    """Test WeatherAPI get_current_weather."""
    requests_mock.get(
        "https://api.weather.example.com/weather",
        json={
            "city": "London",
            "temperature": 15,
            "conditions": "Cloudy"
        }
    )
    
    api = WeatherAPI("test-api-key")
    weather = api.get_current_weather("London")
    
    assert weather["city"] == "London"
    assert weather["temperature"] == 15


def test_weather_api_forecast(requests_mock):
    """Test WeatherAPI get_forecast."""
    requests_mock.get(
        "https://api.weather.example.com/forecast",
        json={
            "city": "Paris",
            "forecast": [
                {"day": 1, "temp": 18},
                {"day": 2, "temp": 20},
                {"day": 3, "temp": 19}
            ]
        }
    )
    
    api = WeatherAPI("test-api-key")
    forecast = api.get_forecast("Paris", days=3)
    
    assert len(forecast["forecast"]) == 3


# ============================================================================
# PAYMENT GATEWAY TESTING
# ============================================================================

def test_payment_gateway_process(requests_mock):
    """Test PaymentGateway process_payment."""
    requests_mock.post(
        "https://api.payment.example.com/charges",
        json={
            "id": "ch_123",
            "amount": 10000,
            "status": "succeeded"
        }
    )
    
    gateway = PaymentGateway("test_key", "test_secret")
    result = gateway.process_payment(100.00, "USD", "tok_visa")
    
    assert result["status"] == "succeeded"


def test_payment_gateway_refund(requests_mock):
    """Test PaymentGateway refund_payment."""
    requests_mock.post(
        "https://api.payment.example.com/refunds",
        json={
            "id": "re_123",
            "status": "refunded"
        }
    )
    
    gateway = PaymentGateway("test_key", "test_secret")
    result = gateway.refund_payment("ch_123")
    
    assert result["status"] == "refunded"


def test_payment_gateway_status(requests_mock):
    """Test PaymentGateway get_payment_status."""
    requests_mock.get(
        "https://api.payment.example.com/charges/ch_123",
        json={
            "id": "ch_123",
            "status": "succeeded"
        }
    )
    
    gateway = PaymentGateway("test_key", "test_secret")
    status = gateway.get_payment_status("ch_123")
    
    assert status == "succeeded"


# ============================================================================
# ERROR HANDLING
# ============================================================================

def test_api_404_error(requests_mock):
    """Test handling 404 errors."""
    requests_mock.get(
        "https://api.example.com/users/999",
        status_code=404
    )
    
    with pytest.raises(requests.exceptions.HTTPError):
        client = APIClient("https://api.example.com")
        client.get_user(999)


def test_api_500_error(requests_mock):
    """Test handling server errors."""
    requests_mock.get(
        "https://api.example.com/users",
        status_code=500
    )
    
    with pytest.raises(requests.exceptions.HTTPError):
        client = APIClient("https://api.example.com")
        client.get_users()


# ============================================================================
# REQUEST MATCHING
# ============================================================================

def test_request_matching_with_params(requests_mock):
    """Test request matching with query parameters."""
    requests_mock.get(
        "https://api.example.com/search",
        json={"results": [{"id": 1}]}
    )
    
    response = requests.get("https://api.example.com/search", params={"q": "test"})
    assert response.status_code == 200


def test_request_matching_headers(requests_mock):
    """Test request matching with headers."""
    requests_mock.get(
        "https://api.example.com/data",
        request_headers={"Authorization": "Bearer token123"},
        json={"data": "secret"}
    )
    
    response = requests.get(
        "https://api.example.com/data",
        headers={"Authorization": "Bearer token123"}
    )
    assert response.json()["data"] == "secret"


# ============================================================================
# MULTIPLE RESPONSES
# ============================================================================

def test_multiple_responses(requests_mock):
    """Test multiple responses to same endpoint."""
    requests_mock.get(
        "https://api.example.com/counter",
        [
            {"json": {"count": 1}},
            {"json": {"count": 2}},
            {"json": {"count": 3}}
        ]
    )
    
    assert requests.get("https://api.example.com/counter").json()["count"] == 1
    assert requests.get("https://api.example.com/counter").json()["count"] == 2
    assert requests.get("https://api.example.com/counter").json()["count"] == 3


# ============================================================================
# CALLBACK RESPONSES
# ============================================================================

def test_callback_response(requests_mock):
    """Test response using callback."""
    def custom_callback(request, context):
        context.status_code = 200
        return {"custom": "response", "url": request.url}
    
    requests_mock.get(
        "https://api.example.com/callback",
        json=custom_callback
    )
    
    response = requests.get("https://api.example.com/callback")
    assert "callback" in response.json()["url"]
