from abc import abstractmethod, ABC
from teacher import Teacher, Lecturer, Assistant, ExternalMentor

class AbstractSubmissionFormat(ABC):
    """Interface for processing different coursework submission formats (OCP)."""
    
    @abstractmethod
    def process_submission(self, data: str):
        """Processes the submission data (e.g., file path or repository link)."""
        pass

class OnlineUploadSubmission(AbstractSubmissionFormat):
    """Handles submissions uploaded via an online platform."""
    
    def process_submission(self, file_path: str):
        print(f"Processing online upload for file: {file_path}")
        return True

class GitHubSubmission(AbstractSubmissionFormat):
    """Handles submissions pushed to a GitHub repository."""
    
    def process_submission(self, repo_link: str):
        print(f"Cloning and checking repository: {repo_link}")
        return True


class Session(ABC):
    """Abstract base class for all scheduled teaching events."""
    
    def __init__(self, time: str, room: str, teacher: Teacher):
        self.time = time
        self.room = room
        self.teacher = teacher
        
    @abstractmethod
    def perform(self):
        """Executes the action of the session (e.g., teaching or demonstrating)."""
        pass

    def __repr__(self):
        return f"{self.__class__.__name__}(Time: {self.time}, Room: {self.room}, Teacher: {self.teacher.name})"

class Lecture(Session):
    """A session dedicated to lectures, usually for the whole group."""
    
    def __init__(self, time: str, room: str, teacher: Lecturer):
        if not isinstance(teacher, Lecturer):
            raise TypeError(
                f"Constraint: Lecture session requires a teacher of type Lecturer. "
                f"Received: {type(teacher).__name__}"
            )
        super().__init__(time, room, teacher)

    def perform(self):
        return f"Lecturer {self.teacher.name} is reading a lecture at {self.time}."


class Practical(Session):
    """A session dedicated to practical exercises, usually for smaller groups."""
    
    def __init__(self, time: str, room: str, teacher: Assistant):
        super().__init__(time, room, teacher)

    def perform(self):
        return f"Assistant {self.teacher.name} is running a practical class at {self.time}."


class ProgrammingLecture(Lecture): pass
class ProgrammingPractical(Practical): pass

class MathLecture(Lecture): pass
class MathPractical(Practical): pass

class DatabasesLecture(Lecture): pass
class DatabasesPractical(Practical): pass