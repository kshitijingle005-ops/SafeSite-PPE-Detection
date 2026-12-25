import cv2

from config import (
    FONT,
    FONT_SCALE,
    FONT_THICKNESS,
    BOX_THICKNESS,
    GREEN,
    RED,
    BLUE,
    YELLOW
)


class Drawer:

    def draw_ppe(self, frame, ppe_items):
        """
        Draw Helmet and Safety Vest bounding boxes.
        """

        for item in ppe_items:

            x1, y1, x2, y2 = item["bbox"]

            if item["class"] == "helmet":
                color = BLUE
            else:
                color = YELLOW

            confidence = item["confidence"] * 100

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                color,
                BOX_THICKNESS
            )

            cv2.putText(
                frame,
                f"{item['class']} {confidence:.0f}%",
                (x1, y1 - 8),
                FONT,
                0.5,
                color,
                2
            )

    def draw_results(self, frame, results):
        """
        Draw only person boxes.

        Returns:
            safe_workers
            violations
            status_message
        """

        safe_workers = 0
        violations = 0
        status_message = "All Workers Safe" if results else "No workers detected"

        for result in results:

            x1, y1, x2, y2 = result["bbox"]
            status = result["status"]

            # Make displayed box slightly smaller
            margin = min(12, (x2 - x1) // 5, (y2 - y1) // 5)

            x1 += margin
            y1 += margin
            x2 -= margin
            y2 -= margin

            if status == "SAFE":
                color = GREEN
                safe_workers += 1

            else:
                color = RED
                violations += 1
                status_message = status if violations == 1 or status == status_message else "Mixed violations"

            # Draw only the person box
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                color,
                2
            )

        return safe_workers, violations, status_message
