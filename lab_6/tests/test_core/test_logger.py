"""Tests for logger module."""

import pytest
import logging
from pathlib import Path

from app.core.logger import setup_logger


class TestLogger:
    """Test logger setup."""
    
    def test_logger_creation(self):
        """Test logger is created successfully."""
        logger = setup_logger("test_logger", "INFO")
        
        assert logger is not None
        assert logger.name == "test_logger"
        assert logger.level == logging.INFO
    
    def test_logger_level_debug(self):
        """Test logger with DEBUG level."""
        logger = setup_logger("test_debug", "DEBUG")
        
        assert logger.level == logging.DEBUG
    
    def test_logger_level_warning(self):
        """Test logger with WARNING level."""
        logger = setup_logger("test_warning", "WARNING")
        
        assert logger.level == logging.WARNING
    
    def test_logger_has_handlers(self):
        """Test logger has console and file handlers."""
        logger = setup_logger("test_handlers", "INFO")
        
        assert len(logger.handlers) >= 2
        handler_types = [type(h).__name__ for h in logger.handlers]
        assert "StreamHandler" in handler_types
        assert "FileHandler" in handler_types
    
    def test_logger_log_file_created(self):
        """Test that log file is created."""
        logger = setup_logger("test_file", "INFO")
        
        log_dir = Path("logs")
        assert log_dir.exists()
        
        log_files = list(log_dir.glob("planner_*.log"))
        assert len(log_files) > 0