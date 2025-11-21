from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Clients(Base):
    __tablename__ = 'clients'
    id = Column(Integer, primary_key=True, autoincrement=True )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    phone = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    assigned_user_id = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class LoanApplications(Base):
    __tablename__ = 'loan_applications'
    id = Column(Integer, primary_key=True, autoincrement=True )
    client_id = Column(Integer, primary_key=False )
    loan_type = Column(String, primary_key=False )
    amount_requested = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    application_date = Column(Date, primary_key=False )
    officer_id = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Activities(Base):
    __tablename__ = 'activities'
    id = Column(Integer, primary_key=True, autoincrement=True )
    client_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    activity_type = Column(String, primary_key=False )
    notes = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


