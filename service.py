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
        return datetime.now()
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


async def get_numbers_b(request: Request, db: Session):

    query = db.query(models.NumbersB)

    numbers_b_all = query.all()
    numbers_b_all = (
        [new_data.to_dict() for new_data in numbers_b_all]
        if numbers_b_all
        else numbers_b_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_b_all": numbers_b_all},
    }
    return res


async def post_numbers_b(request: Request, db: Session, raw_data: schemas.PostNumbersB):
    num3: Union[int, float] = raw_data.num3
    num4: Union[int, float] = raw_data.num4

    record_to_be_added = {"num3": num3, "num4": num4}
    new_numbers_b = models.NumbersB(**record_to_be_added)
    db.add(new_numbers_b)
    db.commit()
    db.refresh(new_numbers_b)
    numbers_b_inserted_record = new_numbers_b.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_b_inserted_record": numbers_b_inserted_record},
    }
    return res


async def delete_numbers_b_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.NumbersB)
    query = query.filter(and_(models.NumbersB.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        numbers_b_deleted = record_to_delete.to_dict()
    else:
        numbers_b_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_b_deleted": numbers_b_deleted},
    }
    return res


async def get_numbers_a(request: Request, db: Session):

    query = db.query(models.NumbersA)

    numbers_a_all = query.all()
    numbers_a_all = (
        [new_data.to_dict() for new_data in numbers_a_all]
        if numbers_a_all
        else numbers_a_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_a_all": numbers_a_all},
    }
    return res


async def put_numbers_a_id(
    request: Request, db: Session, raw_data: schemas.PutNumbersAId
):
    id: Union[int, float] = raw_data.id
    num1: Union[int, float] = raw_data.num1
    num2: Union[int, float] = raw_data.num2

    query = db.query(models.NumbersA)
    query = query.filter(and_(models.NumbersA.id == id))
    numbers_a_edited_record = query.first()

    if numbers_a_edited_record:
        for key, value in {"id": id, "num1": num1, "num2": num2}.items():
            setattr(numbers_a_edited_record, key, value)

        db.commit()

        db.refresh(numbers_a_edited_record)

        numbers_a_edited_record = (
            numbers_a_edited_record.to_dict()
            if hasattr(numbers_a_edited_record, "to_dict")
            else vars(numbers_a_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_a_edited_record": numbers_a_edited_record},
    }
    return res


async def get_numbers_b_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.NumbersB)
    query = query.filter(and_(models.NumbersB.id == id))

    numbers_b_one = query.first()

    numbers_b_one = (
        (
            numbers_b_one.to_dict()
            if hasattr(numbers_b_one, "to_dict")
            else vars(numbers_b_one)
        )
        if numbers_b_one
        else numbers_b_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_b_one": numbers_b_one},
    }
    return res


async def get_numbers_a_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.NumbersA)
    query = query.filter(and_(models.NumbersA.id == id))

    numbers_a_one = query.first()

    numbers_a_one = (
        (
            numbers_a_one.to_dict()
            if hasattr(numbers_a_one, "to_dict")
            else vars(numbers_a_one)
        )
        if numbers_a_one
        else numbers_a_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_a_one": numbers_a_one},
    }
    return res


async def put_numbers_b_id(
    request: Request, db: Session, raw_data: schemas.PutNumbersBId
):
    id: Union[int, float] = raw_data.id
    num3: Union[int, float] = raw_data.num3
    num4: Union[int, float] = raw_data.num4

    query = db.query(models.NumbersB)
    query = query.filter(and_(models.NumbersB.id == id))
    numbers_b_edited_record = query.first()

    if numbers_b_edited_record:
        for key, value in {"id": id, "num3": num3, "num4": num4}.items():
            setattr(numbers_b_edited_record, key, value)

        db.commit()

        db.refresh(numbers_b_edited_record)

        numbers_b_edited_record = (
            numbers_b_edited_record.to_dict()
            if hasattr(numbers_b_edited_record, "to_dict")
            else vars(numbers_b_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_b_edited_record": numbers_b_edited_record},
    }
    return res


async def delete_numbers_a_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.NumbersA)
    query = query.filter(and_(models.NumbersA.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        numbers_a_deleted = record_to_delete.to_dict()
    else:
        numbers_a_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_a_deleted": numbers_a_deleted},
    }
    return res


async def post_numbers_a(request: Request, db: Session, raw_data: schemas.PostNumbersA):
    num1: Union[int, float] = raw_data.num1
    num2: Union[int, float] = raw_data.num2

    record_to_be_added = {"num1": num1, "num2": num2}
    new_numbers_a = models.NumbersA(**record_to_be_added)
    db.add(new_numbers_a)
    db.commit()
    db.refresh(new_numbers_a)
    numbers_a_inserted_record = new_numbers_a.to_dict()

    floor_return = math.floor(num1)

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "floor_return": floor_return,
            "numbers_a_inserted_record": numbers_a_inserted_record,
        },
    }
    return res
