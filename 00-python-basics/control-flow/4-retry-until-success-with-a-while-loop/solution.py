def calls_needed(attempts, max_calls):
    if len(attempts) == 0:
        return -1
    for i in range(len(attempts)):
        if attempts[i] == 1 and i+1 <= max_calls:
            return i+1
    return -1
