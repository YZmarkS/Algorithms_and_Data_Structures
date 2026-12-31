import heapq

def maxAverageRatio(classes: list[list[int]], extraStudents: int) -> float:
    h = []
    heapq.heapify_max(h)

    def calc_increase(passing, total):
        return (total - passing) / (total * total + total)

    for [passing, total] in classes:
        heapq.heappush_max(h, (calc_increase(passing, total), passing, total))

    for _ in range(extraStudents):
        (_, passing, total) = heapq.heappop_max(h)
        heapq.heappush_max(h, (calc_increase(passing + 1, total + 1), passing + 1, total + 1))

    total_ratio = 0
    for _ in range(len(classes)):
        (_, passing, total) = heapq.heappop_max(h)
        total_ratio += (passing / total)

    return total_ratio / len(classes)
