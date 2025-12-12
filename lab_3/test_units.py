import pytest
from teacher import Lecturer, Assistant, ExternalMentor
from sessions import Practical
from courses import ProgrammingCourseWork
from abstract_factory import ProgrammingCourseFactory, LectureFactory, PracticalFactory
from sessions import OnlineUploadSubmission

def test_practical_factory_creates_practical_object():
    factory = PracticalFactory()
    assistant = Assistant("Maria")
    
    session = factory.create_session(time="13:00", room="404", teacher=assistant)
    
    assert isinstance(session, Practical)
    assert session.time == "13:00"
    assert session.teacher.name == "Maria"
    assert session.perform() == "Assistant Maria is running a practical class at 13:00."

def test_abstract_factory_creates_coursework_product():
    lecture_factory_inst = LectureFactory()
    practical_factory_inst = PracticalFactory()
    factory = ProgrammingCourseFactory(lecture_factory=lecture_factory_inst, practical_factory=practical_factory_inst)
    
    mentor = ExternalMentor("Dmytro")
    submission_format = OnlineUploadSubmission()
    
    coursework = factory.create_coursework(mentor, submission_format)
    
    assert isinstance(coursework, ProgrammingCourseWork)
    assert coursework.supervisor == mentor

def test_lecture_rejection_of_external_mentor():
    lecture_factory_inst = LectureFactory()
    practical_factory_inst = PracticalFactory()
    factory = ProgrammingCourseFactory(lecture_factory=lecture_factory_inst, practical_factory=practical_factory_inst)
    
    mentor = ExternalMentor("Guest")
    
    with pytest.raises(TypeError):
        factory.create_lecture(time="09:00", room="101", teacher=mentor)