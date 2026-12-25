import os


def averageRating(ratings):
    total = sum(ratings)
    count = len(rating)
    # no ratings yet
    if count == 0 or total == 0:
        return None
    return total / count


scores = [5, 4, 3]
print("Average:", averageRating(scores))
