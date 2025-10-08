from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Students(BaseModel):
    email: Optional[str]=None
    name: Optional[str]=None
    date: Optional[datetime.date]=None


class ReadStudents(BaseModel):
    email: Optional[str]=None
    name: Optional[str]=None
    date: Optional[datetime.date]=None
    class Config:
        from_attributes = True




class PostStudents(BaseModel):
    email: Optional[str]=None
    name: Optional[str]=None
    date: Optional[str]=None

    class Config:
        from_attributes = True



class PutStudentsStudentId(BaseModel):
    student_id: Optional[int]=None
    email: Optional[str]=None
    name: Optional[str]=None
    date: Optional[Any]=None

    class Config:
        from_attributes = True

