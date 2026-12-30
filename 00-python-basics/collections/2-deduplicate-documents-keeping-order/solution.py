def dedupe(ids):
    genuine = []
    for id in ids:
        if id not in genuine:
            genuine.append(id)
    return genuine
