from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Clients(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    status: Optional[str]=None
    assigned_user_id: Optional[int]=None
    created_at: Optional[Any]=None


class ReadClients(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    status: Optional[str]=None
    assigned_user_id: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class LoanApplications(BaseModel):
    client_id: Optional[int]=None
    loan_type: Optional[str]=None
    amount_requested: Optional[float]=None
    status: Optional[str]=None
    application_date: Optional[datetime.date]=None
    officer_id: Optional[int]=None
    created_at: Optional[Any]=None


class ReadLoanApplications(BaseModel):
    client_id: Optional[int]=None
    loan_type: Optional[str]=None
    amount_requested: Optional[float]=None
    status: Optional[str]=None
    application_date: Optional[datetime.date]=None
    officer_id: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    client_id: Optional[int]=None
    user_id: Optional[int]=None
    activity_type: Optional[str]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None


class ReadActivities(BaseModel):
    client_id: Optional[int]=None
    user_id: Optional[int]=None
    activity_type: Optional[str]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostClients(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    status: Optional[str]=None
    assigned_user_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    client_id: Optional[int]=None
    user_id: Optional[int]=None
    activity_type: Optional[str]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutClientsId(BaseModel):
    id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    status: Optional[str]=None
    assigned_user_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLoanApplications(BaseModel):
    client_id: Optional[int]=None
    loan_type: Optional[str]=None
    amount_requested: Optional[Any]=None
    status: Optional[str]=None
    application_date: Optional[Any]=None
    officer_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLoanApplicationsId(BaseModel):
    id: Optional[int]=None
    client_id: Optional[int]=None
    loan_type: Optional[str]=None
    amount_requested: Optional[Any]=None
    status: Optional[str]=None
    application_date: Optional[Any]=None
    officer_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: Optional[int]=None
    client_id: Optional[int]=None
    user_id: Optional[int]=None
    activity_type: Optional[str]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetClientsIdQueryParams(BaseModel):
    """Query parameter validation for get_clients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLoanApplicationsIdQueryParams(BaseModel):
    """Query parameter validation for get_loan_applications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteClientsIdQueryParams(BaseModel):
    """Query parameter validation for delete_clients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLoanApplicationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_loan_applications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
