# SafeSite | Helmet and safety vest detection

SafeSite is a student computer vision project that checks whether each person in a webcam feed appears to be wearing a helmet and a safety vest. The Windows prototype displays worker counts, flags missing equipment, sounds an alarm and logs observations to CSV.

**Repository status** — The application source and trained weights are pending upload. This checkout cannot run the demo yet.

## How it works

1. OpenCV captures a frame. A pretrained YOLOv8 person detector locates workers.
2. When people are present, a custom YOLOv8 model detects helmets and safety vests.
3. The compliance checker compares equipment positions with each person's head and torso regions.
4. The dashboard displays the results. Repeated alerts of the same type are logged at five-second intervals. A single ongoing violation can produce multiple rows.

## PPE model validation

The team trained the detector for 50 epochs using helmet and vest labels from the [Construction PPE dataset on Roboflow](https://universe.roboflow.com/skcet-g4h72/construction-ppe-rdhzo). The validation split contained 769 images with 1,599 labeled objects.

| Class | Precision | Recall | mAP@50 | mAP@50–95 |
| --- | ---: | ---: | ---: | ---: |
| Helmet | 94.2% | 97.9% | 97.4% | 80.6% |
| Safety vest | 96.2% | 91.6% | 96.9% | 80.1% |
| Overall | 95.2% | 94.8% | 97.1% | 80.3% |

These scores measure object detection. Per-worker compliance and alarm accuracy have not been independently evaluated. Images with empty labels were removed during preprocessing, so false alarms on scenes without PPE need further testing.

## Limitations

Ordinary clothing and brightly colored objects can trigger false detections. Overlapping workers can also make equipment assignment unreliable. This prototype requires human review.

## Development environment

Windows 11 · Python 3.13.5 · Ultralytics YOLOv8 · PyTorch · CUDA · OpenCV · NVIDIA RTX 4050 Laptop GPU
