from sqlalchemy.orm import Session
import models


def create_student(db: Session, name: str):
    student = models.Student(name=name)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student


def create_group(db: Session, name: str):
    group = models.Group(name=name)
    db.add(group)
    db.commit()
    db.refresh(group)
    return group


def get_student(db: Session, student_id: int):
    return db.get(models.Student, student_id)


def get_group(db: Session, group_id: int):
    return db.get(models.Group, group_id)


def delete_student(db: Session, student_id: int):
    student = db.get(models.Student, student_id)
    if student:
        db.delete(student)
        db.commit()
    return student


def delete_group(db: Session, group_id: int):
    group = db.get(models.Group, group_id)
    if group:
        db.delete(group)
        db.commit()
    return group


def add_student_to_group(db: Session, student_id: int, group_id: int):
    student = db.get(models.Student, student_id)
    group = db.get(models.Group, group_id)
    if not student or not group:
        return None
    student.group_id = group_id
    db.commit()
    return student


def remove_student_from_group(db: Session, student_id: int):
    student = db.get(models.Student, student_id)
    if not student:
        return None
    student.group_id = None
    db.commit()
    return student


def get_students_in_group(db: Session, group_id: int):
    return db.query(models.Student).filter(models.Student.group_id == group_id).all()


def transfer_student(db: Session, student_id: int, new_group_id: int):
    student = db.get(models.Student, student_id)
    group = db.get(models.Group, new_group_id)
    if not student or not group:
        return None
    student.group_id = new_group_id
    db.commit()
    return student
