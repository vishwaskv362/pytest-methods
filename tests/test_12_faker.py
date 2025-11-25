"""
Test 12: Faker Library
========================
This module demonstrates Faker for generating realistic test data.
"""
import pytest
from faker import Faker


fake = Faker()


# ============================================================================
# BASIC FAKER USAGE
# ============================================================================

def test_faker_basic():
    """Basic Faker data generation."""
    name = fake.name()
    email = fake.email()
    address = fake.address()
    
    assert isinstance(name, str)
    assert "@" in email
    assert isinstance(address, str)


def test_faker_personal_data():
    """Generate personal data."""
    first_name = fake.first_name()
    last_name = fake.last_name()
    phone = fake.phone_number()
    ssn = fake.ssn()
    
    assert len(first_name) > 0
    assert len(last_name) > 0
    assert len(phone) > 0


def test_faker_internet_data():
    """Generate internet-related data."""
    email = fake.email()
    username = fake.user_name()
    url = fake.url()
    ipv4 = fake.ipv4()
    
    assert "@" in email
    assert "." in email
    assert len(username) > 0
    assert "http" in url


def test_faker_addresses():
    """Generate address data."""
    street = fake.street_address()
    city = fake.city()
    state = fake.state()
    zipcode = fake.zipcode()
    country = fake.country()
    
    assert len(street) > 0
    assert len(city) > 0


def test_faker_company_data():
    """Generate company data."""
    company = fake.company()
    job = fake.job()
    catch_phrase = fake.catch_phrase()
    
    assert len(company) > 0
    assert len(job) > 0


def test_faker_dates():
    """Generate date/time data."""
    from datetime import datetime
    
    date = fake.date()
    time = fake.time()
    datetime_obj = fake.date_time()
    
    assert isinstance(datetime_obj, datetime)


def test_faker_lorem_text():
    """Generate lorem ipsum text."""
    word = fake.word()
    sentence = fake.sentence()
    paragraph = fake.paragraph()
    text = fake.text()
    
    assert len(word) > 0
    assert len(sentence) > len(word)
    assert len(paragraph) > len(sentence)


def test_faker_numbers():
    """Generate random numbers."""
    random_int = fake.random_int(min=1, max=100)
    random_digit = fake.random_digit()
    
    assert 1 <= random_int <= 100
    assert 0 <= random_digit <= 9


def test_faker_credit_cards():
    """Generate credit card data."""
    cc_number = fake.credit_card_number()
    cc_provider = fake.credit_card_provider()
    cc_security = fake.credit_card_security_code()
    
    assert len(cc_number) > 10


def test_faker_colors():
    """Generate color data."""
    color_name = fake.color_name()
    hex_color = fake.hex_color()
    rgb_color = fake.rgb_color()
    
    assert len(color_name) > 0
    assert "#" in hex_color


def test_faker_localization():
    """Use Faker with different locales."""
    fake_de = Faker('de_DE')
    fake_fr = Faker('fr_FR')
    
    german_name = fake_de.name()
    french_name = fake_fr.name()
    
    assert len(german_name) > 0
    assert len(french_name) > 0


def test_faker_seeded():
    """Use Faker with seed for reproducibility."""
    Faker.seed(12345)
    
    name1 = fake.name()
    
    Faker.seed(12345)
    name2 = fake.name()
    
    assert name1 == name2


def test_faker_user_profile():
    """Generate complete user profile."""
    profile = fake.profile()
    
    assert "username" in profile
    assert "mail" in profile
    assert "birthdate" in profile


def test_faker_with_model():
    """Use Faker to populate model."""
    from src.models import User
    
    user = User(
        username=fake.user_name(),
        email=fake.email(),
        age=fake.random_int(min=18, max=80)
    )
    
    assert "@" in user.email
    assert 18 <= user.age <= 80


@pytest.fixture
def faker_users():
    """Fixture that generates multiple users."""
    return [
        {
            "username": fake.user_name(),
            "email": fake.email(),
            "age": fake.random_int(min=18, max=65)
        }
        for _ in range(5)
    ]


def test_multiple_fake_users(faker_users):
    """Test with multiple fake users."""
    assert len(faker_users) == 5
    
    for user in faker_users:
        assert "@" in user["email"]
        assert 18 <= user["age"] <= 65
