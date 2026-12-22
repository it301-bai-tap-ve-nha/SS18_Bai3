"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    # Bỏ khoảng trắng hai đầu và kiểm tra đúng khung HH:MM.
    cleaned_time = text.strip() if isinstance(text, str) else ""
    if len(cleaned_time) != 5 or cleaned_time[2] != ":":
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hour_text = cleaned_time[0:2]
    minute_text = cleaned_time[3:5]
    if not (hour_text.isascii() and hour_text.isdigit()
            and minute_text.isascii() and minute_text.isdigit()):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hour = int(hour_text)
    minute = int(minute_text)
    # Kiểm tra giờ trong khoảng 08-23 và phút trong khoảng 00-59.
    if not (8 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return cleaned_time


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    show_code = code.strip().upper() if isinstance(code, str) else ""
    for show in shows:
        if show[0].strip().upper() == show_code:
            return show
    raise ValueError(f"Không có suất {show_code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    # Chuẩn hóa mã suất và kiểm tra không rỗng, không trùng lặp.
    show_code = code.strip().upper() if isinstance(code, str) else ""
    if not show_code:
        raise ValueError(f"Mã suất trống hoặc đã có: {show_code}")
    for show in shows:
        if show[0].strip().upper() == show_code:
            raise ValueError(f"Mã suất trống hoặc đã có: {show_code}")
    # Kiểm tra tên phim và giờ chiếu.
    film_name = film.strip() if isinstance(film, str) else ""
    if not film_name:
        raise ValueError("Tên phim không được để trống")
    show_time = check_time(time_text)
    # Kiểm tra thủ công số ghế là số nguyên từ 0 đến 200.
    if isinstance(seats_text, int) and not isinstance(seats_text, bool):
        seats = seats_text
    elif isinstance(seats_text, str):
        cleaned_seats = seats_text.strip()
        if not (cleaned_seats.isascii() and cleaned_seats.isdigit()):
            raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
        seats = int(cleaned_seats)
    else:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    if not (0 <= seats <= 200):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    shows.append([show_code, film_name, show_time, seats])
    return show_code


def comes_before(first_show, second_show, mode):
    """Trả True nếu first_show phải đứng trước second_show theo mode."""
    if mode == "gio":
        return (first_show[2], first_show[0]) < (second_show[2], second_show[0])
    if mode == "ghe":
        return (-first_show[3], first_show[0]) < (-second_show[3], second_show[0])
    raise ValueError("Chế độ xếp phải là gio hoặc ghe")


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    if mode not in ("gio", "ghe"):
        raise ValueError("Chế độ xếp phải là gio hoặc ghe")
    # Tạo bản chép độc lập để không làm thay đổi lịch gốc.
    copied_shows = [show[:] for show in shows]
    length = len(copied_shows)
    passes = 0
    # Bubble sort có cờ swapped để dừng sớm khi danh sách đã đúng thứ tự.
    for pass_index in range(length - 1):
        swapped = False
        for index in range(length - 1 - pass_index):
            if comes_before(copied_shows[index + 1], copied_shows[index], mode):
                copied_shows[index], copied_shows[index + 1] = copied_shows[index + 1], copied_shows[index]
                swapped = True
        passes += 1
        if not swapped:
            break
    return copied_shows, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    target_show = find_show(shows, code)
    # Kiểm tra thủ công số vé là số nguyên từ 1 đến 10.
    if isinstance(qty_text, int) and not isinstance(qty_text, bool):
        qty = qty_text
    elif isinstance(qty_text, str):
        cleaned_qty = qty_text.strip()
        if not (cleaned_qty.isascii() and cleaned_qty.isdigit()):
            raise ValueError("Số vé phải từ 1 đến 10")
        qty = int(cleaned_qty)
    else:
        raise ValueError("Số vé phải từ 1 đến 10")
    if not (1 <= qty <= 10):
        raise ValueError("Số vé phải từ 1 đến 10")
    # Kiểm tra còn đủ ghế trống trước khi trừ vé.
    if qty > target_show[3]:
        raise ValueError(f"Suất {target_show[0]} chỉ còn {target_show[3]} ghế")
    target_show[3] -= qty
    return target_show[3]