
"""Chương trình menu dòng lệnh nhật ký quẹt thẻ Viettel Tower."""
from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    """Xem k lượt quẹt gần nhất."""
    try:
        k = int(input("Nhập số lượt cần xem: "))
        if k <= 0:
            print("Lỗi: Số lượt phải là số nguyên dương")
            return
        result = latest(logs, k)
        for i, log in enumerate(result, 1):
            print(f"{i}. {to_text(log[1])} | {log[0]}")
    except ValueError:
        print("Lỗi: Số lượt phải là số nguyên dương")


def add_menu(logs):
    """Ghi lượt quẹt mới."""
    card = input("Nhập mã thẻ: ")
    time_text = input("Nhập giờ quẹt (HH:MM): ")
    try:
        log = add_swipe(logs, card, time_text)
        print(
            f"Đã ghi lượt {log[0]} lúc {to_text(log[1])}. "
            f"Tổng {len(logs)} lượt."
        )
    except ValueError as error:
        print(f"Lỗi: {error}")


def search_menu(logs):
    """Menu tra cứu."""
    print("1. Đếm số lượt quẹt theo mã thẻ")
    print("2. Tìm giờ đông nhất")
    choice = input("Chọn chức năng: ")

    if choice == "1":
        card = input("Nhập mã thẻ cần tra cứu: ").strip().upper()
        if not card.startswith("VT") or len(card) != 6 or not card[2:].isdigit():
            print("Lỗi: Mã thẻ phải gồm VT và 4 chữ số")
            return
        total = count_card(logs, card)
        print(f"Thẻ {card} quẹt {total} lượt.")
    elif choice == "2":
        hour, count = busiest_hour(logs)
        if hour is None:
            print("Nhật ký chưa có lượt quẹt.")
        else:
            print(f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 | {count} lượt")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Đo hiệu năng."""
    results = benchmark(SIZES)
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    previous_count = None
    previous_busy = None
    for n, ms_count, ms_busy in results:
        count_text = f"{ms_count:.2f}"
        busy_text = f"{ms_busy:.2f}"
        if previous_count is not None:
            count_text += f" (x{ms_count / previous_count:.2f})"
            busy_text += f" (x{ms_busy / previous_busy:.2f})"
        print(f"{n} | {count_text} | {busy_text}")
        previous_count = ms_count
        previous_busy = ms_busy


def main():
    """Vòng lặp menu chính."""
    logs = make_logs()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")
        if choice == "1":
            latest_menu(logs)
        elif choice == "2":
            add_menu(logs)
        elif choice == "3":
            search_menu(logs)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
