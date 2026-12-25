import time
import cv2
import torch
from collections import deque

from camera import Camera
from person import PersonDetector
from ppe import PPEDetector
from compliance import PPEComplianceChecker


def synchronize():
    if torch.cuda.is_available():
        torch.cuda.synchronize()


def main():

    person_detector = PersonDetector()
    ppe_detector = PPEDetector()
    checker = PPEComplianceChecker()

    camera = Camera()

    timings = {
        "Camera": deque(maxlen=30),
        "Person Model": deque(maxlen=30),
        "PPE Model": deque(maxlen=30),
        "Compliance": deque(maxlen=30),
        "Total": deque(maxlen=30)
    }

    try:

        while True:

            total_start = time.perf_counter()

            # Camera
            start = time.perf_counter()

            frame = camera.read()

            if frame is None:
                break

            timings["Camera"].append(
                time.perf_counter() - start
            )

            # Person model
            synchronize()
            start = time.perf_counter()

            persons = person_detector.detect(frame)

            synchronize()

            timings["Person Model"].append(
                time.perf_counter() - start
            )

            # PPE model
            start = time.perf_counter()

            ppe_items = ppe_detector.detect(frame)

            synchronize()

            timings["PPE Model"].append(
                time.perf_counter() - start
            )

            # Compliance
            start = time.perf_counter()

            checker.check(persons, ppe_items)

            timings["Compliance"].append(
                time.perf_counter() - start
            )

            timings["Total"].append(
                time.perf_counter() - total_start
            )

            # Performance dashboard
            cv2.rectangle(
                frame, (0, 0), (350, 225),
                (0, 0, 0), -1
            )

            cv2.putText(
                frame, "SAFESITE BENCHMARK",
                (10, 25), cv2.FONT_HERSHEY_SIMPLEX,
                0.65, (0, 255, 255), 2
            )

            y = 55

            for name, values in timings.items():

                average_ms = (
                    sum(values) / len(values)
                ) * 1000

                cv2.putText(
                    frame,
                    f"{name}: {average_ms:.2f} ms",
                    (10, y),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.55, (255, 255, 255), 1
                )

                y += 28

            fps = (
                len(timings["Total"])
                / sum(timings["Total"])
            )

            cv2.putText(
                frame,
                f"Pipeline FPS: {fps:.1f}",
                (10, 210),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.65, (0, 255, 0), 2
            )

            cv2.imshow("SafeSite Benchmark", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    except KeyboardInterrupt:
        pass

    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
