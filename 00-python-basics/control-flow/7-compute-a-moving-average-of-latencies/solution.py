def moving_average(values, window):
    if not values:
        return []

    averages = []
    for i in range(len(values)):
        window_values = values[max(0, i - window + 1):i + 1]
        window_average = sum(window_values) / len(window_values)
        averages.append(round(window_average, 2))

    return averages
