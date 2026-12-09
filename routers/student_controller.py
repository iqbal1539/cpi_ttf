from fastapi import APIRouter, status

from schema import StudentCreate, StudentResponse, StudentUpdate

from service.student_service import StudentService

router = APIRouter(prefix="/student", tags=["Student"])

@router.get("/student")
def get_all_students():
    service = StudentService()
    return service.get_students()

@router.post("/student",status_code=status.HTTP_201_CREATED)
def add_student(student: StudentCreate):
    service = StudentService()
    return service.add_student(student)

@router.patch("/student/{roll}",status_code=status.HTTP_200_OK)
def update_student(roll: int, student: StudentUpdate):
    service = StudentService()
    return service.update_student(roll, student)

