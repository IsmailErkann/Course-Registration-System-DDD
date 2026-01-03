from __future__ import annotations
import abc
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm.session import Session
from adapters import repository

class AbstractStudentUnitOfWork(abc.ABC):
    students: repository.AbstractStudentRepository
    
    def __enter__(self) -> AbstractStudentUnitOfWork:
        return self
    
    def __exit__(self, *args):
        self.rollback()
    
    @abc.abstractmethod
    def commit(self):
        raise NotImplementedError
    
    @abc.abstractmethod
    def rollback(self):
        raise NotImplementedError

class AbstractCourseOfferingUnitOfWork(abc.ABC):
    offerings: repository.AbstractCourseOfferingRepository
    
    def __enter__(self) -> AbstractCourseOfferingUnitOfWork:
        return self
    
    def __exit__(self, *args):
        self.rollback()
    
    @abc.abstractmethod
    def commit(self):
        raise NotImplementedError
    
    @abc.abstractmethod
    def rollback(self):
        raise NotImplementedError

DEFAULT_SESSION_FACTORY = sessionmaker(
    bind=create_engine('sqlite:///university.db')
)

class SqlAlchemyStudentUnitOfWork(AbstractStudentUnitOfWork):
    def __init__(self, session_factory=DEFAULT_SESSION_FACTORY):
        self.session_factory = session_factory
    
    def __enter__(self):
        self.session = self.session_factory()  # type: Session
        self.students = repository.SqlAlchemyStudentRepository(self.session)
        return super().__enter__()
    
    def __exit__(self, *args):
        super().__exit__(*args)
        self.session.close()
    
    def commit(self):
        self.session.commit()
    
    def rollback(self):
        self.session.rollback()

class SqlAlchemyCourseOfferingUnitOfWork(AbstractCourseOfferingUnitOfWork):
    def __init__(self, session_factory=DEFAULT_SESSION_FACTORY):
        self.session_factory = session_factory
    
    def __enter__(self):
        self.session = self.session_factory()  # type: Session
        self.offerings = repository.SqlAlchemyCourseOfferingRepository(self.session)
        return super().__enter__()
    
    def __exit__(self, *args):
        super().__exit__(*args)
        self.session.close()
    
    def commit(self):
        self.session.commit()
    
    def rollback(self):
        self.session.rollback()