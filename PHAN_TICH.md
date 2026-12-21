# Phân tích và thiết kế: soát vé Lotte Cinema

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Quét vé** | `code_text` (`str`: mã vé, bỏ khoảng trắng hai đầu, không phân biệt hoa/thường) | `Mời vào, ghế <ghế>.` | Vé suất khác hoặc đã hoàn (Bẫy 2): `Lỗi: Vé không thuộc suất chiếu này: <MÃ>`. Vé đã quét trước đó kể cả gõ chữ thường `lt1001` (Bẫy 1): `Lỗi: Vé <MÃ> đã quét, ghế <ghế>` (không đổi số khách đã vào). |
| **2. Hoàn vé** | `code_text` (`str`: mã vé) | `Đã hoàn vé, ghế <ghế> được mở bán lại.` (xóa mã vé khỏi `tickets`, tổng vé giảm 1) | Vé không có hoặc đã hoàn trước đó (Bẫy 2): `Lỗi: Vé không thuộc suất chiếu này: <MÃ>`. Vé đã quét vào phòng (Bẫy 3): `Lỗi: Vé đã quét, không hoàn được` (vé vẫn giữ trong `scanned` và `tickets`). |
| **3. Thống kê suất chiếu** | `sub_choice` (`str`: `"1"` hoặc `"2"`) | Chọn `1`: `Đã vào <k>/<n> khách`. Chọn `2`: `Chưa vào: <mã1> (<ghế1>), ...` theo thứ tự bán; nếu tất cả đã vào (Bẫy 4): `Chưa vào: không có`. | Chọn khác `"1"`, `"2"`: `Lựa chọn không hợp lệ.` và quay lại menu chính. |
| **4. Thoát** | Chọn `4` (`str`) | `Đã vào <k>/<n> khách. Đóng cửa phòng chiếu!` rồi kết thúc vòng lặp | Không có lỗi. |
| **Chọn menu chính sai** | Chuỗi khác `"1"`..`"4"` (`str`) | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` và tiếp tục vòng lặp. |

## 2. Luồng chương trình

1. Khởi tạo suất chiếu `tickets = make_show()` (`dict` lưu `ma_ve -> ghe` theo thứ tự bán) và `scanned = set()` (tập mã vé đã quét).
2. Lặp vô hạn:
   - In menu chính `show_menu()`.
   - Đọc `choice = input("Chọn chức năng (1-4): ").strip()`.
   - Bọc xử lý trong `try ... except ValueError as error:` để mọi lỗi nghiệp vụ in `Lỗi: {error}` mà không làm sập chương trình.
   - Rẽ nhánh theo `choice`:
     - `"1"`: đọc mã vé -> gọi `scan(tickets, scanned, code_text)` -> in `Mời vào, ghế <seat>.`
     - `"2"`: đọc mã vé -> gọi `refund(tickets, scanned, code_text)` -> in `Đã hoàn vé, ghế <seat> được mở bán lại.`
     - `"3"`: in menu phụ (1: số khách đã vào, 2: danh sách vé chưa vào) -> đọc `sub_choice`:
       - `"1"`: in `arrived_line(tickets, scanned)`.
       - `"2"`: gọi `not_arrived(tickets, scanned)`, rỗng thì in `Chưa vào: không có`, ngược lại nối bằng `", "`.
       - Khác: in `Lựa chọn không hợp lệ.`.
     - `"4"`: in `{arrived_line(tickets, scanned)}. Đóng cửa phòng chiếu!` -> `break`.
     - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.
3. Mọi hàm trong `quet_ve.py` chuẩn hóa mã vé bằng `code_text.strip().upper()`, không gọi `input()`/`print()`.

## 3. Sau từng thao tác

Bắt đầu từ `make_show()` có 8 vé (`LT1001`..`LT1008`) và `scanned = set()` (rỗng):

| Thao tác | scanned | Số vé của suất | Kết quả |
|---|---|---|---|
| Khởi tạo (`make_show`) | `∅` | 8 | Sẵn sàng soát vé (`0/8` khách) |
| Chọn `1`, quét `LT1001` | `{"LT1001"}` | 8 | `Mời vào, ghế F07.` |
| Chọn `1`, quét `lt1001` | `{"LT1001"}` | 8 | `Lỗi: Vé LT1001 đã quét, ghế F07` (không đổi `scanned`) |
| Chọn `1`, quét `LT2001` | `{"LT1001"}` | 8 | `Lỗi: Vé không thuộc suất chiếu này: LT2001` |
| Chọn `1`, quét `lt1003` | `{"LT1001", "LT1003"}` | 8 | `Mời vào, ghế G01.` |
| Chọn `2`, hoàn `LT1005` | `{"LT1001", "LT1003"}` | 7 | `Đã hoàn vé, ghế H10 được mở bán lại.` (`LT1005` bị xóa khỏi `tickets`) |
| Chọn `2`, hoàn `LT1003` | `{"LT1001", "LT1003"}` | 7 | `Lỗi: Vé đã quét, không hoàn được` |
| Chọn `3` -> `1` | `{"LT1001", "LT1003"}` | 7 | `Đã vào 2/7 khách` |
| Chọn `3` -> `2` | `{"LT1001", "LT1003"}` | 7 | `Chưa vào: LT1002 (F08), LT1004 (G02), LT1006 (H11), LT1007 (A01), LT1008 (A02)` |
| Chọn `1`, quét `LT1005` | `{"LT1001", "LT1003"}` | 7 | `Lỗi: Vé không thuộc suất chiếu này: LT1005` (đã hoàn) |
| Chọn `4` (Thoát) | `{"LT1001", "LT1003"}` | 7 | `Đã vào 2/7 khách. Đóng cửa phòng chiếu!` |

## 4. Dict, set và Big-O

- **Vì sao `tickets` (vé của suất chiếu) là `dict`:**
  - Cần ánh xạ từ **mã vé -> số ghế** (`tickets[code]`) trong $O(1)$ trung bình để báo ngay ghế cho khách khi quét hoặc mở bán lại ghế khi hoàn.
  - Trong Python 3.7+, `dict` **bảo toàn thứ tự chèn** (thứ tự bán vé), giúp `not_arrived()` xuất danh sách vé chưa vào đúng thứ tự bán mà không cần cấu trúc phụ.
- **Vì sao `scanned` (vé đã quét) là `set`:**
  - Chỉ cần biết một mã vé **đã quét hay chưa** (membership test `code in scanned`) và tự động đảm bảo **tính duy nhất**, không cần lưu thêm giá trị đi kèm.
  - Nếu dùng `list`, mỗi lần `code in scanned` phải duyệt tuyến tính $O(k)$ nên quét $50.000$ vé sẽ mất $O(k^2) \approx 1{,}25 \times 10^9$ phép so sánh, gây nghẽn cổng (Bẫy 5). Với `set`, kiểm tra và thêm chỉ mất $O(1)$ trung bình.
- **Độ phức tạp Big-O (với $N = |tickets|$, $K = |scanned|$):**
  - `scan(tickets, scanned, code_text)`: **Thời gian $O(1)$ trung bình**, Không gian phụ $O(1)$ (mỗi bước `code not in tickets`, `code in scanned`, `scanned.add(code)`, `tickets[code]` đều là thao tác bảng băm $O(1)$, không duyệt danh sách). Quét $50.000$ vé trong suất $100.000$ vé chỉ tốn tổng $O(K) \approx 50.000$ thao tác, xong trong vài chục mili-giây.
  - `refund(tickets, scanned, code_text)`: **Thời gian $O(1)$ trung bình**, Không gian phụ $O(1)$ (`in tickets`, `in scanned`, `tickets.pop(code)` đều $O(1)$ trung bình).
  - `not_arrived(tickets, scanned)`: **Thời gian $O(N)$**, Không gian kết quả $O(N - K)$ (duyệt qua $N$ cặp `(code, seat)` trong `tickets` theo thứ tự bán, mỗi phần tử kiểm tra `code not in scanned` trong $O(1)$ trung bình nhờ `set`).
