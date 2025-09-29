from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()


class student(BaseModel):
    id: int
    name: str
    age: int
    grade: str


students = []


@app.get("/")
def home():
    return {'message': 'Welcome to student API'}


@app.get('/student', response_model=list[student])
def get_student():
    return students


@app.get('/students/{student_id}', response_model=student)
def get_student(student_id: int):
    for student in students:
        if student.id == student_id:
            return student
    raise HTTPException(status_code=404, detail='student not found')

#
@app.post('/students', response_model=student)
def create_student(student: student):
    students.append(student)
    return student


@app.put('/students/{student_id', response_model=student)
def update_student(student_id: int, updated_student: student):
    for x, student in enumerate(students):
        if student.id == student_id:
            students[x] = updated_student
            return updated_student
    raise HTTPException(status_code=404, detail='student not found')


@app.delete('/students/{student_id}')
def delete_student(student_id: int):
    def delete_student(student_id: int):
        for index, student in enumerate(students):
            if student.id == student_id:
                students.pop(index)
                return {'message': 'student deleted'}

    raise HTTPException(status_code=404, detail='student not found')








