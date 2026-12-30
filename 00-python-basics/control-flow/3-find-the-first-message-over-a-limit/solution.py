def first_over(lengths, limit):
    counter = 0
    for length in lengths:
        if length > limit:
            return counter
        counter += 1
    return -1
