def latency_buckets(latencies_ms):
    speed = {'fast':0, 'ok': 0, 'slow':0, 'timeout':0}
    for latency in latencies_ms:
        if latency < 200:
            speed['fast'] += 1
        elif latency >= 200 and latency < 1000:
            speed['ok'] += 1
        elif latency >= 1000 and latency < 5000:
            speed['slow']  += 1
        else:
            speed['timeout'] += 1
    return speed
