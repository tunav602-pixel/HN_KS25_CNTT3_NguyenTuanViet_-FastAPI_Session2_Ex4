from fastapi import FastAPI

app = FastAPI()

# Input bài toán
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

@app.get("/books/low-stock")
def get_books():
    '''
    --------------------------------------------------------------------------------
    | Tiêu chí          | Vòng lặp for                 | List comprehension         |
    --------------------------------------------------------------------------------
    | Độ dễ hiểu        | Cao, tuần tự, tường minh     | Thấp hơn khi lồng nhiều if |
    | Độ ngắn gọn       | Dài dòng, tốn nhiều dòng     | Tối ưu, xử lý trên 1 dòng  |
    | Dễ xử lý bẫy      | Rất dễ (dùng .get, continue) | Khó xử lý, dễ rối và sập   |
    | Dễ bảo trì        | Dễ chèn thêm logic mới       | Khó khi nghiệp vụ đổi      |
    --------------------------------------------------------------------------------
    '''
    data = []
    for emp in books:
        check = emp.get("quantity")

        if check is not None:
            if check < 0:
                continue
            if check <= 5:
                data.append(emp)
        
# output 
    if not data:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
    
    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": data
    }
