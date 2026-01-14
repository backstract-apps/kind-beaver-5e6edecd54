from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class NumbersA(BaseModel):
    num1: Optional[Union[int, float]]=None
    num2: Optional[Union[int, float]]=None


class ReadNumbersA(BaseModel):
    num1: Optional[Union[int, float]]=None
    num2: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class NumbersB(BaseModel):
    num3: Optional[Union[int, float]]=None
    num4: Optional[Union[int, float]]=None


class ReadNumbersB(BaseModel):
    num3: Optional[Union[int, float]]=None
    num4: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostNumbersB(BaseModel):
    num3: Optional[Any]=None
    num4: Optional[Any]=None

    class Config:
        from_attributes = True



class PutNumbersAId(BaseModel):
    id: Any = Field(...)
    num1: Optional[Any]=None
    num2: Optional[Any]=None

    class Config:
        from_attributes = True



class PutNumbersBId(BaseModel):
    id: Any = Field(...)
    num3: Optional[Any]=None
    num4: Optional[Any]=None

    class Config:
        from_attributes = True



class PostNumbersA(BaseModel):
    num1: Optional[Any]=None
    num2: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteNumbersBIdQueryParams(BaseModel):
    """Query parameter validation for delete_numbers_b_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNumbersBIdQueryParams(BaseModel):
    """Query parameter validation for get_numbers_b_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNumbersAIdQueryParams(BaseModel):
    """Query parameter validation for get_numbers_a_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNumbersAIdQueryParams(BaseModel):
    """Query parameter validation for delete_numbers_a_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
