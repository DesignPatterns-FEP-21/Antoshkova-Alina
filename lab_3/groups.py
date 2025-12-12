from typing import List
from sessions import Session 
from abstract_factory import CourseFactory
from teacher import Lecturer, Assistant, ExternalMentor

class StudentGroup:
    """
    Manages a student group's schedule and enrollment. 
    Acts as the Client for the Abstract Factory pattern.
    """
    
    def __init__(self, name: str):
        self.name = name
        self.schedule: List[Session] = [] 
        
    def add_session(self, session: Session):
        """Adds a session object (Lecture, Practical) to the group's schedule."""
        
        self.schedule.append(session)

    def enroll_course(self, 
                      factory: CourseFactory, 
                      lecture_time: str, 
                      practical_time: str, 
                      room: str, 
                      lecturer: Lecturer, 
                      assistant: Assistant, 
                      mentor: ExternalMentor, 
                      submission_format):
        """
        Uses the Abstract Factory to create a family of related products 
        (lecture, practical, coursework) for a specific course and adds them to the schedule.
        """
       
        lecture = factory.create_lecture(lecture_time, room, lecturer)
        practical = factory.create_practical(practical_time, room, assistant)
        coursework = factory.create_coursework(mentor, submission_format)
        
        self.add_session(lecture)
        self.add_session(practical)
        
        return coursework

    def check_conflicts(self) -> List[tuple]:
        """
        Checks the group's schedule for time conflicts (integrated logic for simplicity).
        Returns a list of tuples, where each tuple contains a pair of conflicting sessions.
        """
        conflicts = []
        time_slots = {} 

        for session in self.schedule:
            time = session.time
            if time in time_slots:
                conflicts.append((session, time_slots[time]))
            else:
                time_slots[time] = session
        
        return conflicts