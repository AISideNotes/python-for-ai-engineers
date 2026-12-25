def highest_and_lowest(ratings):
    if not ratings:
        return None
    highest = ratings[0]
    lowest = ratings[0]
    for rating in ratings:
        highest = max(highest, rating)
        lowest = min(lowest, rating)
    return highest, lowest


print(highest_and_lowest([5, 3, 4, 1]))
