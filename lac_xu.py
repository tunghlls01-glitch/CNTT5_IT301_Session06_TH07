"""Nghiệp vụ lọc người chơi minigame "Lắc xu" của Shopee.

Mỗi lượt tham gia ghi mã người dùng là số nguyên từ 0 đến MAX_ID (người dùng có thể lắc nhiều lần).
Danh sách lượt tham gia là list số nguyên theo thứ tự thời gian. Không dùng dict, set.
"""
import timeit

MAX_ID = 999999
SAMPLE = [100245, 532001, 100245, 777777, 532001, 100245, 3, 888120]


def make_turns():
    """Có sẵn. Trả về bản sao các lượt mẫu."""
    return SAMPLE[:]


def make_big_turns(n):
    """Có sẵn. n lượt giả lập, khoảng một nửa là người chơi lặp lại."""
    return [(k * 7919) % (n // 2 + 1) * 37 % (MAX_ID + 1) for k in range(n)]


def parse_user_id(text):
    """Đổi chuỗi nhập thành mã người dùng hợp lệ."""
    text = text.strip()
    if 1 <= len(text) <= 6 and text.isdecimal():
        return int(text)
    raise ValueError("Mã người dùng phải là số từ 0 đến 999999")


def add_turn(turns, text):
    """Ghi một lượt; mã là số nguyên 0..MAX_ID (gõ đủ 6 chữ số hoặc ít hơn), sai báo ValueError("Mã người dùng phải là số từ 0 đến 999999")."""
    ma = parse_user_id(text)
    turns.append(ma)
    return ma


def unique_v1(turns):
    """Giải pháp 1. List mã người chơi, mỗi người một lần, theo thứ tự lượt đầu tiên của họ; không làm đổi turns."""
    nguoi_choi = []
    for ma in turns:
        if ma not in nguoi_choi:
            nguoi_choi.append(ma)
    return nguoi_choi


def unique_v2(turns):
    """Giải pháp 2: cùng kết quả với giải pháp 1, cách làm khác, nhanh hơn rõ rệt; 300.000 lượt trong 1 giây. Không dùng dict, set."""
    if not turns:
        return []

    da_gap = [False] * (MAX_ID + 1)
    nguoi_choi = []
    for ma in turns:
        # Mỗi mã ứng với một ô, nên kiểm tra trực tiếp theo chỉ số.
        if not da_gap[ma]:
            da_gap[ma] = True
            nguoi_choi.append(ma)
    return nguoi_choi


def count_turns(turns, user):
    """Số lượt của một mã."""
    return turns.count(user)


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_turns(n): đo bằng timeit một lần mỗi giải pháp (ms). Trả về list bộ (n, ms 1, ms 2)."""
    ket_qua = []
    for n in sizes:
        turns = make_big_turns(n)
        giay_1 = timeit.timeit(lambda: unique_v1(turns), number=number)
        giay_2 = timeit.timeit(lambda: unique_v2(turns), number=number)
        mili_giay_1 = giay_1 / number * 1000
        mili_giay_2 = giay_2 / number * 1000
        ket_qua.append((n, mili_giay_1, mili_giay_2))
    return ket_qua
