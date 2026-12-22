"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def show_schedule(shows, passes):
    """In danh sách suất chiếu theo định dạng màn hình mẫu và số lượt sắp xếp."""
    for code, film, show_time, seats in shows:
        seat_label = "Hết vé" if seats == 0 else f"{seats} ghế trống"
        print(f"{code} | {show_time} | {film} | {seat_label}")
    print(f"(xếp xong sau {passes} lượt)")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        match choice:
            case "1":
                # Hiển thị menu phụ và sắp xếp trên bản chép để giữ nguyên lịch gốc.
                print("1. Theo giờ chiếu")
                print("2. Theo ghế trống")
                sub_choice = input("Xếp theo (1-2): ").strip()
                match sub_choice:
                    case "1":
                        ordered_shows, passes = sort_shows(shows, "gio")
                        show_schedule(ordered_shows, passes)
                    case "2":
                        ordered_shows, passes = sort_shows(shows, "ghe")
                        show_schedule(ordered_shows, passes)
                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
            case "2":
                # Nhập thông tin suất chiếu mới và bắt lỗi dữ liệu.
                code = input("Mã suất: ")
                film = input("Tên phim: ")
                time_text = input("Giờ chiếu (HH:MM): ")
                seats_text = input("Số ghế trống: ")
                try:
                    added_code = add_show(shows, code, film, time_text, seats_text)
                    print(f"Đã thêm suất {added_code}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "3":
                # Thực hiện đặt vé và bắt lỗi nghiệp vụ để chương trình không dừng.
                code = input("Mã suất: ")
                qty_text = input("Số vé: ")
                try:
                    remaining_seats = book(shows, code, qty_text)
                    print(f"Đặt vé thành công. Còn {remaining_seats} ghế")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "4":
                print("Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()