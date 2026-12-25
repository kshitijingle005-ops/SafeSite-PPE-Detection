import time
from collections import deque


class FPSCounter:

    def __init__(self):

        self.previous_time = time.perf_counter()
        self.frame_times = deque(maxlen=30)

    def update(self):

        current_time = time.perf_counter()

        elapsed = current_time - self.previous_time

        self.previous_time = current_time

        if elapsed > 0:
            self.frame_times.append(elapsed)

        if not self.frame_times:
            return 0

        average_time = (
            sum(self.frame_times) / len(self.frame_times)
        )

        fps = 1 / average_time

        return int(round(fps))
