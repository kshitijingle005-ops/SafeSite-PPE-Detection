import torch
from ultralytics import YOLO
from pathlib import Path
from config import PPE_CONFIDENCE


class PPEDetector:

    def __init__(self):

        root = Path(__file__).resolve().parents[1]
        model_path = root / "models" / "best.pt"
        if not model_path.is_file():
            legacy = root / "runs/detect/runs/helmet_vest_v1/weights/best.pt"
            if legacy.is_file():
                model_path = legacy

        if not model_path.is_file():
            raise FileNotFoundError(
                f"PPE model not found: {model_path}"
            )

        self.device = 0 if torch.cuda.is_available() else "cpu"

        self.precision = 16 if torch.cuda.is_available() else 32

        self.model = YOLO(str(model_path))

        if self.device == 0:
            print(
                f"PPE Model Processing on GPU: "
                f"{torch.cuda.get_device_name(0)}"
            )
        else:
            print("PPE Model Processing on CPU")

        print(f"PPE Model Precision: FP{self.precision}")

    def detect(self, frame):

        results = self.model(
            frame,
            conf=PPE_CONFIDENCE,
            device=self.device,
            quantize=self.precision,
            imgsz=640,
            verbose=False
        )

        detections = []

        for result in results:

            if result.boxes is None:
                continue

            boxes = result.boxes.xyxy.cpu().numpy()
            confidences = result.boxes.conf.cpu().numpy()
            class_ids = result.boxes.cls.cpu().numpy()

            for bbox, confidence, class_id in zip(
                boxes, confidences, class_ids
            ):

                x1, y1, x2, y2 = map(int, bbox)

                class_name = (
                    self.model.names[int(class_id)]
                    .strip()
                    .lower()
                )

                detections.append({
                    "class": class_name,
                    "bbox": (x1, y1, x2, y2),
                    "confidence": float(confidence)
                })

        return detections
