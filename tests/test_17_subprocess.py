"""
Test 17: Subprocess and Command Testing
=========================================
This module demonstrates testing subprocess calls and external commands.
"""
import pytest
import subprocess
import sys


# ============================================================================
# BASIC SUBPROCESS TESTING
# ============================================================================

def test_subprocess_run():
    """Test basic subprocess execution."""
    result = subprocess.run(
        [sys.executable, "-c", "print('Hello from subprocess')"],
        capture_output=True,
        text=True
    )
    
    assert result.returncode == 0
    assert "Hello from subprocess" in result.stdout


def test_subprocess_with_error():
    """Test subprocess that exits with error."""
    result = subprocess.run(
        [sys.executable, "-c", "import sys; sys.exit(1)"],
        capture_output=True
    )
    
    assert result.returncode == 1


def test_subprocess_stdout():
    """Test capturing subprocess stdout."""
    result = subprocess.run(
        [sys.executable, "-c", "print('line1'); print('line2')"],
        capture_output=True,
        text=True
    )
    
    assert "line1" in result.stdout
    assert "line2" in result.stdout


def test_subprocess_stderr():
    """Test capturing subprocess stderr."""
    result = subprocess.run(
        [sys.executable, "-c", "import sys; sys.stderr.write('error message')"],
        capture_output=True,
        text=True
    )
    
    assert "error message" in result.stderr


# ============================================================================
# MOCKING SUBPROCESS
# ============================================================================

def test_subprocess_mock(mocker):
    """Test mocking subprocess.run."""
    # Mock subprocess.run
    mock_result = mocker.Mock()
    mock_result.returncode = 0
    mock_result.stdout = "mocked output"
    
    mocker.patch('subprocess.run', return_value=mock_result)
    
    result = subprocess.run(["echo", "test"], capture_output=True, text=True)
    
    assert result.stdout == "mocked output"
    assert result.returncode == 0


def test_subprocess_mock_with_exception(mocker):
    """Test subprocess that raises exception."""
    mocker.patch('subprocess.run', side_effect=FileNotFoundError("Command not found"))
    
    with pytest.raises(FileNotFoundError):
        subprocess.run(["nonexistent_command"])


# ============================================================================
# PYTHON CODE EXECUTION VIA SUBPROCESS
# ============================================================================

def test_python_code_execution():
    """Test executing Python code via subprocess."""
    code = """
result = 2 + 2
print(f'Result: {result}')
"""
    
    result = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        text=True
    )
    
    assert "Result: 4" in result.stdout


def test_python_import():
    """Test importing module via subprocess."""
    result = subprocess.run(
        [sys.executable, "-c", "import math; print(math.pi)"],
        capture_output=True,
        text=True
    )
    
    assert "3.14" in result.stdout


# ============================================================================
# TIMEOUT TESTING
# ============================================================================

def test_subprocess_timeout():
    """Test subprocess with timeout."""
    with pytest.raises(subprocess.TimeoutExpired):
        subprocess.run(
            [sys.executable, "-c", "import time; time.sleep(10)"],
            timeout=0.1
        )


# ============================================================================
# ENVIRONMENT VARIABLES
# ============================================================================

def test_subprocess_with_env():
    """Test subprocess with custom environment variables."""
    import os
    
    env = os.environ.copy()
    env["CUSTOM_VAR"] = "test_value"
    
    result = subprocess.run(
        [sys.executable, "-c", "import os; print(os.environ.get('CUSTOM_VAR'))"],
        capture_output=True,
        text=True,
        env=env
    )
    
    assert "test_value" in result.stdout


# ============================================================================
# CHECK=TRUE FOR AUTOMATIC ERROR HANDLING
# ============================================================================

def test_subprocess_check_raises():
    """Test that check=True raises on non-zero exit."""
    with pytest.raises(subprocess.CalledProcessError):
        subprocess.run(
            [sys.executable, "-c", "import sys; sys.exit(1)"],
            check=True
        )


# ============================================================================
# SHELL COMMANDS (use with caution)
# ============================================================================

def test_shell_command():
    """Test shell command execution."""
    result = subprocess.run(
        f'"{sys.executable}" -c "print(2+2)"',
        shell=True,
        capture_output=True,
        text=True
    )
    
    assert "4" in result.stdout
