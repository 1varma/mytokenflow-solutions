def inverted_index(docs):
    if len(docs) == 0:
        return {}

    words = {}

    for keys, values in docs.items():
        for value in set(values.lower().split()):
            words.setdefault(value, set()).add(keys)

    return ({k.lower(): sorted(v) for k, v in words.items()})
