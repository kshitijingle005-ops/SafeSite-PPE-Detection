import csv
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))
from compliance import PPEComplianceChecker
import logger


class CoreTests(unittest.TestCase):
    def setUp(self):
        self.check = PPEComplianceChecker().check
        self.person = {"bbox": (0, 0, 100, 200)}
        self.helmet = {"class": "helmet", "bbox": (40, 10, 60, 40), "confidence": .9}
        self.vest = {"class": "safety vest", "bbox": (20, 70, 80, 110), "confidence": .9}

    def test_statuses(self):
        for items, expected in [
            ([], "HELMET+VEST MISSING"),
            ([self.helmet], "NO VEST"),
            ([self.vest], "NO HELMET"),
            ([self.helmet, self.vest], "SAFE"),
        ]:
            self.assertEqual(self.check([self.person], items)[0]["status"], expected)

    def test_empty_or_invalid_person(self):
        self.assertEqual(self.check([], [self.helmet]), [])
        self.assertEqual(self.check([{"bbox": (0, 0, 0, 80)}], []), [])

    def test_helmet_in_torso_zone(self):
        item = dict(self.helmet, bbox=self.vest["bbox"])
        self.assertFalse(self.check([self.person], [item])[0]["helmet"])

    def test_overlapping_workers(self):
        people = [self.person, {"bbox": (25, 0, 125, 200)}]
        results = self.check(people, [self.helmet])
        self.assertEqual([r["helmet"] for r in results], [True, False])

    def test_log_cooldown_per_type(self):
        with tempfile.TemporaryDirectory() as root, patch.object(
            logger, "__file__", str(Path(root) / "app" / "logger.py")
        ), patch.object(logger, "LOG_COOLDOWN", 5):
            log = logger.ViolationLogger()
            missing = {"status": "NO VEST"}
            with patch.object(logger.time, "monotonic", side_effect=[0, 1, 5]):
                log.log([missing, missing, {"status": "SAFE"}])
                log.log([])
                log.log([missing, {"status": "NO HELMET"}])
                log.log([missing])
            with log.log_file.open(newline="", encoding="utf-8") as f:
                rows = list(csv.reader(f))[1:]
            self.assertEqual(rows[0][2:], ["3", "1", "2", "NO VEST", "2"])
            self.assertEqual([r[5] for r in rows], ["NO VEST", "NO HELMET", "NO VEST"])
