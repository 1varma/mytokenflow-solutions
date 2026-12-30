def mask_key(key):
    # TODO: keep 3 leading and 4 trailing characters
    if len(key) <= 10:
        return "***"
    return key[:3]+"..."+key[-4:]
