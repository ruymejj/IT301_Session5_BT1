"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier, parse_threshold

EMPTY_MESSAGE = "Chưa có hóa đơn nào."
INVALID_CHOICE = "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
GOODBYE = "Cảm ơn quý khách. Hẹn gặp lại!"
TOO_LONG = "Lỗi: Lịch sử quá dài để tính bằng đệ quy."


def show_menu():
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Chức năng 1: mỗi hóa đơn một dòng có số thứ tự, rồi "Điểm: <p> - Hạng: <hạng>"; rỗng in "Chưa có hóa đơn nào."."""
    if not bills:
        print(EMPTY_MESSAGE)
        return
    # In từng hóa đơn kèm số thứ tự bắt đầu từ 1
    for index, amount in enumerate(bills, start=1):
        print(f"{index}. {money(amount)}")
    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def add_menu(bills):
    """Chức năng 2: hỏi số tiền, thêm hóa đơn vào cuối và in điểm mới."""
    amount_text = input("Số tiền hóa đơn (đồng): ")
    try:
        amount = add_bill(bills, amount_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã thêm hóa đơn {money(amount)}. Điểm mới: {total_points(bills)}.")


def count_menu(bills):
    """Chức năng 3: hỏi ngưỡng (số nguyên dương), in "Có <k> hóa đơn từ <ngưỡng> trở lên."."""
    threshold_text = input("Ngưỡng (đồng): ")
    try:
        threshold = parse_threshold(threshold_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    big_count = count_big(bills, threshold)
    print(f"Có {big_count} hóa đơn từ {money(threshold)} trở lên.")


def largest_menu(bills):
    """Chức năng 4: in hóa đơn lớn nhất; rỗng in "Chưa có hóa đơn nào."."""
    biggest = largest(bills)
    if biggest is None:
        print(EMPTY_MESSAGE)
    else:
        print(f"Hóa đơn lớn nhất: {money(biggest)}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    bills = make_bills()
    # Ánh xạ lựa chọn với hàm xử lý chức năng tương ứng
    actions = {"1": show_history, "2": add_menu, "3": count_menu, "4": largest_menu}
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            # Hết dữ liệu nhập (ví dụ chạy tự động) thì thoát êm
            print()
            print(GOODBYE)
            break
        if choice == "5":
            print(GOODBYE)
            break
        if choice not in actions:
            print(INVALID_CHOICE)
            continue
        try:
            actions[choice](bills)
        except RecursionError:
            # Lịch sử quá dài vượt giới hạn đệ quy: báo lỗi, không dừng chương trình
            print(TOO_LONG)
        except EOFError:
            print()
            print(GOODBYE)
            break


if __name__ == "__main__":
    main()
