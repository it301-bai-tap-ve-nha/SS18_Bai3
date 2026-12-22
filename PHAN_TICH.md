# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem suất chiếu | Lựa chọn "1" (str), sau đó lựa chọn menu phụ "1" (theo giờ) hoặc "2" (theo ghế trống) | Từng dòng `<mã> \| <giờ> \| <tên phim> \| <số ghế> ghế trống` (0 ghế in `Hết vé`), cuối danh sách in `(xếp xong sau <k> lượt)` | Menu phụ sai: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` Cùng khóa (Bẫy 1): S1 và S5 cùng 42 ghế thì S1 đứng trước S5. Dừng sớm (Bẫy 2): lịch đã xếp chạy 1 lượt, lệch 1 cặp kề chạy 2 lượt, rỗng chạy 0 lượt. Xem liên tiếp hai cách vẫn giữ nguyên lịch gốc (Bẫy 5), không dùng `sort()`/`sorted()`. |
| 2. Thêm suất chiếu | Lựa chọn "2" (str); mã suất (str), tên phim (str), giờ chiếu HH:MM (str), số ghế trống (str -> int) | Chuẩn hóa mã viết hoa, thêm vào cuối lịch gốc, in `Đã thêm suất <MÃ>` | Mã trống hoặc trùng kể cả viết thường như s1 trùng S1: `Lỗi: Mã suất trống hoặc đã có: <MÃ>`. Tên phim rỗng: `Lỗi: Tên phim không được để trống`. Giờ sai như 07:59, 24:00, 9:15, 09:60, 09-15, ab:cd, chuỗi rỗng (Bẫy 3): `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`. Ghế không phải số nguyên hoặc ngoài 0-200: `Lỗi: Số ghế phải là số nguyên từ 0 đến 200`. Lỗi không làm đổi lịch gốc. |
| 3. Đặt vé | Lựa chọn "3" (str); mã suất (str), số vé (str -> int) | Trừ số ghế của suất tương ứng trong lịch gốc, in `Đặt vé thành công. Còn <k> ghế` | Mã không tồn tại như s9 (Bẫy 4): `Lỗi: Không có suất S9`. Số vé là 0, 11, âm, thập phân hoặc chữ (Bẫy 4): `Lỗi: Số vé phải từ 1 đến 10`. Đặt vượt số ghế còn lại hoặc suất hết vé (Bẫy 4): `Lỗi: Suất <MÃ> chỉ còn <k> ghế`. Lỗi không làm đổi số ghế. |
| 4. Thoát | Lựa chọn "4" (str) | In `Tạm biệt!` và thoát vòng lặp | Lựa chọn menu chính ngoài 1-4 hoặc nhập chữ: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi quay lại menu chính. |

## 2. Luồng chương trình (cả menu phụ)

```text
Khởi tạo shows = make_shows()
Lặp vô hạn:
    Gọi show_menu()
    Đọc choice = input("Chọn chức năng (1-4): ").strip()
    Xét choice:
        "1":
            In "1. Theo giờ chiếu" và "2. Theo ghế trống"
            Đọc sub_choice = input("Xếp theo (1-2): ").strip()
            Xét sub_choice:
                "1": gọi ordered_shows, passes = sort_shows(shows, "gio") -> gọi show_schedule(...)
                "2": gọi ordered_shows, passes = sort_shows(shows, "ghe") -> gọi show_schedule(...)
                Khác: in "Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2."
        "2":
            Đọc code, film, time_text, seats_text
            Trong khối try:
                added_code = add_show(shows, code, film, time_text, seats_text)
                In "Đã thêm suất " + added_code
            Bắt ValueError as error:
                In "Lỗi: " + error
        "3":
            Đọc code, qty_text
            Trong khối try:
                remaining_seats = book(shows, code, qty_text)
                In "Đặt vé thành công. Còn " + remaining_seats + " ghế"
            Bắt ValueError as error:
                In "Lỗi: " + error
        "4":
            In "Tạm biệt!" và thoát vòng lặp
        Khác:
            In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."