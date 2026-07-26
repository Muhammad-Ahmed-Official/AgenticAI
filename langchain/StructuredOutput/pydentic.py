from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name: str = "Yasir"
    age: Optional[int] = None
    # email: EmailStr
    cgpa: float = Field(gt=0, lt=10, default=4, description= "Representing cgpa of student") # regex also implement
# new_student = {"name":32}
# new_student = {"name": "Ali"}
new_student = {"age": "21", "cgpa":9}
# new_student = {}
student = Student(**new_student)
# print(type(student))
# print(student)

# std_dict = dict(student)
# print(std_dict)

std_json = student.model_dump_json()
# print(std_json)