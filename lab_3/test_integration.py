import pytest
from teacher import Lecturer, Assistant, ExternalMentor
from sessions import OnlineUploadSubmission
from groups import StudentGroup
from abstract_factory import ProgrammingCourseFactory, PracticalFactory, LectureFactory
from sessions import ProgrammingPractical

def test_group_enrollment_and_conflict_detection():
    lecture_factory_inst = LectureFactory()
    practical_factory_inst = PracticalFactory()
    
    factory = ProgrammingCourseFactory(lecture_factory=lecture_factory_inst, practical_factory=practical_factory_inst)
    
    lecturer = Lecturer("Prof.")
    assistant = Assistant("Asst.")
    mentor = ExternalMentor("Mentor")
    submission = OnlineUploadSubmission()
    group = StudentGroup("FeP-22")

    group.enroll_course(
        factory=factory,
        lecture_time="Tue 10:00",
        practical_time="Mon 14:00",
        room="101",
        lecturer=lecturer,
        assistant=assistant,
        mentor=mentor,
        submission_format=submission
    )

    conflict_factory = PracticalFactory()
    conflict_teacher = Assistant("Conflict Asst.")
    
    conflict_session = conflict_factory.create_session(
        time="Mon 14:00",
        room="202",
        teacher=conflict_teacher
    )
    group.add_session(conflict_session)

    conflicts = group.check_conflicts()
    
    assert len(conflicts) == 1
    assert len(group.schedule) == 3

    c1, c2 = conflicts[0]
    assert c1.teacher == conflict_teacher or c2.teacher == conflict_teacher
    assert isinstance(c1, ProgrammingPractical) or isinstance(c2, ProgrammingPractical)