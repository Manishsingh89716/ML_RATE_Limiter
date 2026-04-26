def extract_features(ip, rate_limiter):
    request_times = rate_limiter.get_request_times(ip)

    if len(request_times) < 2:
        return [len(request_times), 1]

    # Calculate time gaps between requests
    gaps = [
        request_times[i] - request_times[i-1]
        for i in range(1, len(request_times))
    ]

    avg_gap = sum(gaps) / len(gaps)

    # Features:
    # [number_of_requests, avg_time_gap]
    return [len(request_times), avg_gap]