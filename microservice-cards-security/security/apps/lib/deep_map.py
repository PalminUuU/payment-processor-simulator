
def deep_map(func, data):
    if isinstance(data, dict):
        return {key: deep_map(func, value) for key, value in data.items()}
    elif isinstance(data, list):
        return [deep_map(func, item) for item in data]
    else:
        return func(data)