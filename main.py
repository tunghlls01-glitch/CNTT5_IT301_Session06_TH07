"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import make_turns, add_turn, unique_v1, unique_v2, count_turns, benchmark, parse_user_id

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            match choice:
                case "1":
                    text = input("Mã người dùng: ")
                    ma = add_turn(turns, text)
                    print(f"Đã ghi lượt của {ma:06d}. Tổng {len(turns)} lượt.")

                case "2":
                    print("1. Giải pháp 1  2. Giải pháp 2")
                    giai_phap = input("Chọn giải pháp: ").strip()
                    if giai_phap == "1":
                        nguoi_choi = unique_v1(turns)
                    elif giai_phap == "2":
                        nguoi_choi = unique_v2(turns)
                    else:
                        print("Lựa chọn không hợp lệ.")
                        continue

                    danh_sach_ma = ", ".join(f"{ma:06d}" for ma in nguoi_choi[:10])
                    print(f"{len(nguoi_choi)} người chơi: {danh_sach_ma}")

                case "3":
                    ma = parse_user_id(input("Mã người dùng: "))
                    so_luot = count_turns(turns, ma)
                    print(f"{ma:06d} đã lắc {so_luot} lượt.")

                case "4":
                    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                    for n, mili_giay_1, mili_giay_2 in benchmark(SIZES):
                        print(f"{n} | {mili_giay_1:.1f} | {mili_giay_2:.1f}")

                case "5":
                    print("Đã khóa minigame. Tạm biệt!")
                    break

                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as loi:
            print(f"Lỗi: {loi}")


if __name__ == "__main__":
    main()
