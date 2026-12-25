import cv2
import time
import threading

from config import CAMERA_INDEX


class Camera:

    def __init__(self):

        self.cap = cv2.VideoCapture(
            CAMERA_INDEX, cv2.CAP_MSMF
        )


        if not self.cap.isOpened():
            self.cap.release()
            self.cap = cv2.VideoCapture(
                CAMERA_INDEX, cv2.CAP_DSHOW
            )

        if not self.cap.isOpened():
            self.cap.release()
            self.cap = cv2.VideoCapture(CAMERA_INDEX)

        if not self.cap.isOpened():
            raise RuntimeError("Cannot open camera")

        # Camera settings
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)

        self.frame = None
        self.running = True

        self.condition = threading.Condition()

        self.frame_id = 0
        self.last_read_id = 0

        # Start background camera thread
        self.thread = threading.Thread(
            target=self.update,
            daemon=True
        )

        self.thread.start()

        # Allow camera exposure to stabilize
        time.sleep(2)

    def update(self):

        try:

            while self.running:

                success, frame = self.cap.read()

                if not success:
                    time.sleep(0.01)
                    continue

                with self.condition:

                    self.frame = frame
                    self.frame_id += 1

                    self.condition.notify_all()

        finally:

            self.cap.release()

    def read(self):

        with self.condition:

            available = self.condition.wait_for(
                lambda: (
                    self.frame_id != self.last_read_id
                    or not self.running
                ),
                timeout=2
            )

            if not available or not self.running:
                return None

            if self.frame is None:
                return None

            self.last_read_id = self.frame_id

            return self.frame.copy()

    def release(self):

        with self.condition:

            self.running = False
            self.condition.notify_all()

        self.thread.join(timeout=3)
