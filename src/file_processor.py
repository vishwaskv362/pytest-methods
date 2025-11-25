"""
File processing utilities for testing file operations.
"""
import json
import csv
from pathlib import Path
from typing import List, Dict, Optional


class FileProcessor:
    """File processing utilities."""
    
    @staticmethod
    def read_text_file(filepath: str) -> str:
        """Read content from text file."""
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    
    @staticmethod
    def write_text_file(filepath: str, content: str) -> None:
        """Write content to text file."""
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
    
    @staticmethod
    def read_json_file(filepath: str) -> Dict:
        """Read JSON file."""
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    @staticmethod
    def write_json_file(filepath: str, data: Dict) -> None:
        """Write data to JSON file."""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
    
    @staticmethod
    def read_csv_file(filepath: str) -> List[Dict]:
        """Read CSV file as list of dictionaries."""
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            return list(reader)
    
    @staticmethod
    def write_csv_file(filepath: str, data: List[Dict], fieldnames: List[str]) -> None:
        """Write data to CSV file."""
        with open(filepath, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
    
    @staticmethod
    def count_lines(filepath: str) -> int:
        """Count number of lines in file."""
        with open(filepath, 'r', encoding='utf-8') as f:
            return sum(1 for _ in f)
    
    @staticmethod
    def search_in_file(filepath: str, search_term: str) -> List[str]:
        """Search for term in file and return matching lines."""
        matches = []
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                if search_term in line:
                    matches.append(line.strip())
        return matches


class ConfigManager:
    """Configuration file manager."""
    
    def __init__(self, config_path: Optional[str] = None):
        self.config_path = config_path or 'config.json'
        self.config: Dict = {}
    
    def load_config(self) -> Dict:
        """Load configuration from file."""
        if Path(self.config_path).exists():
            with open(self.config_path, 'r') as f:
                self.config = json.load(f)
        return self.config
    
    def save_config(self) -> None:
        """Save configuration to file."""
        with open(self.config_path, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def get(self, key: str, default=None):
        """Get configuration value."""
        return self.config.get(key, default)
    
    def set(self, key: str, value) -> None:
        """Set configuration value."""
        self.config[key] = value
    
    def delete(self, key: str) -> bool:
        """Delete configuration key."""
        if key in self.config:
            del self.config[key]
            return True
        return False


class LogParser:
    """Parse and analyze log files."""
    
    @staticmethod
    def parse_log_file(filepath: str) -> List[Dict]:
        """Parse log file into structured data."""
        logs = []
        with open(filepath, 'r') as f:
            for line in f:
                parts = line.strip().split(' - ')
                if len(parts) >= 3:
                    logs.append({
                        'timestamp': parts[0],
                        'level': parts[1],
                        'message': ' - '.join(parts[2:])
                    })
        return logs
    
    @staticmethod
    def count_errors(filepath: str) -> int:
        """Count ERROR level logs."""
        count = 0
        with open(filepath, 'r') as f:
            for line in f:
                if 'ERROR' in line:
                    count += 1
        return count
    
    @staticmethod
    def get_logs_by_level(filepath: str, level: str) -> List[str]:
        """Get all logs of specific level."""
        logs = []
        with open(filepath, 'r') as f:
            for line in f:
                if level.upper() in line:
                    logs.append(line.strip())
        return logs
