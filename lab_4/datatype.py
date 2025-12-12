
from abc import ABC, abstractmethod
from datetime import datetime
import re

class Datatype(ABC):
    @abstractmethod
    def validate(self, value):
        pass

class Integer(Datatype):
    def validate(self, value: int):
        if not isinstance(value, int):
            raise ValueError(f"Expected int, received {type(value).__name__}")
        return True
    
class Boolean(Datatype):
    def validate(self, value: bool):
        if not isinstance(value, bool):
            raise ValueError(f"Expected bool, received {type(value).__name__}")
        return True

class String(Datatype):
    def __init__(self, length):
        self.max_length = length
        
    def validate(self, data: str):
        if not isinstance(data, str):
            raise ValueError(f"Expected string, received {type(data).__name__}")
        if len(data) > self.max_length:
            raise ValueError(f"String length ({len(data)}) exceeds max length ({self.max_length})")
        return True

class Date(Datatype):
    DATE_REGEX = re.compile(r"^\d{2}-\d{2}-\d{4}$")

    def validate(self, date_str):
        if not isinstance(date_str, str):
            raise ValueError(f"Expected string for date, received {type(date_str).__name__}")

        if not self.DATE_REGEX.match(date_str):
            raise ValueError(f"Date format must be DD-MM-YYYY. Received {date_str}")
        
        try:
            datetime.strptime(date_str, "%d-%m-%Y")
            return True
        except ValueError:
            raise ValueError(f"Date is logically invalid or non-existent in the calendar: {date_str}")