def flatten(nested):
    flatten = [value for row in nested for value in row]
    return flatten
