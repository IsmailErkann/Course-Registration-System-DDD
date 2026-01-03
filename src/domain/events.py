from dataclasses import dataclass
from datetime import datetime

@dataclass
class Event:
    pass

@dataclass
class StudentRegisteredEvent(Event):
    student_id: int
    offering_id: int
    registration_date: datetime