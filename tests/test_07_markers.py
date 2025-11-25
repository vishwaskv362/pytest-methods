"""
Test 07: Markers
=================
This module demonstrates pytest markers:
- Built-in markers (skip, skipif, xfail)
- Custom markers
- Parametrize marker
- Running specific markers
"""
import pytest
import sys
import platform
from src.calculator import Calculator


# ============================================================================
# @pytest.mark.skip - Unconditional Skip
# ============================================================================

@pytest.mark.skip(reason="Not implemented yet")
def test_skip_unconditional():
    """This test is always skipped."""
    assert False  # Would fail, but is skipped


@pytest.mark.skip
def test_skip_no_reason():
    """Skip without reason."""
    pass


# ============================================================================
# @pytest.mark.skipif - Conditional Skip
# ============================================================================

@pytest.mark.skipif(sys.version_info < (3, 8), reason="Requires Python 3.8+")
def test_skip_python_version():
    """Skip if Python version is too old."""
    assert True


@pytest.mark.skipif(platform.system() == "Windows", reason="Not supported on Windows")
def test_skip_on_windows():
    """Skip on Windows."""
    assert True


@pytest.mark.skipif(platform.system() != "Linux", reason="Linux only")
def test_linux_only():
    """Only runs on Linux."""
    assert True


# ============================================================================
# @pytest.mark.xfail - Expected Failures
# ============================================================================

@pytest.mark.xfail(reason="Known bug - to be fixed")
def test_xfail_known_bug():
    """Expected to fail - known bug."""
    assert 1 == 2  # Fails but marked as expected failure


@pytest.mark.xfail
def test_xfail_no_reason():
    """Expected to fail without reason."""
    raise ValueError("This is expected")


@pytest.mark.xfail(strict=True)
def test_xfail_strict():
    """If this passes, it will be marked as FAILED."""
    assert True  # If this passes, test fails (strict mode)


@pytest.mark.xfail(sys.platform == "win32", reason="Bug on Windows")
def test_xfail_conditional():
    """Conditionally expected to fail."""
    assert True


# ============================================================================
# @pytest.mark.xfail - Unexpected Pass
# ============================================================================

@pytest.mark.xfail(reason="Should fail but might pass")
def test_xfail_that_passes():
    """This passes but is marked xfail - shows as XPASS."""
    assert True  # Marked as XPASS (unexpectedly passing)


# ============================================================================
# CUSTOM MARKERS - Defined in pytest.ini
# ============================================================================

@pytest.mark.slow
def test_slow_operation():
    """Test marked as slow."""
    # Run with: pytest -m slow
    # Skip with: pytest -m "not slow"
    import time
    time.sleep(0.1)
    assert True


@pytest.mark.integration
def test_integration_test():
    """Integration test marker."""
    # Run with: pytest -m integration
    assert True


@pytest.mark.unit
def test_unit_test():
    """Unit test marker."""
    # Run with: pytest -m unit
    calc = Calculator()
    assert calc.add(2, 2) == 4


@pytest.mark.smoke
def test_smoke_test():
    """Smoke test marker."""
    # Run with: pytest -m smoke
    assert True


# ============================================================================
# MULTIPLE MARKERS - Combine Multiple Markers
# ============================================================================

@pytest.mark.slow
@pytest.mark.integration
def test_with_multiple_markers():
    """Test with multiple markers."""
    # Run with: pytest -m "slow and integration"
    # Run with: pytest -m "slow or integration"
    assert True


@pytest.mark.unit
@pytest.mark.smoke
def test_unit_and_smoke():
    """Both unit and smoke test."""
    calc = Calculator()
    assert calc.multiply(2, 3) == 6


# ============================================================================
# PARAMETRIZE MARKER - Already Covered but Include Here
# ============================================================================

@pytest.mark.parametrize("x, y, expected", [
    (1, 1, 2),
    (2, 3, 5),
    (10, 20, 30),
])
@pytest.mark.unit
def test_parametrize_with_marker(x, y, expected):
    """Parametrized test with custom marker."""
    calc = Calculator()
    assert calc.add(x, y) == expected


# ============================================================================
# MARKER WITH CUSTOM METADATA
# ============================================================================

@pytest.mark.ticket("JIRA-123")
def test_with_ticket_marker():
    """Test linked to a ticket."""
    # Custom marker to track which ticket this test relates to
    assert True


@pytest.mark.priority("high")
def test_high_priority():
    """High priority test."""
    assert True


@pytest.mark.priority("low")
def test_low_priority():
    """Low priority test."""
    assert True


# ============================================================================
# DATABASE MARKER
# ============================================================================

@pytest.mark.database
def test_database_operation():
    """Test that requires database."""
    # Run with: pytest -m database
    # Skip with: pytest -m "not database"
    assert True


@pytest.mark.database
@pytest.mark.slow
def test_slow_database_operation():
    """Slow database test."""
    # Run with: pytest -m "database and slow"
    import time
    time.sleep(0.05)
    assert True


# ============================================================================
# API MARKER
# ============================================================================

@pytest.mark.api
def test_api_endpoint():
    """Test that calls external API."""
    # Run with: pytest -m api
    assert True


@pytest.mark.api
@pytest.mark.integration
def test_api_integration():
    """API integration test."""
    assert True


# ============================================================================
# ASYNC MARKER
# ============================================================================

@pytest.mark.asyncio
async def test_async_function():
    """Test async function."""
    # Requires pytest-asyncio
    import asyncio
    await asyncio.sleep(0.01)
    assert True


# ============================================================================
# CONDITIONAL MARKERS - Apply Markers Conditionally
# ============================================================================

class TestConditionalMarkers:
    """Test class with conditional markers."""
    
    @pytest.mark.skipif(True, reason="Always skip")
    def test_always_skip(self):
        """Always skipped."""
        assert False
    
    @pytest.mark.xfail(sys.platform != "linux", reason="Linux specific")
    def test_linux_specific(self):
        """Expected to fail on non-Linux."""
        assert platform.system() == "Linux"


# ============================================================================
# MARKER INHERITANCE - Class-Level Markers
# ============================================================================

@pytest.mark.integration
class TestIntegrationSuite:
    """All tests in this class are integration tests."""
    
    def test_integration_1(self):
        """Inherits integration marker from class."""
        assert True
    
    def test_integration_2(self):
        """Also inherits integration marker."""
        assert True
    
    @pytest.mark.slow
    def test_integration_slow(self):
        """Inherits integration + has slow marker."""
        assert True


# ============================================================================
# USEFIXTURES MARKER - Use Fixtures Without Parameter
# ============================================================================

@pytest.mark.usefixtures("reset_environment")
def test_with_usefixtures():
    """Use fixture without passing as parameter."""
    # The reset_environment fixture from conftest is used automatically
    assert True


# ============================================================================
# FILTERWARNINGS MARKER - Filter Warnings
# ============================================================================

@pytest.mark.filterwarnings("ignore::UserWarning")
def test_ignore_warnings():
    """Ignore specific warnings."""
    import warnings
    warnings.warn("This warning is ignored", UserWarning)
    assert True


# ============================================================================
# TIMEOUT MARKER (if pytest-timeout installed)
# ============================================================================

# @pytest.mark.timeout(5)
# def test_with_timeout():
#     """Test with timeout - fails if takes longer than 5 seconds."""
#     import time
#     time.sleep(1)
#     assert True


# ============================================================================
# MARKER COMBINATIONS - Complex Expressions
# ============================================================================

@pytest.mark.unit
@pytest.mark.slow
@pytest.mark.database
def test_complex_markers():
    """Test with multiple markers for complex filtering."""
    # Run: pytest -m "unit and slow and database"
    # Run: pytest -m "unit and not slow"
    # Run: pytest -m "slow or database"
    assert True


# ============================================================================
# DYNAMIC MARKERS - Apply Markers Programmatically
# ============================================================================

def test_dynamic_marker(request):
    """Test can check its own markers."""
    # Get markers applied to this test
    markers = [marker.name for marker in request.node.iter_markers()]
    
    # Can verify or use marker information
    print(f"Markers on this test: {markers}")
    assert True


# ============================================================================
# CUSTOM MARKER EXAMPLES
# ============================================================================

@pytest.mark.requires_network
def test_requires_network():
    """Test that requires network connection."""
    # Run: pytest -m requires_network
    assert True


@pytest.mark.flaky
def test_flaky():
    """Test that is known to be flaky."""
    # Can use with pytest-rerunfailures to retry
    assert True


@pytest.mark.security
def test_security_check():
    """Security-related test."""
    assert True


@pytest.mark.performance
def test_performance():
    """Performance test."""
    assert True
