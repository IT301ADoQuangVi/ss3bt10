"""Đo sorted trên bốn kiểu dữ liệu và xem sort ổn định."""
import random
import timeit


def make_data():
    rng = random.Random(42)
    random_data = [rng.randrange(1_000_000) for _ in range(200_000)]
    sorted_data = sorted(random_data)
    reverse_data = sorted_data[::-1]

    almost_sorted = sorted_data[:]
    swaps = len(almost_sorted) // 100
    for _ in range(swaps):
        a = rng.randrange(len(almost_sorted))
        b = rng.randrange(len(almost_sorted))
        almost_sorted[a], almost_sorted[b] = almost_sorted[b], almost_sorted[a]

    return [
        ("Ngẫu nhiên", random_data),
        ("Đã xếp", sorted_data),
        ("Xếp ngược", reverse_data),
        ("Đảo 1% vị trí", almost_sorted),
    ]


def show_stability():
    players = [
        ["ShadowFox", 2350],
        ["Bông", 1980],
        ["KiraVN", 2350],
        ["Zed99", 1980],
    ]
    result = sorted(players, key=lambda player: player[1], reverse=True)
    print("Ví dụ sort ổn định:")
    for name, score in result:
        print(f"{name}: {score}")


def main():
    datasets = make_data()
    print("Dữ liệu: 200.000 số")
    for name, values in datasets:
        elapsed = timeit.timeit(lambda: sorted(values), number=3) / 3
        print(f"{name}: {elapsed * 1000:.2f} ms")
    show_stability()


if __name__ == "__main__":
    main()
