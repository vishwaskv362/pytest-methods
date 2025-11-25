# Comprehensive Pytest Learning Repository

This repository contains a complete guide to **all major pytest testing methodologies** with practical examples. Learn pytest from basics to advanced techniques including monkeypatching, parametrization, mocking, fixtures, async testing, property-based testing, and more.

## 🎯 Project Overview

This project demonstrates **every major pytest testing methodology** with real, runnable examples:

- ✅ **Basic assertions and test structure**
- ✅ **Parametrized testing** (single, multiple, indirect, dynamic)
- ✅ **Fixtures** (all scopes: function, class, module, session)
- ✅ **Monkeypatching** (attributes, items, environment, paths)
- ✅ **Mocking** (unittest.mock and pytest-mock plugin)
- ✅ **Custom markers** (skip, xfail, custom categories)
- ✅ **Exception and warning testing**
- ✅ **Output capture** (stdout, stderr, logs)
- ✅ **Temporary files and directories**
- ✅ **Database testing** (SQLite in-memory with SQLAlchemy)
- ✅ **Data factories** (Faker and Factory Boy)
- ✅ **Property-based testing** (Hypothesis)
- ✅ **Async testing** (pytest-asyncio)
- ✅ **API mocking** (requests-mock)
- ✅ **Subprocess testing**
- ✅ **Class-based test organization**
- ✅ **Advanced patterns** (dynamic generation, fixture caching)

## 📁 Project Structure

```
Pytest-methods/
├── src/                          # Source code modules
│   ├── __init__.py
│   ├── calculator.py             # Basic math operations
│   ├── models.py                 # Data models (User, Product, Order)
│   ├── database.py               # SQLAlchemy database layer
│   ├── business_logic.py         # Service layer with business logic
│   ├── api_client.py             # HTTP API clients
│   ├── file_processor.py         # File operations
│   └── async_service.py          # Async operations
│
├── tests/                        # Test suite
│   ├── conftest.py               # Shared fixtures (all scopes)
│   ├── test_01_basics.py         # Basic assertions and fixtures
│   ├── test_02_parametrize.py    # All parametrization techniques
│   ├── test_03_fixtures.py       # Fixture patterns and scopes
│   ├── test_04_monkeypatch.py    # Monkeypatching examples
│   ├── test_05_mocking.py        # unittest.mock patterns
│   ├── test_06_pytest_mock.py    # pytest-mock plugin
│   ├── test_07_markers.py        # Markers (skip, xfail, custom)
│   ├── test_08_exceptions.py     # Exception and warning testing
│   ├── test_09_capture.py        # Output capture (stdout, stderr, logs)
│   ├── test_10_tmpdir.py         # Temporary files/directories
│   ├── test_11_database.py       # SQLite in-memory database
│   ├── test_12_faker.py          # Faker library examples
│   ├── test_13_factory_boy.py    # Factory Boy patterns
│   ├── test_14_hypothesis.py     # Property-based testing
│   ├── test_15_async.py          # Async testing
│   ├── test_16_api_mocking.py    # API mocking with requests-mock
│   ├── test_17_subprocess.py     # Subprocess testing
│   ├── test_18_classes.py        # Class-based test organization
│   └── test_19_advanced.py       # Advanced patterns
│
├── requirements.txt              # Project dependencies
├── pytest.ini                    # Pytest configuration
├── .coveragerc                   # Coverage configuration
├── .gitignore                    # Git ignore patterns
└── README.md                     # This file
```

## 🚀 Getting Started

### 1. Installation

```powershell
# Clone or navigate to the repository
cd d:\Projects\Pytest-methods

# Install dependencies
pip install -r requirements.txt
```

### 2. Run All Tests

```powershell
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run with detailed output showing test names
pytest -vv
```

### 3. Run Specific Test Files

```powershell
# Run a specific test file
pytest tests/test_01_basics.py

# Run multiple specific files
pytest tests/test_02_parametrize.py tests/test_03_fixtures.py
```

### 4. Run Tests by Markers

```powershell
# Run only unit tests
pytest -m unit

# Run integration tests
pytest -m integration

# Run database tests
pytest -m database

# Run async tests
pytest -m async

# Run everything except slow tests
pytest -m "not slow"
```

### 5. Run with Coverage

```powershell
# Run tests with coverage report
pytest --cov=src --cov-report=html

# Run with coverage and show missing lines
pytest --cov=src --cov-report=term-missing

# Open coverage report (after running with html report)
start htmlcov/index.html
```

### 6. Parallel Execution

```powershell
# Run tests in parallel (4 workers)
pytest -n 4

# Auto-detect CPU count
pytest -n auto
```

## 📚 Learning Path

### **Level 1: Fundamentals** 🌱

Start here if you're new to pytest:

1. **`test_01_basics.py`** - Basic assertions, fixtures, comparisons
   - Learn how to write simple tests
   - Understand pytest assertions
   - Use basic fixtures

2. **`test_02_parametrize.py`** - Parametrized testing
   - Run same test with different inputs
   - Single and multiple parameter testing
   - Indirect parametrization

3. **`test_03_fixtures.py`** - Fixture patterns
   - Understand fixture scopes (function, class, module, session)
   - Learn fixture dependencies
   - Use fixture factories

### **Level 2: Core Techniques** 🔨

Essential pytest features for daily use:

4. **`test_04_monkeypatch.py`** - Monkeypatching
   - Replace attributes and functions
   - Mock environment variables
   - Modify system paths

5. **`test_05_mocking.py`** - Mocking with unittest.mock
   - Create Mock and MagicMock objects
   - Use patch decorators
   - Mock return values and side effects

6. **`test_06_pytest_mock.py`** - pytest-mock plugin
   - Use the `mocker` fixture
   - Spy on function calls
   - Simplified mocking syntax

7. **`test_07_markers.py`** - Test markers
   - Skip and conditionally skip tests
   - Mark expected failures (xfail)
   - Create custom markers

8. **`test_08_exceptions.py`** - Exception testing
   - Test that code raises exceptions
   - Test warnings
   - Test deprecated functionality

9. **`test_09_capture.py`** - Output capture
   - Capture stdout/stderr
   - Test logging output
   - Verify printed messages

### **Level 3: Advanced Features** 🚀

Advanced techniques for complex scenarios:

10. **`test_10_tmpdir.py`** - Temporary files
    - Work with temporary files and directories
    - Test file operations safely
    - Clean up automatically

11. **`test_11_database.py`** - Database testing
    - Use SQLite in-memory database
    - Test with SQLAlchemy
    - Test transactions and rollbacks

12. **`test_12_faker.py`** - Fake data generation
    - Generate realistic test data
    - Use Faker library effectively
    - Parameterize with fake data

13. **`test_13_factory_boy.py`** - Factory patterns
    - Create test data factories
    - Use sequences and traits
    - Build complex object graphs

14. **`test_14_hypothesis.py`** - Property-based testing
    - Test with generated inputs
    - Find edge cases automatically
    - Use strategies effectively

15. **`test_15_async.py`** - Async testing
    - Test async functions
    - Use pytest-asyncio
    - Test concurrent operations

16. **`test_16_api_mocking.py`** - API mocking
    - Mock HTTP requests
    - Use requests-mock
    - Test API clients

17. **`test_17_subprocess.py`** - Subprocess testing
    - Test command execution
    - Mock subprocess calls
    - Handle timeouts and errors

### **Level 4: Expert Patterns** 💎

Expert-level organization and patterns:

18. **`test_18_classes.py`** - Class-based tests
    - Organize tests in classes
    - Use setup/teardown methods
    - Test inheritance and nested classes

19. **`test_19_advanced.py`** - Advanced patterns
    - Dynamic test generation
    - Custom parametrization
    - Fixture finalization
    - Multiple fixture scopes

## 🎓 Key Concepts by Test File

### Test File Descriptions

| File | Key Concepts | Use When |
|------|--------------|----------|
| `test_01_basics.py` | Assertions, basic fixtures, pytest.approx | Learning pytest fundamentals |
| `test_02_parametrize.py` | @pytest.mark.parametrize, indirect params | Testing same logic with different inputs |
| `test_03_fixtures.py` | Fixture scopes, autouse, request object | Sharing setup/teardown code |
| `test_04_monkeypatch.py` | setattr, setitem, setenv, chdir | Temporarily modifying state |
| `test_05_mocking.py` | Mock, MagicMock, patch, side_effect | Replacing dependencies |
| `test_06_pytest_mock.py` | mocker fixture, spy, stub | Simplified mocking with plugin |
| `test_07_markers.py` | skip, skipif, xfail, custom markers | Categorizing and filtering tests |
| `test_08_exceptions.py` | pytest.raises, pytest.warns | Testing error conditions |
| `test_09_capture.py` | capsys, capfd, caplog | Verifying output |
| `test_10_tmpdir.py` | tmp_path, tmp_path_factory | Testing file operations |
| `test_11_database.py` | SQLAlchemy, in-memory SQLite | Testing database code |
| `test_12_faker.py` | Faker providers, locales | Generating realistic test data |
| `test_13_factory_boy.py` | Factory, SubFactory, Sequence | Building test objects |
| `test_14_hypothesis.py` | @given, strategies, stateful testing | Finding edge cases |
| `test_15_async.py` | @pytest.mark.asyncio, async fixtures | Testing async code |
| `test_16_api_mocking.py` | requests_mock, matchers | Testing HTTP clients |
| `test_17_subprocess.py` | subprocess.run mocking, command testing | Testing system commands |
| `test_18_classes.py` | TestClass, setup_method, inheritance | Organizing related tests |
| `test_19_advanced.py` | pytest_generate_tests, dynamic fixtures | Complex test scenarios |

## 🔧 Pytest Configuration

### pytest.ini

The project includes custom markers defined in `pytest.ini`:

```ini
[pytest]
markers =
    slow: Marks tests as slow (deselect with '-m "not slow"')
    integration: Integration tests
    unit: Unit tests
    smoke: Smoke tests
    database: Database tests
    api: API tests
    async: Async tests
    parametrized: Parametrized tests
    factory: Tests using factories
```

### Running Tests by Category

```powershell
# Unit tests only
pytest -m unit

# Integration tests only
pytest -m integration

# Smoke tests (quick validation)
pytest -m smoke

# All except slow tests
pytest -m "not slow"

# Database tests
pytest -m database

# API tests
pytest -m api

# Combine markers (database OR api tests)
pytest -m "database or api"

# Combine markers (unit AND NOT slow)
pytest -m "unit and not slow"
```

## 📊 Coverage Reports

```powershell
# Generate HTML coverage report
pytest --cov=src --cov-report=html

# Generate terminal report
pytest --cov=src --cov-report=term

# Generate terminal report with missing lines
pytest --cov=src --cov-report=term-missing

# Generate XML report (for CI/CD)
pytest --cov=src --cov-report=xml

# Fail if coverage below threshold
pytest --cov=src --cov-fail-under=80
```

## 🎯 Common Testing Patterns

### Pattern 1: Parametrized Testing

```python
# Run same test with multiple inputs
@pytest.mark.parametrize("input,expected", [
    (2, 4),
    (3, 9),
    (4, 16),
])
def test_square(input, expected):
    assert input ** 2 == expected
```

### Pattern 2: Fixtures for Setup

```python
# Reusable setup code
@pytest.fixture
def database():
    db = Database()
    db.connect()
    yield db
    db.disconnect()

def test_database_query(database):
    result = database.query("SELECT * FROM users")
    assert len(result) > 0
```

### Pattern 3: Mocking External Dependencies

```python
# Replace external API call
def test_api_call(mocker):
    mock_response = {"status": "success"}
    mocker.patch("requests.get", return_value=Mock(json=lambda: mock_response))
    
    result = my_function_that_calls_api()
    assert result["status"] == "success"
```

### Pattern 4: Testing Exceptions

```python
# Verify exception is raised
def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        1 / 0
```

### Pattern 5: Temporary Files

```python
# Work with temporary files
def test_file_processing(tmp_path):
    test_file = tmp_path / "test.txt"
    test_file.write_text("Hello, World!")
    
    result = process_file(test_file)
    assert result == "HELLO, WORLD!"
```

## 🐛 Debugging Tips

### Run with More Verbose Output

```powershell
# Show all test names
pytest -v

# Show very detailed output
pytest -vv

# Show local variables on failure
pytest -l

# Show print statements
pytest -s
```

### Run Specific Tests

```powershell
# Run single test function
pytest tests/test_01_basics.py::test_addition

# Run all tests in a class
pytest tests/test_18_classes.py::TestCalculator

# Run tests matching pattern
pytest -k "test_add"

# Run tests NOT matching pattern
pytest -k "not slow"
```

### Stop on First Failure

```powershell
# Stop after first failure
pytest -x

# Stop after 3 failures
pytest --maxfail=3
```

### Show Slowest Tests

```powershell
# Show 10 slowest tests
pytest --durations=10

# Show all durations
pytest --durations=0
```

## 🔍 What You'll Learn

### Core pytest Skills
- Writing effective test assertions
- Using fixtures for setup and teardown
- Parametrizing tests to reduce duplication
- Mocking external dependencies
- Testing exceptions and error conditions
- Capturing and verifying output

### Advanced Techniques
- Property-based testing with Hypothesis
- Testing async code with pytest-asyncio
- Database testing with in-memory SQLite
- API testing with requests-mock
- Generating test data with Faker
- Building test objects with Factory Boy

### Best Practices
- Organizing tests effectively
- Using markers to categorize tests
- Running tests in parallel
- Measuring code coverage
- Writing maintainable test code
- Creating reusable fixtures

## 📖 Additional Resources

### Official Documentation
- [Pytest Documentation](https://docs.pytest.org/)
- [pytest-asyncio](https://pytest-asyncio.readthedocs.io/)
- [pytest-mock](https://pytest-mock.readthedocs.io/)
- [Hypothesis](https://hypothesis.readthedocs.io/)

### Plugins Used
- **pytest-asyncio**: Async function testing
- **pytest-mock**: Simplified mocking
- **pytest-cov**: Coverage reporting
- **pytest-xdist**: Parallel execution
- **requests-mock**: HTTP mocking
- **Faker**: Fake data generation
- **Factory Boy**: Test object factories

## 🎉 Next Steps

1. **Start with the basics**: Run `pytest tests/test_01_basics.py -v`
2. **Explore parametrization**: Run `pytest tests/test_02_parametrize.py -v`
3. **Learn fixtures**: Run `pytest tests/test_03_fixtures.py -v`
4. **Practice mocking**: Run `pytest tests/test_04_monkeypatch.py tests/test_05_mocking.py -v`
5. **Try advanced features**: Explore files 10-19 based on your needs
6. **Run full suite**: `pytest -v --cov=src`
7. **Experiment**: Modify tests and see what happens!

## 💡 Tips for Success

1. **Read the test files**: Each file is heavily commented with explanations
2. **Run tests individually**: Focus on one concept at a time
3. **Modify and experiment**: Change values and see tests fail/pass
4. **Check coverage**: Use `--cov` to see what's tested
5. **Use markers**: Filter tests with `-m` to focus on specific areas
6. **Read failures carefully**: Pytest provides excellent error messages
7. **Explore conftest.py**: See how fixtures are shared across tests

## 📝 Example Commands

```powershell
# Quick smoke test
pytest -m smoke -v

# Run unit tests with coverage
pytest -m unit --cov=src --cov-report=term-missing

# Run in parallel (fast)
pytest -n auto -v

# Debug specific test
pytest tests/test_05_mocking.py::test_mock_return_value -vv -s

# Generate HTML coverage report
pytest --cov=src --cov-report=html && start htmlcov/index.html
```

---

## 🏆 Complete Feature Matrix

| Feature | Test File | Status |
|---------|-----------|--------|
| Basic assertions | test_01_basics.py | ✅ |
| Parametrization | test_02_parametrize.py | ✅ |
| Fixtures (all scopes) | test_03_fixtures.py | ✅ |
| Monkeypatching | test_04_monkeypatch.py | ✅ |
| unittest.mock | test_05_mocking.py | ✅ |
| pytest-mock | test_06_pytest_mock.py | ✅ |
| Markers | test_07_markers.py | ✅ |
| Exception testing | test_08_exceptions.py | ✅ |
| Output capture | test_09_capture.py | ✅ |
| Temporary files | test_10_tmpdir.py | ✅ |
| Database testing | test_11_database.py | ✅ |
| Faker | test_12_faker.py | ✅ |
| Factory Boy | test_13_factory_boy.py | ✅ |
| Hypothesis | test_14_hypothesis.py | ✅ |
| Async testing | test_15_async.py | ✅ |
| API mocking | test_16_api_mocking.py | ✅ |
| Subprocess | test_17_subprocess.py | ✅ |
| Class-based tests | test_18_classes.py | ✅ |
| Advanced patterns | test_19_advanced.py | ✅ |

**Total: 19 test modules covering 400+ test cases across ALL major pytest methodologies!**

Happy Testing! 🚀
