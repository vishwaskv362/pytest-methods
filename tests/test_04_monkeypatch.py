"""
Test 04: Monkeypatching
=========================
This module demonstrates all monkeypatch capabilities:
- monkeypatch.setattr() - modify attributes
- monkeypatch.delattr() - delete attributes
- monkeypatch.setitem() - modify dictionary items
- monkeypatch.delitem() - delete dictionary items
- monkeypatch.setenv() - set environment variables
- monkeypatch.delenv() - delete environment variables
- monkeypatch.syspath_prepend() - modify sys.path
- monkeypatch.chdir() - change directory
"""
import pytest
import os
import sys
from pathlib import Path
from src.calculator import Calculator


# ============================================================================
# MONKEYPATCH.SETATTR - Modify Object Attributes
# ============================================================================

def get_username():
    """Function that returns username."""
    return "original_user"


def test_monkeypatch_function(monkeypatch):
    """Monkeypatch a function."""
    # Replace function with a lambda
    monkeypatch.setattr("test_04_monkeypatch.get_username", lambda: "patched_user")
    
    assert get_username() == "patched_user"


def test_monkeypatch_method(monkeypatch):
    """Monkeypatch a method of a class."""
    calc = Calculator()
    
    # Replace add method with custom implementation
    monkeypatch.setattr(calc, 'add', lambda a, b: a + b + 10)
    
    result = calc.add(5, 3)
    assert result == 18  # 5 + 3 + 10


def test_monkeypatch_class_method(monkeypatch):
    """Monkeypatch a class method."""
    # Replace Calculator.add method for all instances
    monkeypatch.setattr(Calculator, 'add', lambda self, a, b: a * b)
    
    calc = Calculator()
    result = calc.add(5, 3)
    assert result == 15  # Now it multiplies instead of adding


# ============================================================================
# MONKEYPATCH.SETATTR - Modify Module-Level Variables
# ============================================================================

# Module-level variable
CONFIG_VALUE = 100


def test_monkeypatch_module_variable(monkeypatch):
    """Monkeypatch a module-level variable."""
    monkeypatch.setattr("test_04_monkeypatch.CONFIG_VALUE", 999)
    
    assert CONFIG_VALUE == 999


# ============================================================================
# MONKEYPATCH.DELATTR - Delete Attributes
# ============================================================================

class MyClass:
    """Sample class for testing."""
    attribute = "original"


def test_monkeypatch_delattr(monkeypatch):
    """Delete an attribute using monkeypatch."""
    obj = MyClass()
    assert hasattr(obj, 'attribute')
    
    # Delete the attribute
    monkeypatch.delattr(MyClass, 'attribute')
    
    # Attribute no longer exists on new instances
    new_obj = MyClass()
    assert not hasattr(new_obj, 'attribute')


# ============================================================================
# MONKEYPATCH.SETITEM - Modify Dictionary Items
# ============================================================================

def test_monkeypatch_dict_setitem(monkeypatch):
    """Monkeypatch dictionary items."""
    my_dict = {"key1": "value1", "key2": "value2"}
    
    # Modify existing key
    monkeypatch.setitem(my_dict, "key1", "patched_value")
    assert my_dict["key1"] == "patched_value"
    
    # Add new key
    monkeypatch.setitem(my_dict, "key3", "new_value")
    assert my_dict["key3"] == "new_value"


def test_monkeypatch_os_environ(monkeypatch):
    """Monkeypatch os.environ dictionary."""
    # Modify environment variable
    monkeypatch.setitem(os.environ, "MY_VAR", "test_value")
    
    assert os.environ["MY_VAR"] == "test_value"


# ============================================================================
# MONKEYPATCH.DELITEM - Delete Dictionary Items
# ============================================================================

def test_monkeypatch_dict_delitem(monkeypatch):
    """Delete dictionary items using monkeypatch."""
    my_dict = {"key1": "value1", "key2": "value2"}
    
    monkeypatch.delitem(my_dict, "key1")
    
    assert "key1" not in my_dict
    assert "key2" in my_dict


# ============================================================================
# MONKEYPATCH.SETENV - Set Environment Variables
# ============================================================================

def test_monkeypatch_setenv(monkeypatch):
    """Set environment variables."""
    # Set environment variable
    monkeypatch.setenv("TEST_ENV_VAR", "test_value")
    
    assert os.environ["TEST_ENV_VAR"] == "test_value"
    assert os.getenv("TEST_ENV_VAR") == "test_value"


def test_monkeypatch_multiple_env_vars(monkeypatch):
    """Set multiple environment variables."""
    monkeypatch.setenv("VAR1", "value1")
    monkeypatch.setenv("VAR2", "value2")
    monkeypatch.setenv("VAR3", "value3")
    
    assert os.getenv("VAR1") == "value1"
    assert os.getenv("VAR2") == "value2"
    assert os.getenv("VAR3") == "value3"


# ============================================================================
# MONKEYPATCH.DELENV - Delete Environment Variables
# ============================================================================

def test_monkeypatch_delenv(monkeypatch):
    """Delete environment variables."""
    # First set it
    monkeypatch.setenv("TEMP_VAR", "temp_value")
    assert "TEMP_VAR" in os.environ
    
    # Then delete it
    monkeypatch.delenv("TEMP_VAR")
    assert "TEMP_VAR" not in os.environ


def test_monkeypatch_delenv_safe(monkeypatch):
    """Delete environment variable safely (no error if not exists)."""
    # Delete with raising=False won't raise error if var doesn't exist
    monkeypatch.delenv("NONEXISTENT_VAR", raising=False)
    # Test passes without error


# ============================================================================
# MONKEYPATCH.SYSPATH_PREPEND - Modify sys.path
# ============================================================================

def test_monkeypatch_syspath(monkeypatch):
    """Prepend to sys.path."""
    original_path_length = len(sys.path)
    
    # Add custom path
    custom_path = "/custom/python/path"
    monkeypatch.syspath_prepend(custom_path)
    
    assert sys.path[0] == custom_path
    assert len(sys.path) == original_path_length + 1


# ============================================================================
# MONKEYPATCH.CHDIR - Change Directory
# ============================================================================

def test_monkeypatch_chdir(monkeypatch, tmp_path):
    """Change current working directory."""
    original_dir = os.getcwd()
    
    # Create temp directory and change to it
    test_dir = tmp_path / "test_subdir"
    test_dir.mkdir()
    
    monkeypatch.chdir(test_dir)
    
    assert os.getcwd() == str(test_dir)
    assert os.getcwd() != original_dir


# ============================================================================
# MONKEYPATCH - Mocking Built-in Functions
# ============================================================================

def test_monkeypatch_builtin_input(monkeypatch):
    """Monkeypatch built-in input function."""
    # Simulate user input
    monkeypatch.setattr('builtins.input', lambda _: "mocked input")
    
    result = input("Enter something: ")
    assert result == "mocked input"


def test_monkeypatch_builtin_open(monkeypatch):
    """Monkeypatch built-in open function."""
    # Mock file reading
    mock_file_content = "mocked file content"
    
    class MockFile:
        def read(self):
            return mock_file_content
        def __enter__(self):
            return self
        def __exit__(self, *args):
            pass
    
    monkeypatch.setattr('builtins.open', lambda *args, **kwargs: MockFile())
    
    with open("dummy.txt") as f:
        content = f.read()
    
    assert content == mock_file_content


# ============================================================================
# MONKEYPATCH - Mocking Import
# ============================================================================

def test_monkeypatch_import(monkeypatch):
    """Monkeypatch an imported module."""
    import random
    
    # Make random.randint always return 42
    monkeypatch.setattr(random, 'randint', lambda a, b: 42)
    
    assert random.randint(1, 100) == 42
    assert random.randint(1, 1000) == 42


# ============================================================================
# MONKEYPATCH - Multiple Patches
# ============================================================================

def test_multiple_monkeypatches(monkeypatch):
    """Apply multiple monkeypatches in one test."""
    # Patch environment variable
    monkeypatch.setenv("APP_ENV", "testing")
    
    # Patch function
    monkeypatch.setattr("test_04_monkeypatch.get_username", lambda: "test_user")
    
    # Patch dictionary
    config = {"debug": False}
    monkeypatch.setitem(config, "debug", True)
    
    # All patches are active
    assert os.getenv("APP_ENV") == "testing"
    assert get_username() == "test_user"
    assert config["debug"] is True


# ============================================================================
# MONKEYPATCH - Context-Specific Patching
# ============================================================================

class DatabaseConnection:
    """Mock database connection."""
    def connect(self):
        return "Connected to real database"
    
    def execute(self, query):
        return "Executing: " + query


def test_monkeypatch_database(monkeypatch):
    """Monkeypatch database connection."""
    db = DatabaseConnection()
    
    # Patch the connect method
    monkeypatch.setattr(db, 'connect', lambda: "Connected to test database")
    monkeypatch.setattr(db, 'execute', lambda query: f"Test execution: {query}")
    
    assert db.connect() == "Connected to test database"
    assert "Test execution" in db.execute("SELECT * FROM users")


# ============================================================================
# MONKEYPATCH - Attribute with Nested Path
# ============================================================================

def test_monkeypatch_nested_attribute(monkeypatch):
    """Monkeypatch nested module attributes."""
    # Patch os.path.exists
    monkeypatch.setattr('os.path.exists', lambda path: True)
    
    # Now all paths "exist"
    assert os.path.exists("/nonexistent/path")


# ============================================================================
# MONKEYPATCH - Cleanup Verification
# ============================================================================

def test_monkeypatch_cleanup():
    """Verify monkeypatch cleanup happens automatically."""
    # This test runs after previous tests
    # All monkeypatches should be cleaned up automatically
    assert get_username() == "original_user"  # Back to original


# ============================================================================
# MONKEYPATCH - With Class Instances
# ============================================================================

class Service:
    """Sample service class."""
    def __init__(self):
        self.api_url = "https://api.example.com"
    
    def fetch_data(self):
        return f"Fetching from {self.api_url}"


def test_monkeypatch_instance_attribute(monkeypatch):
    """Monkeypatch instance attribute."""
    service = Service()
    
    # Change instance attribute
    monkeypatch.setattr(service, 'api_url', 'https://test.example.com')
    
    assert "test.example.com" in service.fetch_data()
