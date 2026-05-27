print("=== BÁO CÁO DOANH THU TUẦN RIKKEI STORE ===")

# Biến lưu tổng doanh thu
total_revenue = 0

# Biến đếm số ngày đạt mục tiêu
target_days = 0

# Nhập doanh thu 7 ngày
for day in range(1, 8):

    revenue = int(input(f"Nhập doanh thu Ngày {day}: "))

    # Cộng dồn doanh thu
    total_revenue += revenue

    # Kiểm tra đạt mục tiêu
    if revenue >= 5000000:
        target_days += 1

# Tính doanh thu trung bình
average_revenue = total_revenue / 7

# Hiển thị kết quả
print("\n--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {total_revenue} VND")
print(f"Doanh thu trung bình mỗi ngày: {int(average_revenue)} VND")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): {target_days} ngày")