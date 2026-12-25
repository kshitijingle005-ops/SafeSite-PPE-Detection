import cv2

from config import APP_NAME
from camera import Camera
from person import PersonDetector
from ppe import PPEDetector
from compliance import PPEComplianceChecker
from drawer import Drawer
from dashboard import Dashboard
from fps import FPSCounter
from alarm import Alarm
from logger import ViolationLogger


def main():

    # Initialize modules
    person_detector = PersonDetector()
    ppe_detector = PPEDetector()
    checker = PPEComplianceChecker()

    drawer = Drawer()
    dashboard = Dashboard()

    fps_counter = FPSCounter()
    alarm = Alarm()

    # Initialize violation logger
    logger = ViolationLogger()

    camera = Camera()

    try:

        while True:

            # Capture frame
            frame = camera.read()

            if frame is None:
                break

            # Detect persons
            persons = person_detector.detect(frame)

            # Run PPE detection only when workers exist
            if persons:

                ppe_items = ppe_detector.detect(frame)

                results = checker.check(
                    persons, ppe_items
                )

            else:

                ppe_items = []
                results = []

            # Record PPE violations in CSV
            logger.log(results)

            # Draw PPE bounding boxes
            drawer.draw_ppe(frame, ppe_items)

            # Draw compliance results
            safe_workers, violations, status_message = (
                drawer.draw_results(frame, results)
            )

            # Non-blocking alarm
            if violations > 0:
                alarm.trigger()

            # Calculate FPS
            fps = fps_counter.update()

            # Draw dashboard
            dashboard.draw(
                frame,
                workers=len(persons),
                safe_workers=safe_workers,
                violations=violations,
                status_message=status_message,
                fps=fps
            )

            # Display output
            cv2.imshow(APP_NAME, frame)

            # Exit using Q
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    except KeyboardInterrupt:
        pass

    finally:

        # Always release resources
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
