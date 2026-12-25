import torch
from ultralytics import YOLO
from config import PERSON_CONFIDENCE


class PersonDetector:

    def __init__(self):

        self.device = 0 if torch.cuda.is_available() else "cpu"

        self.precision = 16 if torch.cuda.is_available() else 32

        self.model = YOLO("yolov8n.pt")

        if self.device == 0:
            print(
                f"Person Model Processing on GPU: "
                f"{torch.cuda.get_device_name(0)}"
            )
        else:
            print("Person Model Processing on CPU")

        print(f"Person Model Precision: FP{self.precision}")

    def detect(self, frame):

        results = self.model(
            frame,
            classes=[0],
            conf=PERSON_CONFIDENCE,
            device=self.device,
            quantize=self.precision,
            imgsz=640,
            verbose=False
        )

        persons = []

        for result in results:

            if result.boxes is None:
                continue

            boxes = result.boxes.xyxy.cpu().numpy()
            confidences = result.boxes.conf.cpu().numpy()

            for bbox, confidence in zip(boxes, confidences):

                x1, y1, x2, y2 = map(int, bbox)

                persons.append({
                    "bbox": (x1, y1, x2, y2),
                    "confidence": float(confidence)
                })

        return persons
