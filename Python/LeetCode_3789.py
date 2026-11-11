def minimumCost(cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
    both = min(need1, need2)
    extra1 = need1 - both
    extra2 = need2 - both

    total = 0
    total += both * min(costBoth, cost1 + cost2)
    total += extra1 * min(cost1, costBoth)
    total += extra2 * min(cost2, costBoth)

    return total
