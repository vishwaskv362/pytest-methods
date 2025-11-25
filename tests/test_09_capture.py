"""
Test 09: Output Capture (capsys, caplog, capfd)
=================================================
This module demonstrates output capturing in pytest:
- capsys - capture stdout/stderr
- capfd - capture file descriptors
- caplog - capture log messages
- Testing print statements
- Testing logging output
"""
import pytest
import logging
import sys


# ============================================================================
# CAPSYS - Capture Stdout/Stderr
# ============================================================================

def test_capsys_stdout(capsys):
    """Capture and test stdout."""
    print("Hello, World!")
    print("This is a test")
    
    captured = capsys.readouterr()
    assert "Hello, World!" in captured.out
    assert "This is a test" in captured.out
    assert captured.err == ""


def test_capsys_stderr(capsys):
    """Capture and test stderr."""
    print("Error message", file=sys.stderr)
    
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "Error message" in captured.err


def test_capsys_both(capsys):
    """Capture both stdout and stderr."""
    print("Standard output")
    print("Error output", file=sys.stderr)
    
    captured = capsys.readouterr()
    assert "Standard output" in captured.out
    assert "Error output" in captured.err


def test_capsys_multiple_reads(capsys):
    """Read captured output multiple times."""
    print("First output")
    
    captured1 = capsys.readouterr()
    assert "First output" in captured1.out
    
    print("Second output")
    
    captured2 = capsys.readouterr()
    assert "Second output" in captured2.out
    assert "First output" not in captured2.out  # First was already read


# ============================================================================
# CAPSYS - Disabled Output Capture
# ============================================================================

def test_capsys_disabled(capsys):
    """Temporarily disable output capture."""
    print("This is captured")
    
    with capsys.disabled():
        print("This is NOT captured and appears in console")
    
    print("This is captured again")
    
    captured = capsys.readouterr()
    assert "This is captured" in captured.out
    assert "This is captured again" in captured.out


# ============================================================================
# CAPFD - Capture File Descriptors
# ============================================================================

def test_capfd_basic(capfd):
    """Capture file descriptor output."""
    import os
    
    # Write to stdout file descriptor
    os.write(1, b"File descriptor output\n")
    
    captured = capfd.readouterr()
    assert "File descriptor output" in captured.out


# ============================================================================
# CAPLOG - Capture Log Messages
# ============================================================================

def test_caplog_basic(caplog):
    """Capture log messages."""
    logger = logging.getLogger(__name__)
    
    logger.info("Info message")
    logger.warning("Warning message")
    logger.error("Error message")
    
    # Check log records
    assert "Info message" in caplog.text
    assert "Warning message" in caplog.text
    assert "Error message" in caplog.text


def test_caplog_levels(caplog):
    """Test different log levels."""
    logger = logging.getLogger(__name__)
    
    logger.debug("Debug message")
    logger.info("Info message")
    logger.warning("Warning message")
    logger.error("Error message")
    logger.critical("Critical message")
    
    # Check specific levels
    assert any(record.levelname == "WARNING" for record in caplog.records)
    assert any(record.levelname == "ERROR" for record in caplog.records)


def test_caplog_filter_level(caplog):
    """Filter log messages by level."""
    caplog.set_level(logging.WARNING)
    
    logger = logging.getLogger(__name__)
    logger.info("Info message")  # Below WARNING, won't be captured
    logger.warning("Warning message")
    logger.error("Error message")
    
    assert "Info message" not in caplog.text
    assert "Warning message" in caplog.text
    assert "Error message" in caplog.text


def test_caplog_clear(caplog):
    """Clear captured logs."""
    logger = logging.getLogger(__name__)
    
    logger.info("First message")
    assert "First message" in caplog.text
    
    caplog.clear()
    
    logger.info("Second message")
    assert "Second message" in caplog.text
    assert "First message" not in caplog.text


def test_caplog_records(caplog):
    """Access log records for detailed testing."""
    logger = logging.getLogger(__name__)
    
    logger.warning("Warning message", extra={"user": "testuser"})
    
    # Access log records
    assert len(caplog.records) >= 1
    record = caplog.records[0]
    
    assert record.levelname == "WARNING"
    assert record.message == "Warning message"
    assert record.user == "testuser"


# ============================================================================
# TESTING FUNCTIONS THAT PRINT
# ============================================================================

def greet(name):
    """Function that prints output."""
    print(f"Hello, {name}!")
    return name


def test_function_with_print(capsys):
    """Test function that prints."""
    result = greet("Alice")
    
    captured = capsys.readouterr()
    assert result == "Alice"
    assert "Hello, Alice!" in captured.out


def log_message(message, level="info"):
    """Function that logs messages."""
    logger = logging.getLogger(__name__)
    
    if level == "info":
        logger.info(message)
    elif level == "warning":
        logger.warning(message)
    elif level == "error":
        logger.error(message)


def test_function_with_logging(caplog):
    """Test function that logs."""
    log_message("Test info message", "info")
    log_message("Test warning message", "warning")
    
    assert "Test info message" in caplog.text
    assert "Test warning message" in caplog.text


# ============================================================================
# CAPSYSBINARY - Binary Output Capture
# ============================================================================

def test_capsysbinary(capsysbinary):
    """Capture binary output."""
    sys.stdout.buffer.write(b"Binary output")
    
    captured = capsysbinary.readouterr()
    assert captured.out == b"Binary output"


# ============================================================================
# COMPLEX SCENARIOS
# ============================================================================

def complex_function_with_output():
    """Function with multiple output types."""
    print("Starting process...")
    logger = logging.getLogger(__name__)
    logger.info("Process initialized")
    
    for i in range(3):
        print(f"Processing item {i}")
        logger.debug(f"Debug: Item {i} processed")
    
    print("Process complete!")
    logger.info("Process finished successfully")
    
    return "Done"


def test_complex_output(capsys, caplog):
    """Test function with multiple outputs."""
    caplog.set_level(logging.DEBUG)
    
    result = complex_function_with_output()
    
    # Check return value
    assert result == "Done"
    
    # Check stdout
    captured = capsys.readouterr()
    assert "Starting process..." in captured.out
    assert "Processing item 0" in captured.out
    assert "Processing item 1" in captured.out
    assert "Processing item 2" in captured.out
    assert "Process complete!" in captured.out
    
    # Check logs
    assert "Process initialized" in caplog.text
    assert "Process finished successfully" in caplog.text


# ============================================================================
# TESTING OUTPUT FORMAT
# ============================================================================

def test_output_format(capsys):
    """Test specific output format."""
    name = "John"
    age = 30
    print(f"Name: {name}, Age: {age}")
    
    captured = capsys.readouterr()
    assert "Name: John" in captured.out
    assert "Age: 30" in captured.out


def test_multiline_output(capsys):
    """Test multiline output."""
    lines = ["Line 1", "Line 2", "Line 3"]
    for line in lines:
        print(line)
    
    captured = capsys.readouterr()
    output_lines = captured.out.strip().split('\n')
    
    assert len(output_lines) == 3
    assert output_lines[0] == "Line 1"
    assert output_lines[1] == "Line 2"
    assert output_lines[2] == "Line 3"


# ============================================================================
# LOG CONTEXT MANAGER
# ============================================================================

def test_caplog_at_level(caplog):
    """Use caplog.at_level context manager."""
    logger = logging.getLogger(__name__)
    
    logger.debug("Debug message 1")  # Not captured by default
    
    with caplog.at_level(logging.DEBUG):
        logger.debug("Debug message 2")  # Captured
    
    logger.debug("Debug message 3")  # Not captured
    
    assert "Debug message 1" not in caplog.text
    assert "Debug message 2" in caplog.text
    assert "Debug message 3" not in caplog.text


# ============================================================================
# TESTING ERROR MESSAGES
# ============================================================================

def function_with_error():
    """Function that prints error."""
    print("ERROR: Something went wrong", file=sys.stderr)
    return False


def test_error_message(capsys):
    """Test error message output."""
    result = function_with_error()
    
    captured = capsys.readouterr()
    assert result is False
    assert "ERROR" in captured.err
    assert "Something went wrong" in captured.err
