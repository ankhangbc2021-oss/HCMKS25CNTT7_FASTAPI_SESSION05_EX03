"""
Phần 1: Phân tích và thiết kế giải pháp
1. Phân tích bài toán
Input API nhận:
student_id: ID học viên muốn đăng ký.
course_id: ID khóa học muốn đăng ký.
Output khi thành công:
HTTP status code 201 Created.
Thông báo "Register successfully" kèm dữ liệu phiếu đăng ký mới.
Output khi thất bại:
HTTP status code 400 Bad Request.
Thông báo lỗi cụ thể:
"Student not found" nếu student_id không tồn tại.
"Course not found" nếu course_id không tồn tại.
"Student already registered this course" nếu học viên đã đăng ký khóa học này.
"Course is full" nếu khóa học đã đủ sĩ số.
2. Đề xuất giải pháp
Bước 1: Kiểm tra student_id có tồn tại trong danh sách students.
Bước 2: Kiểm tra course_id có tồn tại trong danh sách courses.
Bước 3: Kiểm tra xem học viên đã đăng ký khóa học này chưa.
Bước 4: Kiểm tra số lượng đăng ký hiện tại của khóa học so với capacity.
Bước 5: Nếu tất cả điều kiện hợp lệ, tạo phiếu đăng ký mới và trả về 201 Created.
"""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"},
]

courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2},
]

registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1},
]


class RegistrationCreate(BaseModel):
    student_id: int
    course_id: int


@app.post("/registrations", status_code=status.HTTP_201_CREATED)
def create_registration(registration: RegistrationCreate):
    # Kiểm tra student_id tồn tại
    if not any(s["id"] == registration.student_id for s in students):
        raise HTTPException(status_code=400, detail="Student not found")

    # Kiểm tra course_id tồn tại
    course = next((c for c in courses if c["id"] == registration.course_id), None)
    if not course:
        raise HTTPException(status_code=400, detail="Course not found")

    # Kiểm tra học viên đã đăng ký khóa học này chưa
    for r in registrations:
        if (
            r["student_id"] == registration.student_id
            and r["course_id"] == registration.course_id
        ):
            raise HTTPException(
                status_code=400, detail="Student already registered this course"
            )

    # Kiểm tra sĩ số khóa học
    current_count = sum(
        1 for r in registrations if r["course_id"] == registration.course_id
    )
    if current_count >= course["capacity"]:
        raise HTTPException(status_code=400, detail="Course is full")

    # Tạo phiếu đăng ký mới
    new_registration = {
        "id": len(registrations) + 1,
        "student_id": registration.student_id,
        "course_id": registration.course_id,
    }
    registrations.append(new_registration)

    return {"message": "Register successfully", "data": new_registration}
