def sum_numbers(*numbers):
    """Return the sum of all given numbers."""
    total = 0
    for n in numbers:
        total += n
    return total
