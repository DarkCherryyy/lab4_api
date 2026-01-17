from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str

class GroupCreate(BaseModel):
    name: str

class Student(BaseModel):
    id: int
    name: str
    group_id: int | None

    class Config:
        orm_mode = True

class Group(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True
