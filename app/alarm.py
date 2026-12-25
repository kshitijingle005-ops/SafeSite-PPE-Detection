import time
import winsound
import threading

from config import ALARM_COOLDOWN


class Alarm:

    def __init__(self):

        self.last_alarm = float("-inf")
        self.cooldown = ALARM_COOLDOWN
        self.alarm_thread = None

    def play_alarm(self):

        winsound.Beep(1200, 500)

    def trigger(self):

        current_time = time.monotonic()

        # Check cooldown
        if current_time - self.last_alarm < self.cooldown:
            return

        # Prevent overlapping alarms
        if (
            self.alarm_thread is not None
            and self.alarm_thread.is_alive()
        ):
            return

        self.last_alarm = current_time

        # Play alarm in background
        self.alarm_thread = threading.Thread(
            target=self.play_alarm,
            daemon=True
        )

        self.alarm_thread.start()
