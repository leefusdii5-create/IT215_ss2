# (1) Phân tích lỗi

# Trace luồng xử lý khi gọi /getStudents
# Client gửi GET /getStudents
# → FastAPI gọi hàm get_students()
# → str(students) chuyển List thành String
# → Ghép chuỗi "Danh sach sinh vien: " + str(students)
# → FastAPI trả về một JSON String

# Vì sao FastAPI không nên trả về String?
# API REST nên trả về dữ liệu dạng JSON.
# Trả về String khiến Frontend chỉ nhận được một chuỗi,
# không thể sử dụng map(), forEach() hoặc truy cập từng phần tử như một List.

# Lỗi trong thiết kế REST endpoint
# Endpoint /getStudents không đúng chuẩn RESTful vì:
# - Dùng động từ "get".
# - Viết theo CamelCase.
# - Nên dùng danh từ số nhiều: /students

# (2) Sửa lỗi
from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]

@app.get("/students")
def get_students():
    return students