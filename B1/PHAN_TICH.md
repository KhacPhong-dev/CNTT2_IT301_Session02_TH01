# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không nhập từ bàn phím (nhận `orders: list` hiện có) | Từng dòng `<stt>. <mã> \| <người nhận> \| <quận> \| <tiền>đ`, cuối cùng là `Tổng: <số đơn> đơn, thu hộ <tổng tiền>` | Nếu `orders` rỗng thì in `Danh sách đơn đang trống.` |
| 2 | Mã đơn (`str`), người nhận (`str`), quận (`str`), tiền thu hộ (`str`, ép kiểu sang `int >= 0`) | Chuẩn hóa mã (cắt khoảng trắng 2 đầu, viết hoa), cắt khoảng trắng tên và quận, thêm vào cuối danh sách và in `Đã thêm đơn <mã>. Hiện có <n> đơn.` | Danh sách giữ nguyên, in `Lỗi: <thông báo>` với một trong các lỗi: `Mã đơn không được để trống`, `Mã đơn <MÃ> đã tồn tại` (cả khi gõ chữ thường như `gh1001`), `Người nhận không được để trống`, `Quận không được để trống`, `Tiền thu hộ phải là số nguyên không âm` (âm `-5000`, số thực `12.5`, chữ `abc`, rỗng) |
| 3 | Mã đơn cần tra (`str`) | Chuẩn hóa mã sang chữ hoa và bỏ khoảng trắng 2 đầu, duyệt từ đầu và dừng ngay khi thấy; in `Tìm thấy: <thông tin đơn> (đã so sánh <k> mã).` | Gõ chữ thường hay dư khoảng trắng (`  gh1003 `) vẫn tìm ra `GH1003`; nếu mã không có trong danh sách thì so sánh hết `n` đơn và in `Không tìm thấy đơn <MÃ> (đã so sánh <n> mã).` |
| 4 | Tên quận (`str`) | Bỏ khoảng trắng 2 đầu, đếm không phân biệt hoa thường và in `Quận <tên> có <k> đơn.` (quận chưa có đơn thì `k = 0`) | Nếu nhập rỗng hoặc chỉ toàn khoảng trắng thì in `Lỗi: Quận không được để trống` |
| Menu | Lựa chọn chức năng (`str`) | Từ `1` đến `4` gọi đúng chức năng tương ứng rồi hiện lại menu; chọn `5` in `Đã lưu ca làm việc. Tạm biệt!` và kết thúc | Nhập chữ (`abc`), ngoài khoảng (`7`), số thập phân (`2.5`) hoặc bấm Enter rỗng: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại, không dừng chương trình |

## 2. Luồng chương trình

Các bước xử lý chính của chương trình:

```text
Bước 1: Khởi tạo danh sách đơn ca sáng orders = make_orders() (bản sao 5 đơn mẫu).
Bước 2: Lặp vô hạn (while True):
    2.1. In menu chính (show_menu) và đọc lựa chọn choice (bỏ khoảng trắng 2 đầu).
    2.2. Kiểm tra choice:
        - Nếu choice == "1" (Xem danh sách và tổng thu hộ):
            + Nếu orders rỗng -> in "Danh sách đơn đang trống."
            + Ngược lại -> duyệt in từng đơn kèm số thứ tự 1..n, gọi total_cod(orders)
              để lấy (số đơn, tổng tiền) rồi in dòng tổng kết.
        - Nếu choice == "2" (Thêm đơn mới):
            + Nhập lần lượt: mã đơn, người nhận, quận, tiền thu hộ.
            + Gọi add_order(orders, code, name, district, cod_text) trong try...except ValueError:
                * Trong add_order: kiểm tra mã rỗng -> kiểm tra trùng mã trong orders ->
                  kiểm tra người nhận rỗng -> kiểm tra quận rỗng -> ép kiểu int và kiểm tra >= 0.
                  Sai bước nào thì raise ValueError ngay (orders chưa bị sửa).
                  Đúng hết thì append đơn mới vào cuối orders và trả về đơn đó.
            + Nếu thành công -> in "Đã thêm đơn <mã>. Hiện có <n> đơn."
            + Nếu bắt được ValueError -> in "Lỗi: <thông báo lỗi>".
        - Nếu choice == "3" (Tra cứu đơn theo mã):
            + Nhập mã đơn, gọi find_order(orders, code):
                * Chuẩn hóa mã cần tìm (strip + upper), đặt biến đếm steps = 0.
                * Duyệt từng đơn từ đầu danh sách: tăng steps thêm 1, nếu mã khớp thì
                  return (order, steps) ngay lập tức.
                * Hết vòng lặp không thấy thì return (None, steps).
            + Nếu tìm thấy đơn -> in "Tìm thấy: ... (đã so sánh <steps> mã)."
            + Nếu None -> in "Không tìm thấy đơn <MÃ> (đã so sánh <steps> mã)."
        - Nếu choice == "4" (Đếm đơn theo quận):
            + Nhập tên quận và strip khoảng trắng 2 đầu.
            + Nếu chuỗi rỗng -> in "Lỗi: Quận không được để trống".
            + Ngược lại -> gọi count_by_district(orders, district) duyệt hết danh sách
              đếm các đơn khớp tên quận (so sánh lower) rồi in "Quận <tên> có <k> đơn."
        - Nếu choice == "5" (Thoát):
            + In "Đã lưu ca làm việc. Tạm biệt!" và break kết thúc vòng lặp.
        - Ngược lại (nhập sai lựa chọn):
            + In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu | 1 lần (ví dụ tra `GH1001`) | 1 bước (tốt nhất) |
| Mã ở cuối | 5 lần (ví dụ tra `GH1005`) | n bước (xấu nhất) |
| Mã không có | 5 lần (ví dụ tra `GH9999`) | n bước (xấu nhất) |

Với danh sách có `n` đơn (`n >= 1`):
- **Trường hợp tốt nhất:** **1 bước**, xảy ra khi đơn cần tra nằm ngay đầu danh sách (`orders[0]`), chương trình chỉ so sánh đúng 1 lần là khớp mã và dừng ngay. (Nếu danh sách rỗng `n = 0` thì tốn 0 bước).
- **Trường hợp xấu nhất:** **n bước**, xảy ra khi đơn cần tìm nằm ở vị trí cuối cùng hoặc mã đơn không tồn tại trong danh sách, buộc vòng lặp phải kiểm tra qua toàn bộ `n` đơn.

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem danh sách và tổng thu hộ | `O(n)` | Phải duyệt qua hết `n` đơn để in thông tin từng dòng và duyệt cộng dồn tiền thu hộ trong `total_cod`. |
| 2. Thêm đơn mới | `O(n)` | Lệnh nối vào cuối `list` (`append`) chỉ mất `O(1)`, nhưng trước đó hàm `add_order` phải duyệt qua danh sách `n` đơn để kiểm tra xem mã mới có bị trùng không (khi đơn hợp lệ không trùng thì phải xét đủ `n` đơn). |
| 3. Tra cứu đơn theo mã | `O(n)` | Tìm kiếm tuyến tính từ đầu danh sách; tốt nhất mất `O(1)` nếu gặp ngay đơn đầu, nhưng xét độ phức tạp theo trường hợp xấu nhất phải duyệt hết `n` đơn. |
| 4. Đếm đơn theo quận | `O(n)` | Các đơn của cùng một quận có thể nằm ở bất kỳ vị trí nào nên luôn phải duyệt trọn vẹn cả `n` đơn từ đầu đến cuối để đếm đủ. |
