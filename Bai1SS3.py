#Phân tích 
# Hiện tại lỗi logic đang sai là do khi code lại khai báo biến tính tổng ở trong vòng lặp vì thế sau mỗi vòng lặp gì nó lại gán về bằng 0 từ đó gây ra mất dữ liệu trước đó 
# Cách xử lí là nên khai báo biến tính tổng ở ngoài vòng lặp 

#Sửa code 

# Khoi tạo chiếc hộp dựng tổng tiền
total_budget = 0
print(" --- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG -- ")
# Vòng Lặp chạy 3 Lần dể nhập Lương cho 3 nhân viên
for employee_number in range(1, 4):
    print("Đang xử lý nhân vien số", employee_number)
    # Nhập mức Lương
    salary = int(input (" Nhập mức lương (VNĐ): "))
    # Thuc hiện thao tac cộng don tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print (" KET QUA: TONG NGAN SACH CAN CHUAN BI LA:", total_budget, "VND")