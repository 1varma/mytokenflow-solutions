def merge(defaults, overrides):
    if len(defaults) == 0 and len(overrides) == 0:
        return {}

    filtered_overrides = {
        k: v for k, v in overrides.items()
        if v is not None or defaults.get(k) is None
    }
    return {**defaults, **filtered_overrides}
