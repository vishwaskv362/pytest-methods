"""
Test 10: Temporary Files and Directories (tmp_path)
=====================================================
This module demonstrates temp file/directory fixtures:
- tmp_path - temporary directory (pathlib)
- tmp_path_factory - session-scoped temp dirs
- tmpdir - legacy temporary directory
- File creation and manipulation
- Directory structure testing
"""
import pytest
from pathlib import Path
from src.file_processor import FileProcessor, ConfigManager, LogParser


# ============================================================================
# TMP_PATH - Function-Scoped Temporary Directory
# ============================================================================

def test_tmp_path_basic(tmp_path):
    """Basic usage of tmp_path fixture."""
    # tmp_path is a Path object
    assert isinstance(tmp_path, Path)
    assert tmp_path.exists()
    assert tmp_path.is_dir()


def test_create_file_in_tmp_path(tmp_path):
    """Create a file in temporary directory."""
    file_path = tmp_path / "test.txt"
    file_path.write_text("Hello, World!")
    
    assert file_path.exists()
    assert file_path.read_text() == "Hello, World!"


def test_create_multiple_files(tmp_path):
    """Create multiple files."""
    file1 = tmp_path / "file1.txt"
    file2 = tmp_path / "file2.txt"
    file3 = tmp_path / "file3.txt"
    
    file1.write_text("Content 1")
    file2.write_text("Content 2")
    file3.write_text("Content 3")
    
    assert len(list(tmp_path.iterdir())) == 3
    assert file1.read_text() == "Content 1"


def test_create_subdirectory(tmp_path):
    """Create subdirectories."""
    sub_dir = tmp_path / "subdir"
    sub_dir.mkdir()
    
    file_in_subdir = sub_dir / "file.txt"
    file_in_subdir.write_text("Nested file")
    
    assert sub_dir.exists()
    assert sub_dir.is_dir()
    assert file_in_subdir.exists()


def test_nested_directory_structure(tmp_path):
    """Create nested directory structure."""
    # Create: tmp_path/level1/level2/level3
    deep_dir = tmp_path / "level1" / "level2" / "level3"
    deep_dir.mkdir(parents=True)
    
    file_in_deep = deep_dir / "deep_file.txt"
    file_in_deep.write_text("Deep content")
    
    assert deep_dir.exists()
    assert file_in_deep.read_text() == "Deep content"


# ============================================================================
# TMP_PATH with FileProcessor
# ============================================================================

def test_file_processor_read_write(tmp_path):
    """Test FileProcessor with temp files."""
    file_path = tmp_path / "test.txt"
    
    # Write file
    FileProcessor.write_text_file(str(file_path), "Test content")
    
    # Read file
    content = FileProcessor.read_text_file(str(file_path))
    assert content == "Test content"


def test_file_processor_json(tmp_path):
    """Test JSON file operations."""
    json_file = tmp_path / "data.json"
    
    data = {"name": "John", "age": 30, "city": "New York"}
    
    # Write JSON
    FileProcessor.write_json_file(str(json_file), data)
    
    # Read JSON
    loaded_data = FileProcessor.read_json_file(str(json_file))
    assert loaded_data == data


def test_file_processor_csv(tmp_path):
    """Test CSV file operations."""
    csv_file = tmp_path / "data.csv"
    
    data = [
        {"name": "Alice", "age": "25"},
        {"name": "Bob", "age": "30"},
        {"name": "Charlie", "age": "35"}
    ]
    
    # Write CSV
    FileProcessor.write_csv_file(str(csv_file), data, ["name", "age"])
    
    # Read CSV
    loaded_data = FileProcessor.read_csv_file(str(csv_file))
    assert len(loaded_data) == 3
    assert loaded_data[0]["name"] == "Alice"


def test_file_line_count(tmp_path):
    """Test counting lines in file."""
    file_path = tmp_path / "lines.txt"
    
    content = "Line 1\nLine 2\nLine 3\nLine 4\nLine 5"
    file_path.write_text(content)
    
    count = FileProcessor.count_lines(str(file_path))
    assert count == 5


def test_search_in_file(tmp_path):
    """Test searching in file."""
    file_path = tmp_path / "search.txt"
    
    content = "Line 1\nError occurred\nLine 3\nError found\nLine 5"
    file_path.write_text(content)
    
    matches = FileProcessor.search_in_file(str(file_path), "Error")
    assert len(matches) == 2
    assert "Error occurred" in matches
    assert "Error found" in matches


# ============================================================================
# TMP_PATH with ConfigManager
# ============================================================================

def test_config_manager(tmp_path):
    """Test ConfigManager with temp directory."""
    config_file = tmp_path / "config.json"
    config_manager = ConfigManager(str(config_file))
    
    # Set config values
    config_manager.set("api_url", "https://api.example.com")
    config_manager.set("timeout", 30)
    config_manager.set("debug", True)
    
    # Save config
    config_manager.save_config()
    
    # Load in new instance
    new_manager = ConfigManager(str(config_file))
    new_manager.load_config()
    
    assert new_manager.get("api_url") == "https://api.example.com"
    assert new_manager.get("timeout") == 30
    assert new_manager.get("debug") is True


def test_config_manager_delete(tmp_path):
    """Test deleting config keys."""
    config_file = tmp_path / "config.json"
    config_manager = ConfigManager(str(config_file))
    
    config_manager.set("key1", "value1")
    config_manager.set("key2", "value2")
    
    assert config_manager.delete("key1") is True
    assert config_manager.get("key1") is None
    assert config_manager.get("key2") == "value2"


# ============================================================================
# TMP_PATH with LogParser
# ============================================================================

def test_log_parser(tmp_path):
    """Test log file parsing."""
    log_file = tmp_path / "app.log"
    
    log_content = """2024-01-01 10:00:00 - INFO - Application started
2024-01-01 10:01:00 - ERROR - Connection failed
2024-01-01 10:02:00 - WARNING - Retry attempt 1
2024-01-01 10:03:00 - ERROR - Connection failed again
2024-01-01 10:04:00 - INFO - Application stopped"""
    
    log_file.write_text(log_content)
    
    # Parse logs
    logs = LogParser.parse_log_file(str(log_file))
    assert len(logs) == 5
    
    # Count errors
    error_count = LogParser.count_errors(str(log_file))
    assert error_count == 2
    
    # Get specific level logs
    error_logs = LogParser.get_logs_by_level(str(log_file), "ERROR")
    assert len(error_logs) == 2


# ============================================================================
# TMP_PATH_FACTORY - Session-Scoped Temporary Directories
# ============================================================================

def test_tmp_path_factory(tmp_path_factory):
    """Use tmp_path_factory for session-scoped temp dir."""
    # Create session-scoped temp directory
    temp_dir = tmp_path_factory.mktemp("session_data")
    
    file = temp_dir / "session_file.txt"
    file.write_text("Session data")
    
    assert file.exists()


def test_tmp_path_factory_multiple(tmp_path_factory):
    """Create multiple temp directories."""
    dir1 = tmp_path_factory.mktemp("dir1")
    dir2 = tmp_path_factory.mktemp("dir2")
    
    (dir1 / "file1.txt").write_text("Content 1")
    (dir2 / "file2.txt").write_text("Content 2")
    
    assert (dir1 / "file1.txt").exists()
    assert (dir2 / "file2.txt").exists()


# ============================================================================
# TMPDIR - Legacy Fixture (py.path.local)
# ============================================================================

def test_tmpdir_legacy(tmpdir):
    """Use legacy tmpdir fixture."""
    # tmpdir is py.path.local object (legacy)
    file = tmpdir.join("test.txt")
    file.write("Legacy tmpdir content")
    
    assert file.check()
    assert file.read() == "Legacy tmpdir content"


# ============================================================================
# BINARY FILE OPERATIONS
# ============================================================================

def test_binary_file_operations(tmp_path):
    """Test binary file operations."""
    binary_file = tmp_path / "data.bin"
    
    # Write binary data
    binary_data = b'\x00\x01\x02\x03\x04'
    binary_file.write_bytes(binary_data)
    
    # Read binary data
    read_data = binary_file.read_bytes()
    assert read_data == binary_data


# ============================================================================
# FILE PERMISSIONS AND ATTRIBUTES
# ============================================================================

def test_file_exists_check(tmp_path):
    """Test file existence checking."""
    file = tmp_path / "test.txt"
    
    assert not file.exists()
    
    file.write_text("Content")
    
    assert file.exists()
    assert file.is_file()
    assert not file.is_dir()


def test_directory_listing(tmp_path):
    """Test listing directory contents."""
    # Create files and directories
    (tmp_path / "file1.txt").write_text("1")
    (tmp_path / "file2.txt").write_text("2")
    (tmp_path / "subdir").mkdir()
    (tmp_path / "subdir" / "file3.txt").write_text("3")
    
    # List top level
    items = list(tmp_path.iterdir())
    assert len(items) == 3
    
    # Count files only
    files = [item for item in tmp_path.iterdir() if item.is_file()]
    assert len(files) == 2


# ============================================================================
# FILE MODIFICATIONS
# ============================================================================

def test_file_append(tmp_path):
    """Test appending to file."""
    file = tmp_path / "append.txt"
    
    file.write_text("First line\n")
    
    # Append more content
    with file.open('a') as f:
        f.write("Second line\n")
        f.write("Third line\n")
    
    content = file.read_text()
    lines = content.strip().split('\n')
    assert len(lines) == 3


def test_file_overwrite(tmp_path):
    """Test file overwrite."""
    file = tmp_path / "overwrite.txt"
    
    file.write_text("Original content")
    assert file.read_text() == "Original content"
    
    file.write_text("New content")
    assert file.read_text() == "New content"


# ============================================================================
# CLEANUP VERIFICATION
# ============================================================================

def test_temp_dir_cleanup():
    """Temp directories are automatically cleaned up after test."""
    # No explicit cleanup needed - pytest handles it
    pass
