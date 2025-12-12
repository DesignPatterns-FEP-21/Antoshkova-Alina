from abc import ABC, abstractmethod
from teacher import Teacher, Lecturer, Assistant, ExternalMentor
from sessions import Session, Lecture, Practical, ProgrammingLecture, ProgrammingPractical, DatabasesLecture, DatabasesPractical, MathLecture, MathPractical, AbstractSubmissionFormat
from courses import AbstractCourseWork, ProgrammingCourseWork, MathCourseWork, DatabasesCourseWork
from typing import List


class SessionFactory(ABC):
    """
    Abstract Creator in the Factory Method pattern.
    Defines the method for creating a single Session product.
    """
    @abstractmethod
    def create_session(self, time: str, room: str, teacher: Teacher) -> Session:
        """
        Creates a session object.
        """
        pass
    
class LectureFactory(SessionFactory):
    """
    Concrete Creator for Lecture objects.
    """
    def create_session(self, time: str, room: str, teacher: Lecturer) -> Lecture:
        """
        Creates and returns a new instance of a base Lecture session.
        """
        return Lecture(time=time, room=room, teacher=teacher)
    
class PracticalFactory(SessionFactory):
    """
    Concrete Creator for Practical objects.
    """
    def create_session(self, time: str, room: str, teacher: Assistant) -> Practical:
        """
        Creates and returns a new instance of a base Practical session.
        """
        return Practical(time=time, room=room, teacher=teacher)


class CourseFactory(ABC):
    """
    Abstract Factory for creating a family of related course products.
    """
    @abstractmethod
    def create_lecture(self, time: str, room: str, teacher: Lecturer) -> Session:
        """
        Creates a lecture session.
        """
        pass
    
    @abstractmethod
    def create_practical(self, time: str, room: str, teacher: Assistant) -> Session:
        """
        Creates a practical session.
        """
        pass
    
    @abstractmethod
    def create_coursework(self, supervisor: ExternalMentor, submission_format: AbstractSubmissionFormat) -> AbstractCourseWork:
        """
        Creates a coursework object.
        """
        pass
    
class ProgrammingCourseFactory(CourseFactory):
    """
    Concrete factory for creating programming course products.
    Uses Dependency Injection for Session Factories.
    """
    def __init__(self, lecture_factory: SessionFactory, practical_factory: SessionFactory):
        self.lecture_factory = lecture_factory
        self.practical_factory = practical_factory

    def create_lecture(self, time, room, teacher) -> ProgrammingLecture:
        """
        Delegates creation of the base session to the injected factory, 
        then returns the specialized ProgrammingLecture.
        """
        base_lecture = self.lecture_factory.create_session(time, room, teacher)
        return ProgrammingLecture(time=base_lecture.time, room=base_lecture.room, teacher=base_lecture.teacher)
    
    def create_practical(self, time, room, teacher) -> ProgrammingPractical:
        """
        Delegates creation of the base session to the injected factory, 
        then returns the specialized ProgrammingPractical.
        """
        base_practical = self.practical_factory.create_session(time, room, teacher)
        return ProgrammingPractical(time=base_practical.time, room=base_practical.room, teacher=base_practical.teacher)
    
    def create_coursework(self, supervisor, submission_format) -> ProgrammingCourseWork:
        """
        Creates the specialized ProgrammingCourseWork product.
        """
        return ProgrammingCourseWork(supervisor=supervisor, submission_format=submission_format)
    
class MathCourseFactory(CourseFactory):
    """
    Concrete factory for creating math course products.
    """
    def __init__(self, lecture_factory: SessionFactory, practical_factory: SessionFactory):
        self.lecture_factory = lecture_factory
        self.practical_factory = practical_factory

    def create_lecture(self, time, room, teacher) -> MathLecture:
        base_lecture = self.lecture_factory.create_session(time, room, teacher)
        return MathLecture(time=base_lecture.time, room=base_lecture.room, teacher=base_lecture.teacher)
    
    def create_practical(self, time, room, teacher) -> MathPractical:
        base_practical = self.practical_factory.create_session(time, room, teacher)
        return MathPractical(time=base_practical.time, room=base_practical.room, teacher=base_practical.teacher)
    
    def create_coursework(self, supervisor, submission_format) -> MathCourseWork:
        return MathCourseWork(supervisor=supervisor, submission_format=submission_format)
    
class DatabasesCourseFactory(CourseFactory):
    """
    Concrete factory for creating database course products.
    """
    def __init__(self, lecture_factory: SessionFactory, practical_factory: SessionFactory):
        self.lecture_factory = lecture_factory
        self.practical_factory = practical_factory

    def create_lecture(self, time, room, teacher) -> DatabasesLecture:
        base_lecture = self.lecture_factory.create_session(time, room, teacher)
        return DatabasesLecture(time=base_lecture.time, room=base_lecture.room, teacher=base_lecture.teacher)
    
    def create_practical(self, time, room, teacher) -> DatabasesPractical:
        base_practical = self.practical_factory.create_session(time, room, teacher)
        return DatabasesPractical(time=base_practical.time, room=base_practical.room, teacher=base_practical.teacher)
    
    def create_coursework(self, supervisor, submission_format) -> DatabasesCourseWork:
        return DatabasesCourseWork(supervisor=supervisor, submission_format=submission_format)