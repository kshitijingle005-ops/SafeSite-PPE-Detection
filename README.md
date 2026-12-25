# SafeSite | Helmet and safety vest detection

SafeSite is a student computer vision project that checks whether each person in a webcam feed appears to be wearing a helmet and a safety vest. The Windows prototype displays worker counts, flags missing equipment, sounds an alarm and logs observations to CSV.

The [trained PPE checkpoint](models/best.pt) is included. It detects `Helmet` and `Safety Vest`. The person detector uses a separate pretrained model.

## Run on Windows

Use Python 3.13 and PowerShell. The alarm uses the Windows `winsound` module.

```powershell
git clone https://github.com/kshitijingle005-ops/SafeSite-PPE-Detection.git
Set-Location SafeSite-PPE-Detection
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

1. Keep `models/best.pt` in place. If it is absent, the loader checks the original training location at `runs/detect/runs/helmet_vest_v1/weights/best.pt`.
2. Place `yolov8n.pt` in the repository root or allow Ultralytics to download it on first use.
3. Check `CAMERA_INDEX` in [app/config.py](app/config.py). The original laptop uses 1. Try 0 for a single built-in webcam.
4. Run the following command. Press **q** in the video window to quit.

```powershell
.\.venv\Scripts\python.exe app\detect.py
```

The detectors use CUDA when available and fall back to CPU. For per-stage timings, run `app\benchmark.py` with the same interpreter. This benchmark runs both detectors every frame and excludes display time. The main application skips PPE inference when no people are detected.

## Test without a webcam

```powershell
python -m unittest discover -s tests -v
```

These tests cover matching, missing equipment, overlapping workers and CSV cooldowns. The application writes observations to `logs/violations.csv`. Each row counts workers affected by one violation type. Frame totals can repeat across types.

## How it works

1. OpenCV captures a frame. A pretrained YOLOv8 person detector locates workers.
2. When people are present, a custom YOLOv8 model detects helmets and safety vests.
3. The compliance checker compares equipment positions with each person's head and torso regions.
4. The dashboard displays the results. Repeated alerts of the same type are logged at five-second intervals. A single ongoing violation can produce multiple rows.

## Final checkpoint validation

The team trained the detector for 50 epochs using helmet and vest labels from the [Construction PPE dataset on Roboflow](https://universe.roboflow.com/skcet-g4h72/construction-ppe-rdhzo). The validation split contained 769 images with 1,599 labeled objects.

| Class | Precision | Recall | mAP@50 | mAP@50–95 |
| --- | ---: | ---: | ---: | ---: |
| Helmet | 94.2% | 97.9% | 97.4% | 80.6% |
| Safety vest | 96.2% | 91.6% | 96.9% | 80.1% |
| Overall | 95.2% | 94.8% | 97.1% | 80.3% |

These scores measure object detection. Per-worker compliance and alarm accuracy have not been independently evaluated. Images with empty labels were removed during preprocessing, so false alarms on scenes without PPE need further testing.

## Training results

Across [50 recorded epochs](results/results.csv), validation mAP@50–95 rose from 62.39% to 80.35%, peaking at epoch 50. The table above uses the separate validation run on the saved checkpoint.

![Training and validation losses, precision, recall and mean average precision by epoch](results/results.webp)

[Precision–recall curve](results/BoxPR_curve.webp) · [F1 vs. confidence](results/BoxF1_curve.webp) · [Normalized confusion matrix](results/confusion_matrix_normalized.webp)

The combined F1 score peaked near 0.95 at a confidence threshold of 0.464. The webcam application uses 0.50. Test this setting with representative footage before drawing conclusions about missed equipment or false alarms.

## Limitations

Ordinary clothing and brightly colored objects can trigger false detections. Overlapping workers can also make equipment assignment unreliable. This prototype requires human review.

## Development environment

Windows 11 · Python 3.13.5 · Ultralytics YOLOv8 · PyTorch · CUDA · OpenCV · NVIDIA RTX 4050 Laptop GPU
