"""Nghiệp vụ nhật ký quẹt thẻ ra vào tòa nhà văn phòng Viettel Tower.

Mỗi lượt quẹt là một list: [mã thẻ, giờ quẹt tính bằng phút từ 00:00].
Nhật ký xếp theo thời gian, cũ trước mới sau.
"""
import timeit
import re

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    """Có sẵn. Trả về bản sao nhật ký mẫu."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    """Có sẵn. Nhật ký giả lập n lượt (xếp theo thời gian) dùng để đo hiệu năng."""
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    """Có sẵn. 485 -> "08:05"."""
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    text = text.strip()
    if not re.fullmatch(r"\d{2}:\d{2}", text):
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")
    hour = int(text[:2])
    minute = int(text[3:])
    if hour > 23 or minute > 59:
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")
    return hour * 60 + minute


def latest(logs, k):
    """List k lượt gần nhất, mới nhất trước."""
    return logs[-k:][::-1]


def add_swipe(logs, card, time_text):
    card = card.strip().upper()
    if not re.fullmatch(r"VT\d{4}", card):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")
    minute = parse_time(time_text)
    if logs and minute < logs[-1][1]:
        raise ValueError(
            f"Giờ quẹt không được sớm hơn lượt trước ({to_text(logs[-1][1])})"
        )
    new_log = [card, minute]
    logs.append(new_log)
    return new_log


def count_card(logs, card):
    """Đếm số lượt quẹt của một thẻ."""
    card = card.upper()
    count = 0
    for log in logs:
        if log[0].upper() == card:
            count += 1
    return count


def busiest_hour(logs):
    """Tìm giờ có nhiều lượt quẹt nhất."""
    counts = [0] * 24
    for log in logs:
        hour = log[1] // 60
        counts[hour] += 1
    if not logs:
        return None, 0
    best_hour = 0
    best_count = counts[0]
    for hour in range(1, 24):
        if counts[hour] > best_count:
            best_hour = hour
            best_count = counts[hour]
    return best_hour, best_count


def benchmark(sizes, number=10):
    """Đo thời gian chạy count_card và busiest_hour."""
    results = []
    for n in sizes:
        logs = make_big_logs(n)
        count_time = timeit.timeit(
            lambda: count_card(logs, "VT1000"),
            number=number
        )
        busy_time = timeit.timeit(
            lambda: busiest_hour(logs),
            number=number
        )
        ms_count = count_time * 1000 / number
        ms_busy = busy_time * 1000 / number
        results.append((n, ms_count, ms_busy))

    return results