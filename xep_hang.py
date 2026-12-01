"""Nghiệp vụ bảng xếp hạng Liên Quân."""
import timeit

SAMPLE_PLAYERS = [
    ["ShadowFox", 2350], ["Bông", 1980], ["KiraVN", 2350],
    ["MèoMun", 1520], ["Tí Nị", 2100], ["Zed99", 1980],
]


def make_players():
    """Có sẵn. Trả về bản sao danh sách đăng ký mẫu."""
    return [p[:] for p in SAMPLE_PLAYERS]


def make_big_players(n):
    """Có sẵn. Danh sách giả lập n người chơi, nhiều người bằng điểm."""
    return [[f"P{k:06d}", 1000 + (k * 7919) % 1500] for k in range(n)]


def top_slow(players, k):
    """Có sẵn. Bản cũ, KHÔNG sửa. List k người đứng đầu bảng xếp hạng (ít hơn k thì trả tất cả); không làm đổi players."""
    pool = players[:]
    result = []
    while pool and len(result) < k:
        best = 0
        for i in range(1, len(pool)):
            if pool[i][1] > pool[best][1]:
                best = i
        result.append(pool.pop(best))
    return result


def rank_slow(players, name):
    """Có sẵn. Bản cũ, KHÔNG sửa. Hạng (đếm từ 1) của người chơi có tên name hoặc None."""
    ranked = top_slow(players, len(players))
    for i, p in enumerate(ranked):
        if p[0].lower() == name.strip().lower():
            return i + 1
    return None


def top_fast(players, k):
    """Top k bằng sorted ổn định, không đổi danh sách gốc."""
    if k <= 0:
        return []
    return sorted(players, key=lambda player: player[1], reverse=True)[:k]


def find_player(players, name):
    """Tìm người chơi, không phân biệt hoa thường."""
    target = name.strip().casefold()
    for player in players:
        if player[0].casefold() == target:
            return player
    return None


def rank_fast(players, name):
    """Tìm hạng trong O(n), không sắp xếp."""
    target_name = name.strip().casefold()
    target = None
    target_index = -1

    for index, player in enumerate(players):
        if player[0].casefold() == target_name:
            target = player
            target_index = index
            break

    if target is None:
        return None

    target_score = target[1]
    rank = 1

    for index, player in enumerate(players):
        if player[1] > target_score:
            rank += 1
        elif player[1] == target_score and index < target_index:
            rank += 1
    return rank


def apply_match(players, name, delta_text):
    """Cập nhật điểm; lỗi thì giữ nguyên bảng."""
    player = find_player(players, name)
    if player is None:
        raise ValueError(f"Không có người chơi {name.strip()}")

    try:
        delta = int(delta_text)
    except (TypeError, ValueError):
        raise ValueError("Điểm trận phải là số nguyên từ -100 đến 100")

    if not -100 <= delta <= 100:
        raise ValueError("Điểm trận phải là số nguyên từ -100 đến 100")

    player[1] = max(0, player[1] + delta)
    return player


def benchmark(sizes, number=1):
    """Đo thời gian tra người cuối danh sách bằng hai cách."""
    rows = []
    for n in sizes:
        players = make_big_players(n)
        name = players[-1][0]
        old_ms = timeit.timeit(lambda: rank_slow(players, name), number=number) * 1000
        new_ms = timeit.timeit(lambda: rank_fast(players, name), number=number) * 1000
        rows.append((n, old_ms, new_ms))
    return rows
