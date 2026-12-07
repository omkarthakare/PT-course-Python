from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name: str
    std: int
    marks: float

students = []

@app.post("/students/")
async def create_student(student: Student):
    roll_no = len(students) + 1

    student_data = {
        "roll_no": roll_no,
        "name": student.name,
        "std": student.std,
        "marks": student.marks
    }

    students.append(student_data)
    return student_data

@app.get("/students/{roll_no}")
async def read_student(roll_no: int):
    for student in students:
        if student["roll_no"] == roll_no:
            return student
    return {"error": "Student not found"}

@app.put("/students/{roll_no}")
async def update_student(roll_no: int, student: Student):
    for i in range(len(students)):
        if students[i]["roll_no"] == roll_no:
            students[i] = {
                "roll_no": roll_no,
                "name": student.name,
                "std": student.std,
                "marks": student.marks
            }
            return {"message": "Student updated"}
    return {"error": "Student not found"}

@app.delete("/students/{roll_no}")
async def delete_student(roll_no: int):
    for i in range(len(students)):
        if students[i]["roll_no"] == roll_no:
            deleted = students.pop(i)
            return {
                "message": "Student deleted",
                "student": deleted
            }
    return {"error": "Student not found"}

@app.get("/students/")
async def get_all_students():
    return students