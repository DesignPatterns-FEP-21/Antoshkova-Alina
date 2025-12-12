from abc import abstractmethod, ABC

class Teacher(ABC):
    """Abstract base class for all university teachers."""
    
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def to_do(self):
        """Defines the main activity this type of teacher performs."""
        pass
    
    def __repr__(self):
        return f"{self.__class__.__name__}({self.name})"

class Lecturer(Teacher):
    """A teacher responsible for reading lectures."""
    
    def to_do(self):
        return f"{self.name} is giving a lecture."
    
class Assistant(Teacher):
    """A teacher responsible for conducting practical sessions."""
    
    def to_do(self):
        return f"{self.name} is leading a practical class."
    
class ExternalMentor(Teacher):
    """A teacher from outside the university, typically supervising coursework."""
    
    def to_do(self):
        return f"{self.name} is supervising course works."