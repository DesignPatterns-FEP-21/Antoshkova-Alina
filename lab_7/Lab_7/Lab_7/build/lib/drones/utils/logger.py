import logging
from datetime import datetime
from typing import Optional


class MissionLogger:
    """Logger for mission operations"""
    
    def __init__(self, mission_id: str, log_file: Optional[str] = None):
        self.mission_id = mission_id
        self.logger = logging.getLogger(f"Mission.{mission_id}")
        self.logger.setLevel(logging.INFO)
        
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)
        
        if log_file:
            file_handler = logging.FileHandler(log_file)
            file_handler.setLevel(logging.DEBUG)
            file_handler.setFormatter(formatter)
            self.logger.addHandler(file_handler)
    
    def info(self, message: str):
        """Log info message"""
        self.logger.info(f"[{self.mission_id}] {message}")
    
    def warning(self, message: str):
        """Log warning message"""
        self.logger.warning(f"[{self.mission_id}] {message}")
    
    def error(self, message: str):
        """Log error message"""
        self.logger.error(f"[{self.mission_id}] {message}")
    
    def debug(self, message: str):
        """Log debug message"""
        self.logger.debug(f"[{self.mission_id}] {message}")