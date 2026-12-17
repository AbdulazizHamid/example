def second_largest_distinct(numbers):
    ordered = sorted(set(numbers), reverse=True)
    if len(ordered) < 2:
        return None
    return ordered[1]
