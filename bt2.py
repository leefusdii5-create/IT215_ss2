# (1) Phân tích lỗi
# 1. Endpoint hiện tại trong source code là:
# /student

# 2. Khi gọi GET /students bị lỗi 404 Not Found vì
# trong chương trình chỉ khai báo endpoint /student,
# không có endpoint /students.

# 3. Endpoint /student chưa phù hợp vì API có yêu cầu
# lấy danh sách sinh viên. Theo RESTful nên dùng danh từ
# số nhiều là /students.

# 4. return students[0] chỉ trả về sinh viên đầu tiên,
# không trả về toàn bộ danh sách sinh viên theo yêu cầu.

# 5. API đúng theo yêu cầu khách hàng là:
# GET /students

# (2) Sửa lỗi
from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"}
]

@app.get("/students")
def get_students():
    return students