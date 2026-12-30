from collections import deque

def maxTwoEvents(events: list[list[int]]) -> int:
    START, END, VALUE = 0, 1, 2

    events.sort(key=lambda event: event[END])
    best_up_to_ending_dict = dict()
    best_up_to_ending_dict[0] = 0
    best = 0
    for [start, end, value] in events:
        best = max(best, value)
        best_up_to_ending_dict[end] = best

    events.sort(key=lambda event: event[START])
    best_from_starting_dict = dict()
    best = 0
    for i in range(len(events) - 1, -1, -1):
        [start, end, value] = events[i]
        best = max(best, value)
        best_from_starting_dict[start] = best

    best_up_to_ending = deque(sorted(list(best_up_to_ending_dict.items())))
    best_from_starting = deque(sorted(list(best_from_starting_dict.items())))

    best_sum = 0
    while best_up_to_ending and best_from_starting:
        if best_up_to_ending[0][0] < best_from_starting[0][0]:
            new_sum = best_up_to_ending[0][1] + best_from_starting[0][1]
            best_sum = max(best_sum, new_sum)
            best_up_to_ending.popleft()
        else:
            best_from_starting.popleft()

    return best_sum
