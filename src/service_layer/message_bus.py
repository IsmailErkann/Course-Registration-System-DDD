from typing import Dict, Callable, List, Type
from domain import events
from service_layer import AbstractStudentUnitOfWork, AbstractCourseOfferingUnitOfWork
from domain import Enrollment

# Olayları ele alan ana fonksiyon
def handle(event: events.Event, student_uow: AbstractStudentUnitOfWork, course_uow: AbstractCourseOfferingUnitOfWork):
    # Olay tipine göre işleyici listeyi al
    handler_list = HANDLERS.get(type(event), [])
    
    # Her bir işleyiciyi çağır
    for handler in handler_list:
        # İşleyici fonksiyonunun her iki UOW'yi alacak şekilde çağrılması
        handler(event, student_uow, course_uow)


# Öğrenci kaydı olayını işleyen işleyici
def handle_Student_registered(event: events.StudentRegisteredEvent, student_uow: AbstractStudentUnitOfWork, course_uow: AbstractCourseOfferingUnitOfWork):
    with student_uow, course_uow:
        # Get student from student unit of work (student UOW)
        student = student_uow.students.get(event.student_id)
        if not student:
            raise ValueError(f"Student {event.student_id} not found")

        # Get course offering from course offering unit of work (course offering UOW)
        offering = course_uow.course_offerings.get(event.offering_id)
        if not offering:
            raise ValueError(f"Course offering {event.offering_id} not found")
        

        # Create enrollment for student and update enrollment list
        student.createEnrollment(offering)



        # Create enrollment for student
        #enrollment = Enrollment(student_id=event.student_id, offering_id=event.offering_id)
        #student.add_enrollment(enrollment)

        

        # Commit changes to both UOWs
        student_uow.commit()
        course_uow.commit()


# Olayları işleyicilere eşleyen sözlük
HANDLERS: Dict[Type[events.Event], List[Callable]] = {
    events.StudentRegisteredEvent: [handle_Student_registered]
}
