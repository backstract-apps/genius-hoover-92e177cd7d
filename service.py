from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_clients_id(db: Session, id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))

    clients_one = query.first()

    clients_one = (
        (
            clients_one.to_dict()
            if hasattr(clients_one, "to_dict")
            else vars(clients_one)
        )
        if clients_one
        else clients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_one": clients_one},
    }
    return res


async def post_clients(db: Session, raw_data: schemas.PostClients):
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone: str = raw_data.phone
    email: str = raw_data.email
    status: str = raw_data.status
    assigned_user_id: int = raw_data.assigned_user_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "status": status,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "assigned_user_id": assigned_user_id,
    }
    new_clients = models.Clients(**record_to_be_added)
    db.add(new_clients)
    db.commit()
    db.refresh(new_clients)
    clients_inserted_record = new_clients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_inserted_record": clients_inserted_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_clients(db: Session):

    query = db.query(models.Clients)

    clients_all = query.all()
    clients_all = (
        [new_data.to_dict() for new_data in clients_all] if clients_all else clients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_all": clients_all},
    }
    return res


async def get_loan_applications(db: Session):

    query = db.query(models.LoanApplications)

    loan_applications_all = query.all()
    loan_applications_all = (
        [new_data.to_dict() for new_data in loan_applications_all]
        if loan_applications_all
        else loan_applications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_all": loan_applications_all},
    }
    return res


async def get_loan_applications_id(db: Session, id: int):

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.id == id))

    loan_applications_one = query.first()

    loan_applications_one = (
        (
            loan_applications_one.to_dict()
            if hasattr(loan_applications_one, "to_dict")
            else vars(loan_applications_one)
        )
        if loan_applications_one
        else loan_applications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_one": loan_applications_one},
    }
    return res


async def get_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    activities_one = query.first()

    activities_one = (
        (
            activities_one.to_dict()
            if hasattr(activities_one, "to_dict")
            else vars(activities_one)
        )
        if activities_one
        else activities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_one": activities_one},
    }
    return res


async def post_activities(db: Session, raw_data: schemas.PostActivities):
    client_id: int = raw_data.client_id
    user_id: int = raw_data.user_id
    activity_type: str = raw_data.activity_type
    notes: str = raw_data.notes
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "notes": notes,
        "user_id": user_id,
        "client_id": client_id,
        "created_at": created_at,
        "activity_type": activity_type,
    }
    new_activities = models.Activities(**record_to_be_added)
    db.add(new_activities)
    db.commit()
    db.refresh(new_activities)
    activities_inserted_record = new_activities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_inserted_record": activities_inserted_record},
    }
    return res


async def put_clients_id(db: Session, raw_data: schemas.PutClientsId):
    id: int = raw_data.id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone: str = raw_data.phone
    email: str = raw_data.email
    status: str = raw_data.status
    assigned_user_id: int = raw_data.assigned_user_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))
    clients_edited_record = query.first()

    if clients_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "status": status,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "assigned_user_id": assigned_user_id,
        }.items():
            setattr(clients_edited_record, key, value)

        db.commit()
        db.refresh(clients_edited_record)

        clients_edited_record = (
            clients_edited_record.to_dict()
            if hasattr(clients_edited_record, "to_dict")
            else vars(clients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_edited_record": clients_edited_record},
    }
    return res


async def delete_clients_id(db: Session, id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        clients_deleted = record_to_delete.to_dict()
    else:
        clients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_deleted": clients_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "created_at": created_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_loan_applications(db: Session, raw_data: schemas.PostLoanApplications):
    client_id: int = raw_data.client_id
    loan_type: str = raw_data.loan_type
    amount_requested: float = raw_data.amount_requested
    status: str = raw_data.status
    application_date: datetime.date = convert_to_datetime(raw_data.application_date)
    officer_id: int = raw_data.officer_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "client_id": client_id,
        "loan_type": loan_type,
        "created_at": created_at,
        "officer_id": officer_id,
        "amount_requested": amount_requested,
        "application_date": application_date,
    }
    new_loan_applications = models.LoanApplications(**record_to_be_added)
    db.add(new_loan_applications)
    db.commit()
    db.refresh(new_loan_applications)
    loan_applications_inserted_record = new_loan_applications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "loan_applications_inserted_record": loan_applications_inserted_record
        },
    }
    return res


async def put_loan_applications_id(
    db: Session, raw_data: schemas.PutLoanApplicationsId
):
    id: int = raw_data.id
    client_id: int = raw_data.client_id
    loan_type: str = raw_data.loan_type
    amount_requested: float = raw_data.amount_requested
    status: str = raw_data.status
    application_date: datetime.date = convert_to_datetime(raw_data.application_date)
    officer_id: int = raw_data.officer_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.id == id))
    loan_applications_edited_record = query.first()

    if loan_applications_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "client_id": client_id,
            "loan_type": loan_type,
            "created_at": created_at,
            "officer_id": officer_id,
            "amount_requested": amount_requested,
            "application_date": application_date,
        }.items():
            setattr(loan_applications_edited_record, key, value)

        db.commit()
        db.refresh(loan_applications_edited_record)

        loan_applications_edited_record = (
            loan_applications_edited_record.to_dict()
            if hasattr(loan_applications_edited_record, "to_dict")
            else vars(loan_applications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_edited_record": loan_applications_edited_record},
    }
    return res


async def get_activities(db: Session):

    query = db.query(models.Activities)

    activities_all = query.all()
    activities_all = (
        [new_data.to_dict() for new_data in activities_all]
        if activities_all
        else activities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_all": activities_all},
    }
    return res


async def put_activities_id(db: Session, raw_data: schemas.PutActivitiesId):
    id: int = raw_data.id
    client_id: int = raw_data.client_id
    user_id: int = raw_data.user_id
    activity_type: str = raw_data.activity_type
    notes: str = raw_data.notes
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))
    activities_edited_record = query.first()

    if activities_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "user_id": user_id,
            "client_id": client_id,
            "created_at": created_at,
            "activity_type": activity_type,
        }.items():
            setattr(activities_edited_record, key, value)

        db.commit()
        db.refresh(activities_edited_record)

        activities_edited_record = (
            activities_edited_record.to_dict()
            if hasattr(activities_edited_record, "to_dict")
            else vars(activities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_edited_record": activities_edited_record},
    }
    return res


async def delete_loan_applications_id(db: Session, id: int):

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        loan_applications_deleted = record_to_delete.to_dict()
    else:
        loan_applications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_deleted": loan_applications_deleted},
    }
    return res


async def delete_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activities_deleted = record_to_delete.to_dict()
    else:
        activities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_deleted": activities_deleted},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "created_at": created_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res
