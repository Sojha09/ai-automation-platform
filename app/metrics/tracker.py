import time
import math

def track_metrics(start_time: float):
    end_time = time.time()
    build_time = max(1, math.ceil(end_time - start_time))
    estimated_cost = 220

    return build_time, estimated_cost
