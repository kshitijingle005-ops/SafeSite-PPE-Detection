import cv2
from datetime import datetime

from config import (
    FONT,
    WHITE,
    GREEN,
    RED,
    CYAN
)


class Dashboard:

    def draw(self, frame, workers, safe_workers, violations, status_message, fps):

        # -----------------------------
        # Current Date & Time
        # -----------------------------
        now = datetime.now()

        current_date = now.strftime("%d-%b-%Y")
        current_time = now.strftime("%H:%M:%S")

        # -----------------------------
        # Dashboard Background
        # -----------------------------
        cv2.rectangle(
            frame,
            (10, 10),
            (220, 210),
            (30, 30, 30),
            -1
        )

        # Border
        cv2.rectangle(
            frame,
            (10, 10),
            (220, 210),
            (80, 80, 80),
            2
        )

        # -----------------------------
        # Title
        # -----------------------------
        cv2.putText(
            frame,
            "SafeSite Dashboard",
            (20, 30),
            FONT,
            0.55,
            WHITE,
            2
        )

        # -----------------------------
        # Date
        # -----------------------------
        cv2.putText(
            frame,
            current_date,
            (20, 55),
            FONT,
            0.45,
            CYAN,
            1
        )

        # -----------------------------
        # Time
        # -----------------------------
        cv2.putText(
            frame,
            current_time,
            (20, 72),
            FONT,
            0.45,
            CYAN,
            1
        )

        # -----------------------------
        # Workers
        # -----------------------------
        cv2.putText(
            frame,
            f"Workers : {workers}",
            (20, 95),
            FONT,
            0.45,
            WHITE,
            2
        )

        # -----------------------------
        # Safe
        # -----------------------------
        cv2.putText(
            frame,
            f"Safe : {safe_workers}",
            (20, 120),
            FONT,
            0.45,
            GREEN,
            2
        )

        # -----------------------------
        # Violations
        # -----------------------------
        cv2.putText(
            frame,
            f"Violations : {violations}",
            (20, 145),
            FONT,
            0.45,
            RED,
            2
        )

        # -----------------------------
        # Status
        # -----------------------------
        cv2.putText(
            frame,
            f"Status : {status_message}",
            (20, 170),
            FONT,
            0.42,
            WHITE,
            1
        )

        # -----------------------------
        # FPS
        # -----------------------------
        cv2.putText(
            frame,
            f"FPS : {fps}",
            (20, 195),
            FONT,
            0.45,
            CYAN,
            1
        )
