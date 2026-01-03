from datetime import datetime
from typing import Optional
from domain import events 
from service_layer import unit_of_work, message_bus

def register_student_for_class(student_id: str, offering_id: str, student_uow: unit_of_work.AbstractStudentUnitOfWork, offering_uow: unit_of_work.AbstractCourseOfferingUnitOfWork):
    # Begin both unit of works
    with student_uow, offering_uow:
        # Get student from student repository
        student = student_uow.students.get_student(student_id)
        if not student:
            raise ValueError(f"Student {student_id} not found")

        # Check if student can register
        if not student.can_register_for_class(offering_id):
            raise ValueError("Student cannot register for this class")

        # Check if student is already registered for the same course
        if offering_id in student.registered_courses:
            raise ValueError(f"Student {student.id} is already registered for course offering {offering_id}")
        
        # Get course offering from course offering repository
        offering = offering_uow.course_offerings.get(offering_id)
        if not offering:
            raise ValueError(f"Course offering {offering_id} not found")

        # Atomically update the course offering's enrolled students list and capacity
        offering.add_enrolled_student(student_id)


        # Create event for student registration
        event = events.StudentRegisteredEvent(
            student_id=student_id,
            offering_id=offering_id,
            registration_date=datetime.now()
        )
        offering.events.append(event)

        # Commit changes for both student and course offering
        student_uow.commit()
        offering_uow.commit()

        # Handle the event using the message bus
        message_bus.handle(event, student_uow,offering_uow)
        


