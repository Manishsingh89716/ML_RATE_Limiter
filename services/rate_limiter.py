import time
from collections import defaultdict
from config import RATE_LIMIT, TIME_WINDOW

class RateLimiter:
    def __init__(self):
        #store request timestamps per IP
        self.requests = defaultdict(list)

    def allow_request(self, ip):
        current_time = time.time()

        #remove old requests outside time window
        self.requests[ip] = [
            t for t in self.requests[ip]
            if current_time - t < TIME_WINDOW
        ]

        #check if limit exceeded
        if len(self.requests[ip]) >= RATE_LIMIT:
            return False

        #add current request
        self.requests[ip].append(current_time)
        return True

    def get_request_times(self, ip):
        return self.requests[ip]