from abc import ABC, abstractmethod
from teacher import ExternalMentor
from sessions import AbstractSubmissionFormat

class AbstractCourseWork(ABC):
    """
    Abstract product in the Abstract Factory pattern.
    Defines the interface for all coursework types.
    """
    def __init__(self, supervisor: ExternalMentor, submission_format: AbstractSubmissionFormat):
        self.supervisor = supervisor
        self.submission_format = submission_format
        
    @abstractmethod
    def submit(self, data: str):
        """
        Submits the coursework, delegating the logic to the submission format object.
        """
        pass

class ProgrammingCourseWork(AbstractCourseWork):
    """Concrete coursework product for a programming course."""
    def submit(self, repo_link: str):
        print(f"Programming coursework submission supervised by {self.supervisor.name}")
        return self.submission_format.process_submission(repo_link)

class MathCourseWork(AbstractCourseWork):
    """Concrete coursework product for a math course."""
    def submit(self, file_path: str):
        print(f"Math coursework submission supervised by {self.supervisor.name}")
        return self.submission_format.process_submission(file_path)

class DatabasesCourseWork(AbstractCourseWork):
    """Concrete coursework product for a database course."""
    def submit(self, file_path: str):
        print(f"Database coursework submission supervised by {self.supervisor.name}")
        return self.submission_format.process_submission(file_path)