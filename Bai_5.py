from fastapi import FastAPI

app = FastAPI(
    title="Chào mừng đến trang quảnn lí sách"
)

@app.get("/")
def home():
    return {
        "message": "Hello"
    }

@app.get("/books")
def get_books():
    return {
        "message": "Lấy danh sách sách"
    }

@app.get("/books/datail")
def get_detail():
    return {
        "message": "Xem chi tiết sách"
    }

@app.get("/books/statistics")
def get_book_statistics():
    return {
        "message": "Xem thống kê sách"
    }

@app.get("/books/newest")
def get_book_newest():
    return {
        "message": "Thông tin sách mới"
    }

@app.get("/books/popular")
def get_book_popular():
    return {
        "message": "Thông tin sách phổ biến"
    }

@app.post("/books")
def create_book():
    return {
        "message": "Thêm mới sách thành công"
    }

@app.put("/books/update")
def update_books():
    return {
        "message": "Cập nhật thông tin sách thành công"
    }

@app.delete("/books/delete")
def delete_book():
    return {
        "message": "Xóa sách thành công"
    }
