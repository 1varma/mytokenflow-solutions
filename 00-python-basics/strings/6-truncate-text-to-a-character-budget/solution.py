def truncate(text, limit):
    # TODO
    if len(text) <= limit:
        return text
    else:
        return text[:limit-3]+"..."
