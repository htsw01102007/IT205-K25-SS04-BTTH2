total = 0
day = 0
for i in range(7):
    revenue = int(input(f"Nhập doanh thu Ngày {i+1}: "))
    total += revenue
    day += 1 if revenue >= 5000000 else 0
print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {total} VND")
print(f"Doanh thu trung bình mỗi ngày: {total//7} VND")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): {day} ngày")