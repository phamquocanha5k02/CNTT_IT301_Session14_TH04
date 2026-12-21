"""Chương trình menu dòng lệnh quét vé Lotte Cinema. Chạy: python main.py"""
from quet_ve import make_show, scan, refund, arrived_line, not_arrived


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LOTTE CINEMA - SOÁT VÉ =====")
    print("1. Quét vé")
    print("2. Hoàn vé")
    print("3. Thống kê suất chiếu")
    print("4. Thoát")


def show_stats_menu():
    """In menu phụ của chức năng thống kê suất chiếu."""
    print("1. Số khách đã vào")
    print("2. Danh sách vé chưa vào")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    tickets = make_show()
    scanned = set()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
        except EOFError:
            break

        try:
            if choice == "1":
                code_text = input("Mã vé: ")
                seat = scan(tickets, scanned, code_text)
                print(f"Mời vào, ghế {seat}.")
            elif choice == "2":
                code_text = input("Mã vé cần hoàn: ")
                seat = refund(tickets, scanned, code_text)
                print(f"Đã hoàn vé, ghế {seat} được mở bán lại.")
            elif choice == "3":
                show_stats_menu()
                sub_choice = input("Chọn mục thống kê (1-2): ").strip()
                if sub_choice == "1":
                    print(arrived_line(tickets, scanned))
                elif sub_choice == "2":
                    pending_tickets = not_arrived(tickets, scanned)
                    if pending_tickets:
                        print("Chưa vào: " + ", ".join(pending_tickets))
                    else:
                        print("Chưa vào: không có")
                else:
                    print("Lựa chọn không hợp lệ.")
            elif choice == "4":
                print(f"{arrived_line(tickets, scanned)}. Đóng cửa phòng chiếu!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
