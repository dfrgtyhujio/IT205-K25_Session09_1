# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Sửa mã đơn hàng GE002 thành GE002-UPDATED
delivery_orders[2] = "GE002-UPDATED"

# Xóa đơn hàng bị khách hủy
delivery_orders.remove("GE003-CANCEL")

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)


# Trạng thái danh sách sau khi chèn GE000: ["GE000", "GE001", "GE002", "GE003-CANCEL", "GE004"]
# Lỗi dòng sửa GE002: Sai chỉ số. Index 1 lúc này là "GE001", còn "GE002" đã dịch sang index 2
# Lỗi dòng remove(3): Hàm remove() xóa theo giá trị, không phải vị trí
# Cách xóa GE003-CANCEL: delivery_orders.remove("GE003-CANCEL")
# Tác dụng của pop(): Cắt phần tử cuối cùng ra khỏi list và trả về giá trị đó
# Lỗi in transferred_order: Biến chưa được định nghĩa (chưa gán kết quả của pop() vào biến)
# Cách lưu biến từ pop(): transferred_order = delivery_orders.pop()