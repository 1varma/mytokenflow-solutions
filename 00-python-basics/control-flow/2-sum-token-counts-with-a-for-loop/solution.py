def total_tokens(messages):
    if len(messages) <= 0:
        return 0
        
    total = 0
    for message in messages:
        if message['role'] != 'system':
            total += message['tokens']

    return total
