from typing import Set
from datetime import datetime
import events

class Enrollment:
    def __init__(self, student_id: str, offering_id: str):
        self.student_id = student_id
        self.offering_id = offering_id
        self.registration_date = datetime.now()





class Student:
    def __init__(self, id: str, name: str, surname: str):
        self.id = id
        self.name = name
        self.surname = surname
        self.registered_courses = set()  # store offering_id
        self.events = []  # Initialize an empty list to store events
        self.enrollments = []  # List of enrollments (Enrollment objects)


    



    def create_enrollment(self, offering_id: str):
        # Enrollment nesnesi oluşturuluyor
        enrollment = Enrollment(student_id=self.id, offering_id=offering_id, registration_date=datetime.now())
        
        # Enrollment'ı öğrenciye ekle
        self.enrollments.append(enrollment)
        
       

    
    


    def can_register_for_class(self, offering_id: int) -> bool:
        # Add/Drop Week kontrolü
        current_date = datetime.now()

        
        add_drop_week_start = datetime(2025, 1, 10)  # Add/Drop Week başlangıcı
        add_drop_week_end = datetime(2025, 1, 17)  # Add/Drop Week bitişi

        if not (add_drop_week_start <= current_date <= add_drop_week_end):
            print("You cannot register for classes outside the Add/Drop Week.")
            return False
        
        # Capacity kontrolü (Dersin kapasitesi kontrolü)
        offering = self.get_course_offering(offering_id)
        
        if offering and offering.is_full():
            print(f"The class for offering {offering_id} is full. You cannot register.")
            return False

        # Ders kaydı için başka engeller varsa, buraya eklenebilir.
        return True
    



class CourseOffering:
    def __init__(self, id: str, course_name: str, capacity: int):
        self.id = id
        self.course_name = course_name
        self.capacity = capacity
        self.enrolled_students = set()  # store student_id
        self.events = []  # Initialize an empty list to store events

    def add_enrolled_student(self, student_id: str):
        if len(self.enrolled_students) >= self.capacity:
            raise ValueError(f"Course offering {self.id} has reached its capacity")
        
        self.enrolled_students.add(student_id)
        self.update_capacity()


    def update_capacity(self):
        """ Update capacity based on the current number of enrolled students. """
        # Atomically update capacity after a student has been added
        self.capacity = max(0, self.capacity - len(self.enrolled_students))
        # Ensure capacity doesn't go negative (optional: depending on your logic)
        if self.capacity <= 0:
            raise ValueError("No more capacity available for new enrollments")
