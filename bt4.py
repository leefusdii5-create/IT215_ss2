# Phần 1:
# 1. Input của bài toán
# Danh sách books, mỗi sách gồm:
# id, title, quantity.

# 2. Output mong muốn
# API trả về danh sách các sách có quantity <= 5.
# Nếu không có sách nào thì trả về:
# {
#     "message": "Không có sách nào sắp hết hàng",
#     "data": []
# }

# 3. Điều kiện xác định sách sắp hết hàng
# quantity <= 5.

# Phần 2:
# Giải pháp 1:
# Sử dụng vòng lặp for để duyệt từng sách,
# kiểm tra điều kiện rồi thêm vào danh sách kết quả.

# Giải pháp 2:
# Sử dụng List Comprehension để lọc trực tiếp
# các sách thỏa điều kiện.

# Phần 3: So sánh và lựa chọn giải pháp

# Vòng lặp for:
# - Dễ hiểu.
# - Dễ xử lý các trường hợp thiếu quantity hoặc quantity < 0.
# - Dễ bảo trì.

# List comprehension:
# - Ngắn gọn.
# - Khó xử lý các bẫy dữ liệu hơn.
# - Khó đọc hơn khi có nhiều điều kiện.

# Lựa chọn:
# Sử dụng vòng lặp for vì dễ đọc, dễ kiểm tra dữ liệu,
# dễ bổ sung điều kiện và dễ bảo trì.

# Phần 4:
# Bước 1: Khởi tạo FastAPI.
# Bước 2: Khai báo danh sách books.
# Bước 3: Tạo endpoint GET /books/low-stock.
# Bước 4: Duyệt danh sách books.
# Bước 5: Bỏ qua sách thiếu quantity.
# Bước 6: Bỏ qua sách có quantity < 0.
# Bước 7: Lấy các sách có quantity <= 5.
# Bước 8: Nếu không có kết quả, trả về message và data rỗng.
# Bước 9: Nếu có kết quả, trả về danh sách sách sắp hết hàng.

# Phần 5:
from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock = []

    for book in books:
        if "quantity" not in book:
            continue

        if book["quantity"] < 0:
            continue

        if book["quantity"] <= 5:
            low_stock.append(book)

    if len(low_stock) == 0:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }

    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock
    }