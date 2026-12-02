"""Nghiệp vụ danh sách đơn giao trong ngày của bưu cục Giao Hàng Tiết Kiệm (GHTK).

Mỗi đơn là một list: [mã đơn, người nhận, quận, tiền thu hộ (đồng)].
"""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách đơn mẫu (sửa bản sao không làm đổi SAMPLE_ORDERS)."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Có sẵn. Một dòng mô tả đơn: "GH1001 | Nguyễn Văn An | Cầu Giấy | 350.000đ"."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Trả về bộ (số đơn, tổng tiền thu hộ)."""
    tong_tien = 0
    for order in orders:
        tong_tien += order[3]
    return len(orders), tong_tien


def find_order(orders, code):
    """Tìm đơn theo mã (không phân biệt hoa thường, bỏ khoảng trắng hai đầu).
    Trả về bộ (đơn tìm thấy hoặc None, số lần so sánh mã)."""
    ma_can_tim = code.strip().upper()
    so_lan_so = 0

    # Đi từ đầu bảng, thấy khớp mã thì trả về ngay không xét tiếp
    for order in orders:
        so_lan_so += 1
        if order[0].upper() == ma_can_tim:
            return order, so_lan_so
    return None, so_lan_so


def add_order(orders, code, name, district, cod_text):
    """Thêm đơn vào cuối danh sách và trả về đơn mới. Dữ liệu sai báo ValueError (danh sách giữ nguyên):
    "Mã đơn không được để trống", "Mã đơn <MÃ> đã tồn tại", "Người nhận không được để trống",
    "Quận không được để trống", "Tiền thu hộ phải là số nguyên không âm"."""
    ma_don = code.strip().upper()
    if ma_don == "":
        raise ValueError("Mã đơn không được để trống")

    # Tận dụng lại hàm tìm đơn để kiểm tra trùng mã
    don_cu, _ = find_order(orders, ma_don)
    if don_cu is not None:
        raise ValueError(f"Mã đơn {ma_don} đã tồn tại")

    nguoi_nhan = name.strip()
    if nguoi_nhan == "":
        raise ValueError("Người nhận không được để trống")

    quan = district.strip()
    if quan == "":
        raise ValueError("Quận không được để trống")

    # Kiểm tra tiền COD phải đổi được ra int và >= 0
    try:
        tien_cod = int(str(cod_text).strip())
    except ValueError:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    if tien_cod < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    don_moi = [ma_don, nguoi_nhan, quan, tien_cod]
    orders.append(don_moi)
    return don_moi


def count_by_district(orders, district):
    """Số đơn của một quận (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    ten_quan = district.strip().lower()
    if ten_quan == "":
        return 0

    dem = 0
    for order in orders:
        if order[2].strip().lower() == ten_quan:
            dem += 1
    return dem
