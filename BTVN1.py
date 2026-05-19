"""
PHÂN TÍCH LỖI LOGIC
Giả sử nhập:
- Nhân viên 1: 3.000.000
- Nhân viên 2: 6.000.000

Trong code cũ:
for employee_number in range(1, 4):
    total_budget = 0

Biến total_budget bị gán lại bằng 0
sau mỗi lần vòng lặp chạy.

Lần 1:
total_budget = 0
total_budget = 0 + 5000000
-> total_budget = 5000000

Lần 2:
total_budget lại bị reset về 0
total_budget = 0 + 4000000
-> total_budget = 4000000

- NGUYÊN NHÂN LỖI
Lỗi xảy ra vì:
total_budget = 0 được đặt bên trong vòng lặp. Điều này làm biến bị khởi tạo lại liên tục 
từ đó không thể cộng dồn tính tổng
"""

print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")

total_budget = 0

for employee_number in range(1, 4):
    print(f"\nĐang xử lý nhân viên số {employee_number}")
    salary = int(input("Nhập mức lương (VNĐ): "))
    total_budget = total_budget + salary

print(f"\n=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ: {total_budget} VNĐ")