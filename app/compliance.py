"""
SafeSite PPE Compliance Checker
Assigns PPE detections to individual workers
using body zones and spatial matching.
"""

from config import HELMET_ZONE, VEST_TOP, VEST_BOTTOM


class PPEComplianceChecker:

    def __init__(self):
        pass

    def check(self, persons, ppe_items):

        results = []
        candidates = []

        # ---------------------------------
        # Step 1: Initialize workers
        # ---------------------------------

        for person in persons:

            px1, py1, px2, py2 = person["bbox"]

            if px2 <= px1 or py2 <= py1:
                continue

            results.append({
                "bbox": person["bbox"],
                "helmet": False,
                "vest": False,
                "status": ""
            })

        # ---------------------------------
        # Step 2: Find possible PPE matches
        # ---------------------------------

        for person_id, person in enumerate(results):

            px1, py1, px2, py2 = person["bbox"]

            width = px2 - px1
            height = py2 - py1

            person_cx = (px1 + px2) / 2

            helmet_bottom = py1 + height * HELMET_ZONE

            vest_top = py1 + height * VEST_TOP
            vest_bottom = py1 + height * VEST_BOTTOM

            for item_id, item in enumerate(ppe_items):

                ix1, iy1, ix2, iy2 = item["bbox"]

                if ix2 <= ix1 or iy2 <= iy1:
                    continue

                cx = (ix1 + ix2) / 2
                cy = (iy1 + iy2) / 2

                # PPE center must be inside worker box
                if not (px1 <= cx <= px2):
                    continue

                ppe_class = item["class"]

                # Helmet matching
                if ppe_class == "helmet":

                    if not (py1 <= cy <= helmet_bottom):
                        continue

                    target_y = py1 + height * HELMET_ZONE / 2
                    ppe_type = "helmet"

                # Safety vest matching
                elif ppe_class == "safety vest":

                    if not (vest_top <= cy <= vest_bottom):
                        continue

                    target_y = (vest_top + vest_bottom) / 2
                    ppe_type = "vest"

                else:
                    continue

                # Normalized spatial distance
                dx = (cx - person_cx) / width
                dy = (cy - target_y) / height

                distance = (dx ** 2 + dy ** 2) ** 0.5

                candidates.append({
                    "person_id": person_id,
                    "item_id": item_id,
                    "type": ppe_type,
                    "distance": distance,
                    "confidence": item["confidence"]
                })

        # ---------------------------------
        # Step 3: Rank possible matches
        # ---------------------------------

        candidates.sort(
            key=lambda x: (
                x["distance"],
                -x["confidence"]
            )
        )

        assigned_items = set()

        # ---------------------------------
        # Step 4: Unique PPE assignment
        # ---------------------------------

        for match in candidates:

            person_id = match["person_id"]
            item_id = match["item_id"]
            ppe_type = match["type"]

            # PPE already assigned to another worker
            if item_id in assigned_items:
                continue

            # Worker already has this PPE type
            if results[person_id][ppe_type]:
                continue

            results[person_id][ppe_type] = True

            assigned_items.add(item_id)

        # ---------------------------------
        # Step 5: Determine compliance
        # ---------------------------------

        for person in results:

            has_helmet = person["helmet"]
            has_vest = person["vest"]

            if has_helmet and has_vest:
                person["status"] = "SAFE"

            elif not has_helmet and has_vest:
                person["status"] = "NO HELMET"

            elif has_helmet and not has_vest:
                person["status"] = "NO VEST"

            else:
                person["status"] = "HELMET+VEST MISSING"

        return results
