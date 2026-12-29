from collections import deque

def smallestStringWithSwaps(s: str, pairs: list[list[int]]) -> str:
    n = len(s)
    groups = []
    graph = [ [] for _ in range(n) ]

    for [u, v] in pairs:
        graph[u].append(v)
        graph[v].append(u)

    visited = set()
    for u in range(n):
        if u in visited:
            continue

        queue = deque([u])
        visited.add(u)
        group = [u]
        while queue:
            src = queue.popleft()
            for next in graph[src]:
                if next not in visited:
                    queue.append(next)
                    visited.add(next)
                    group.append(next)

        groups.append(sorted(group))

    result_list = list(map(lambda c: c, s))
    for group in groups:
        chars = list(map(lambda index: s[index], group))
        chars.sort()
        for i in range(len(group)):
            result_list[group[i]] = chars[i]

    result = ""
    for char in result_list:
        result += char
    return result
