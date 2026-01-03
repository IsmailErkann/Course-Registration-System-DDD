from typing import List, Dict, Callable, Type
from domain import events
from adapters import email
from adapters import repository
from domain import Enrollment


class StudentRegistrationHandler:
    

    def handle_Student_registered(self, event: events.StudentRegisteredEvent, uow: repository.AbstractCourseOfferingUnitOfWork):
        with uow:
            student = uow.students.get(event.student_id)
            offering = uow.course_offerings.get(event.offering_id)
            
        # Create enrollment for student and update enrollment list
            student.createEnrollment(offering)

            
            
            uow.commit()




    
