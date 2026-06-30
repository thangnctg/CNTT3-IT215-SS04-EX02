from fastapi import FastAPI, HTTPException, status

app = FastAPI()

# Danh sách đơn hàng giả lập ban đầu
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    # Định nghĩa danh sách các trạng thái hợp lệ theo yêu cầu nghiệp vụ
    valid_statuses = ["pending", "paid", "cancelled"]
    
    # Bước 1: Kiểm tra xem status truyền vào có hợp lệ hay không
    if status not in valid_statuses:
        # Trả về thông báo lỗi kèm theo mã lỗi phù hợp (400 Bad Request)
        raise HTTPException(
            status_code=400, 
            detail="Trạng thái đơn hàng không hợp lệ"
        )
        
    # Bước 2: Duyệt danh sách để lọc ra các đơn hàng có status trùng khớp
    filtered_orders = []
    for order in orders:
        if order["status"] == status:
            filtered_orders.append(order)
            
    # Bước 3: Trả về kết quả sau khi đã lọc dữ liệu thành công
    return filtered_orders