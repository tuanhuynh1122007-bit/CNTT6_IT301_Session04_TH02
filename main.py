"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    text = input(prompt).strip()
    if not text.isdigit() or not low <= int(text) <= high:
        raise ValueError(message)
    return int(text)


def print_yearly_balances(balances, year=1):
    """In danh sách số dư cuối từng năm bằng đệ quy."""
    if not balances:
        return
    print(f"Năm {year}: {money(balances[0])}")
    print_yearly_balances(balances[1:], year + 1)


def input_savings():
    """Chức năng 1: đọc và kiểm tra tiền gửi cùng lãi suất rồi trả về (principal, rate_bp)."""
    principal = parse_money(input("Tiền gửi (đồng): "))
    rate_bp = parse_rate(input("Lãi suất (%/năm): "))
    return principal, rate_bp


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None
    rate_bp = None

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "5":
            print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
            break
        if choice not in {"1", "2", "3", "4"}:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == "1":
            try:
                new_principal, new_rate_bp = input_savings()
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                principal, rate_bp = new_principal, new_rate_bp
                print(f"Đã lưu: gửi {money(principal)}, lãi {rate_bp / 100:.2f}%/năm.")
            continue

        if principal is None or rate_bp is None:
            print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
            continue

        try:
            if choice == "2":
                months = read_count("Số tháng: ", 1, 600, "Số tháng phải là số nguyên từ 1 đến 600")
                result = balance_after(principal, rate_bp, months)
                print(f"Sau {months} tháng: {money(result)}")
            elif choice == "3":
                target = parse_money(input("Mục tiêu (đồng): "))
                needed_months = months_to_reach(principal, rate_bp, target)
                print(f"Cần {needed_months} tháng để đạt {money(target)}.")
            elif choice == "4":
                years = read_count("Số năm: ", 1, 50, "Số năm phải là số nguyên từ 1 đến 50")
                balances = yearly_table(principal, rate_bp, years)
                print_yearly_balances(balances)
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
