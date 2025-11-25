"""
API client for testing HTTP requests and mocking.
"""
import requests
from typing import Dict, Optional, List


class APIClient:
    """HTTP API client for external services."""
    
    def __init__(self, base_url: str, api_key: Optional[str] = None):
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.session = requests.Session()
        
        if api_key:
            self.session.headers.update({'Authorization': f'Bearer {api_key}'})
    
    def get(self, endpoint: str, params: Optional[Dict] = None) -> Dict:
        """Make GET request."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.get(url, params=params)
        response.raise_for_status()
        return response.json()
    
    def post(self, endpoint: str, data: Optional[Dict] = None) -> Dict:
        """Make POST request."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.post(url, json=data)
        response.raise_for_status()
        return response.json()
    
    def put(self, endpoint: str, data: Optional[Dict] = None) -> Dict:
        """Make PUT request."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.put(url, json=data)
        response.raise_for_status()
        return response.json()
    
    def delete(self, endpoint: str) -> bool:
        """Make DELETE request."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.delete(url)
        response.raise_for_status()
        return response.status_code == 204
    
    def get_users(self) -> List[Dict]:
        """Get all users from API."""
        return self.get('users')
    
    def get_user(self, user_id: int) -> Dict:
        """Get single user by ID."""
        return self.get(f'users/{user_id}')
    
    def create_user(self, username: str, email: str) -> Dict:
        """Create a new user."""
        data = {'username': username, 'email': email}
        return self.post('users', data)
    
    def update_user(self, user_id: int, **kwargs) -> Dict:
        """Update user data."""
        return self.put(f'users/{user_id}', kwargs)
    
    def delete_user(self, user_id: int) -> bool:
        """Delete a user."""
        return self.delete(f'users/{user_id}')


class WeatherAPI:
    """Weather API client for testing external services."""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = 'https://api.weather.example.com'
    
    def get_current_weather(self, city: str) -> Dict:
        """Get current weather for a city."""
        response = requests.get(
            f'{self.base_url}/weather',
            params={'q': city, 'appid': self.api_key}
        )
        response.raise_for_status()
        return response.json()
    
    def get_forecast(self, city: str, days: int = 5) -> Dict:
        """Get weather forecast."""
        response = requests.get(
            f'{self.base_url}/forecast',
            params={'q': city, 'days': days, 'appid': self.api_key}
        )
        response.raise_for_status()
        return response.json()


class PaymentGateway:
    """Payment gateway client for testing payment processing."""
    
    def __init__(self, api_key: str, secret_key: str):
        self.api_key = api_key
        self.secret_key = secret_key
        self.base_url = 'https://api.payment.example.com'
    
    def process_payment(self, amount: float, currency: str, card_token: str) -> Dict:
        """Process a payment."""
        if amount <= 0:
            raise ValueError("Amount must be positive")
        
        response = requests.post(
            f'{self.base_url}/charges',
            json={
                'amount': int(amount * 100),  # Convert to cents
                'currency': currency,
                'source': card_token
            },
            auth=(self.api_key, self.secret_key)
        )
        response.raise_for_status()
        return response.json()
    
    def refund_payment(self, charge_id: str) -> Dict:
        """Refund a payment."""
        response = requests.post(
            f'{self.base_url}/refunds',
            json={'charge': charge_id},
            auth=(self.api_key, self.secret_key)
        )
        response.raise_for_status()
        return response.json()
    
    def get_payment_status(self, charge_id: str) -> str:
        """Get payment status."""
        response = requests.get(
            f'{self.base_url}/charges/{charge_id}',
            auth=(self.api_key, self.secret_key)
        )
        response.raise_for_status()
        return response.json()['status']
