# (1) Phân tích lỗi 

# 1.
# → Là biến toàn cục (Global) vì nó được khai báo bên ngoài hàm.

# 2.
# Vì trong hàm có dòng:
# total_points = total_points + points_earned
# Python hiểu là:
# → bạn đang tạo biến local total_points mới
# → nhưng lại dùng nó trước khi gán giá trị → lỗi.

# 3.
# → Không lỗi vì chỉ đọc biến toàn cục, không gán lại.

# 4. 
# Từ khóa:
# global total_points

# 5. 
# → dùng return để trả về giá trị mới

# (2) Code đúng 
total_points = 100

def add_reward_points(total_points, points_earned):
    total_points = total_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")
    return total_points

total_points = add_reward_points(total_points, 50)

print("Tổng điểm hiện tại của khách hàng:", total_points)