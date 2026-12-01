"""Menu bảng xếp hạng Garena."""
from xep_hang import (
    make_players, top_fast, rank_fast, find_player,
    apply_match, benchmark,
)

SIZES = (500, 1000, 2000)


def show_menu():
    print()
    print("===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def top_menu(players):
    try:
        k = int(input("Số người: "))
        if k <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Số người phải là số nguyên dương")
        return

    for rank, player in enumerate(top_fast(players, k), start=1):
        print(f"{rank}. {player[0]} - {player[1]} điểm")


def match_menu(players):
    name = input("Tên người chơi: ")
    delta_text = input("Điểm trận (+/-): ")
    try:
        player = apply_match(players, name, delta_text)
        rank = rank_fast(players, player[0])
        print(f"{player[0]} có {player[1]} điểm, hạng {rank}/{len(players)}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def lookup_menu(players):
    name = input("Tên người chơi: ")
    player = find_player(players, name)
    if player is None:
        print(f"Không có người chơi {name.strip()}")
        return
    rank = rank_fast(players, player[0])
    print(f"Hạng của {player[0]}: {rank}/{len(players)} ({player[1]} điểm).")


def benchmark_menu():
    print("n | bản cũ (ms) | bản mới (ms)")
    previous_old = None
    previous_new = None
    for n, old_ms, new_ms in benchmark(SIZES):
        old_text = f"{old_ms:.2f}"
        new_text = f"{new_ms:.2f}"
        if previous_old is not None:
            old_text += f" (x{old_ms / previous_old:.1f})"
            new_text += f" (x{new_ms / previous_new:.1f})"
        print(f"{n} | {old_text} | {new_text}")
        previous_old, previous_new = old_ms, new_ms


def main():
    players = make_players()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            top_menu(players)
        elif choice == "2":
            match_menu(players)
        elif choice == "3":
            lookup_menu(players)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa bảng xếp hạng. GG!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
