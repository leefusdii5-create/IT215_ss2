# (1) Phân tích lỗi
# 1. Input của bài toán
# Danh sách sinh viên (students), mỗi sinh viên gồm:
# id, name, status.

# 2. Output mong muốn
# API trả về danh sách các sinh viên có status = "active".
# Nếu không có sinh viên nào thì trả về:
# {
#     "message": "Khong co sinh vien dang hoc",
#     "data": []
# }

# 3. Điều kiện xác định sinh viên đang học
# Sinh viên có status = "active".

# 4. Các bước xử lý API GET /students/active
# - Nhận request GET /students/active.
# - Duyệt danh sách students.
# - Lọc các sinh viên có status = "active".
# - Nếu danh sách rỗng thì trả về message và data rỗng.
# - Nếu có dữ liệu thì trả về danh sách sinh viên đang học.

# (2) Sửa lỗi
from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_active_students():
    active_students = []

    for student in students:
        if student["status"] == "active":
            active_students.append(student)

    if len(active_students) == 0:
        return {
            "message": "Khong co sinh vien dang hoc",
            "data": []
        }

    return active_students