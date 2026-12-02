"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau. Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]

# Giới hạn hợp lệ của một hóa đơn (đồng)
MIN_AMOUNT = 1000
MAX_AMOUNT = 5000000
# Số tiền ứng với 1 điểm
MONEY_PER_POINT = 10000

AMOUNT_ERROR = "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
THRESHOLD_ERROR = "Ngưỡng phải là số nguyên dương"


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tổng điểm: mỗi hóa đơn được (số tiền // 10000) điểm. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: lịch sử rỗng thì 0 điểm
    if not bills:
        return 0
    # Bước đệ quy: điểm hóa đơn đầu + tổng điểm phần còn lại (list ngắn đi 1)
    first_points = bills[0] // MONEY_PER_POINT
    return first_points + total_points(bills[1:])


def count_big(bills, threshold):
    """Số hóa đơn có số tiền >= threshold. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: lịch sử rỗng thì không có hóa đơn nào
    if not bills:
        return 0
    # Hóa đơn đầu được tính 1 nếu đạt ngưỡng (bằng ngưỡng cũng tính)
    first_count = 1 if bills[0] >= threshold else 0
    # Bước đệ quy: cộng với số hóa đơn đạt ngưỡng trong phần còn lại
    return first_count + count_big(bills[1:], threshold)


def largest(bills):
    """Hóa đơn lớn nhất; lịch sử rỗng trả None. Đệ quy, không vòng lặp, không dùng max()."""
    # Trường hợp cơ sở: lịch sử rỗng thì không có hóa đơn lớn nhất
    if not bills:
        return None
    # Bước đệ quy: tìm hóa đơn lớn nhất trong phần còn lại
    rest_largest = largest(bills[1:])
    # So sánh hóa đơn đầu với kết quả phần còn lại (phần còn lại rỗng thì lấy hóa đơn đầu)
    if rest_largest is None or bills[0] > rest_largest:
        return bills[0]
    return rest_largest


def add_bill(bills, amount_text):
    """Thêm hóa đơn vào cuối lịch sử, trả về số tiền. Lỗi (lịch sử giữ nguyên):
    "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"."""
    # Chuyển chuỗi nhập sang số nguyên; "12.5", "abc", "" đều không hợp lệ
    try:
        amount = int(amount_text.strip())
    except ValueError:
        raise ValueError(AMOUNT_ERROR)
    # Kiểm tra khoảng hợp lệ trước khi thêm để lịch sử giữ nguyên khi lỗi
    if amount < MIN_AMOUNT or amount > MAX_AMOUNT:
        raise ValueError(AMOUNT_ERROR)
    bills.append(amount)
    return amount


def parse_threshold(threshold_text):
    """Chuyển chuỗi ngưỡng thành số nguyên dương. Lỗi: "Ngưỡng phải là số nguyên dương"."""
    try:
        threshold = int(threshold_text.strip())
    except ValueError:
        raise ValueError(THRESHOLD_ERROR)
    if threshold <= 0:
        raise ValueError(THRESHOLD_ERROR)
    return threshold


def tier(points):
    """Có sẵn. Hạng thẻ theo điểm: dưới 50 "Thành viên", từ 50 "Bạc", từ 100 "Vàng", từ 200 "Kim cương"."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"
