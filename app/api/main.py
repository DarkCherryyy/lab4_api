from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models, schemas, crud
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/students", response_model=schemas.Student)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, student.name)


@app.get("/students", response_model=list[schemas.Student])
def get_students(db: Session = Depends(get_db)):
    return db.query(models.Student).all()


@app.get("/students/{student_id}", response_model=schemas.Student)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = crud.get_student(db, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = crud.delete_student(db, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"status": "deleted"}


@app.post("/groups", response_model=schemas.Group)
def create_group(group: schemas.GroupCreate, db: Session = Depends(get_db)):
    return crud.create_group(db, group.name)


@app.get("/groups", response_model=list[schemas.Group])
def get_groups(db: Session = Depends(get_db)):
    return db.query(models.Group).all()


@app.get("/groups/{group_id}", response_model=schemas.Group)
def get_group(group_id: int, db: Session = Depends(get_db)):
    group = crud.get_group(db, group_id)
    if not group:
        raise HTTPException(status_code=404, detail="Group not found")
    return group


@app.delete("/groups/{group_id}")
def delete_group(group_id: int, db: Session = Depends(get_db)):
    group = crud.delete_group(db, group_id)
    if not group:
        raise HTTPException(status_code=404, detail="Group not found")
    return {"status": "deleted"}


@app.post("/groups/{group_id}/students/{student_id}")
def add_student_to_group(group_id: int, student_id: int, db: Session = Depends(get_db)):
    student = crud.add_student_to_group(db, student_id, group_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student or group not found")
    return student


@app.delete("/groups/{group_id}/students/{student_id}")
def remove_student_from_group(group_id: int, student_id: int, db: Session = Depends(get_db)):
    student = crud.get_student(db, student_id)
    if not student or student.group_id != group_id:
        raise HTTPException(status_code=404, detail="Student not in this group")
    return crud.remove_student_from_group(db, student_id)


@app.get("/groups/{group_id}/students", response_model=list[schemas.Student])
def get_students_in_group(group_id: int, db: Session = Depends(get_db)):
    return crud.get_students_in_group(db, group_id)


@app.post("/students/{student_id}/transfer/{new_group_id}")
def transfer_student(student_id: int, new_group_id: int, db: Session = Depends(get_db)):
    student = crud.transfer_student(db, student_id, new_group_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student or group not found")
    return student
