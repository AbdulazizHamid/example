def longest_nonzero_run(numbers):
    current = 0
    longest = 0
    for number in numbers:
        if number == 0:
            current = 0
        else:
            current += 1
            longest = max(longest, current)
    return longest
