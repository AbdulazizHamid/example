def average_or_none(numbers):
    if not numbers:
        return None
    return sum(numbers) / len(numbers)
