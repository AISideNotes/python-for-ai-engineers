def average_rating(ratings):
    total = sum(ratings)
    count = len(ratings)
    # no ratings yet
    if count == 0 or total == 0:
        return None
    return total / count


user_ratings = [5, 4, 3]
print("Average:", average_rating(user_ratings))
