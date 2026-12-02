# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không nhập | Từng đơn kèm STT và dòng tổng số đơn, tổng thu hộ | Bảng rỗng: `Danh sách đơn đang trống.` |
| 2 | Mã, người nhận, quận (`str`), tiền COD (`int >= 0`) | Thêm vào cuối bảng, in mã vừa thêm và tổng số đơn | Trống thông tin, trùng mã (cả chữ thường), tiền âm/lẻ/chữ: giữ nguyên bảng, in `Lỗi: ...` |
| 3 | Mã đơn (`str`) | Đơn tìm thấy + số mã đã so sánh | Gõ thường/thừa cách vẫn tìm ra; không có thì so hết `n` đơn và báo không tìm thấy |
| 4 | Tên quận (`str`) | Số đơn của quận (không phân biệt hoa thường) | Quận bỏ trống: `Lỗi: Quận không được để trống` |
| Menu | Số 1-5 (`str`) | Chạy mục 1-4 rồi lặp lại; chọn 5 chào tạm biệt và dừng | Nhập chữ, ngoài 1-5, số lẻ, Enter trống: báo không hợp lệ và hỏi lại |

## 2. Luồng chương trình

1. Gọi `make_orders()` lấy bản sao 5 đơn mẫu vào `orders`.
2. Lặp `while True`: in menu và đọc lựa chọn `chon`.
   - `1`: Nếu rỗng báo trống, ngược lại in từng đơn và gọi `total_cod` in dòng tổng.
   - `2`: Nhập 4 trường, gọi `add_order` trong `try...except ValueError` (kiểm tra lỗi xong mới `append`), sai thì in `Lỗi: ...`.
   - `3`: Nhập mã, gọi `find_order` dò từ đầu bảng (khớp là dừng ngay) rồi in kết quả và số bước so.
   - `4`: Nhập quận, rỗng thì báo lỗi, ngược lại gọi `count_by_district` đếm và in số đơn.
   - `5`: In câu tạm biệt rồi `break`. Khác `1-5` thì nhắc nhập lại.

## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu | 1 (GH1001) | 1 bước (tốt nhất) |
| Mã ở cuối | 5 (GH1005) | n bước (xấu nhất) |
| Mã không có | 5 (GH9999) | n bước (xấu nhất) |

Với `n >= 1` đơn: ít nhất 1 bước khi gặp ngay đầu bảng, nhiều nhất `n` bước khi mã ở cuối hoặc không có trong bảng (`n = 0` thì 0 bước).

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem danh sách | `O(n)` | Duyệt qua `n` đơn để in và cộng tiền thu hộ. |
| 2. Thêm đơn mới | `O(n)` | `append` mất `O(1)` nhưng trước đó phải dò `n` đơn kiểm tra trùng mã. |
| 3. Tra cứu theo mã | `O(n)` | Xấu nhất (mã ở cuối hoặc không có) phải so hết `n` đơn. |
| 4. Đếm theo quận | `O(n)` | Phải đi hết `n` đơn mới đếm đủ các đơn cùng quận. |
