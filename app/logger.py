import csv
import time

from datetime import datetime
from pathlib import Path
from collections import Counter

from config import LOG_COOLDOWN, LOG_FILENAME


class ViolationLogger:

    def __init__(self):

        self.log_dir = (
            Path(__file__).resolve().parent.parent
            / "logs"
        )

        self.log_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        self.log_file = self.log_dir / LOG_FILENAME

        # Independent cooldown for each violation type
        self.last_logged = {}

        self.headers = [
            "Date",
            "Time",
            "Total Workers",
            "Safe Workers",
            "Violations",
            "Violation Type",
            "Affected Workers"
        ]

        self.initialize_file()

    def initialize_file(self):

        if (
            not self.log_file.exists()
            or self.log_file.stat().st_size == 0
        ):

            with self.log_file.open(
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)
                writer.writerow(self.headers)

    def log(self, results):

        violations = [
            person["status"]
            for person in results
            if person["status"] != "SAFE"
        ]

        # Preserve cooldown during temporary detection loss
        if not violations:
            return

        current_time = time.monotonic()
        counts = Counter(violations)

        total_workers = len(results)
        violation_count = len(violations)
        safe_workers = total_workers - violation_count

        now = datetime.now()

        rows = []
        logged_types = []

        for status, count in counts.items():

            last_time = self.last_logged.get(
                status, float("-inf")
            )

            # Enforce five-second cooldown
            if current_time - last_time < LOG_COOLDOWN:
                continue

            rows.append([
                now.strftime("%Y-%m-%d"),
                now.strftime("%H:%M:%S"),
                total_workers,
                safe_workers,
                violation_count,
                status,
                count
            ])

            logged_types.append(status)

        # Avoid unnecessary file operations
        if not rows:
            return

        with self.log_file.open(
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)
            writer.writerows(rows)

        # Update cooldown after successful writing
        for status in logged_types:
            self.last_logged[status] = current_time
