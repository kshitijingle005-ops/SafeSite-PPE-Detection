"""
SafeSite Configuration File
Stores all configurable application parameters.
"""

# -----------------------------
# Application
# -----------------------------
APP_NAME = "SafeSite PPE Monitoring System"

# -----------------------------
# Camera
# -----------------------------
CAMERA_INDEX = 1

# -----------------------------
# Detection Thresholds
# -----------------------------
PERSON_CONFIDENCE = 0.50
PPE_CONFIDENCE = 0.50

# -----------------------------
# Drawing
# -----------------------------
FONT = 0
FONT_SCALE = 0.7
FONT_THICKNESS = 2
BOX_THICKNESS = 2

# -----------------------------
# Colors (BGR)
# -----------------------------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

GREEN = (0, 255, 0)
RED = (0, 0, 255)
BLUE = (255, 0, 0)
YELLOW = (0, 255, 255)

CYAN = (255, 255, 0)
ORANGE = (0, 165, 255)

# -----------------------------
# Dashboard
# -----------------------------
TEXT_X = 10

WORKER_Y = 30
SAFE_Y = 60
VIOLATION_Y = 90
FPS_Y = 120

# -----------------------------
# Alarm
# -----------------------------
ALARM_COOLDOWN = 2

# -----------------------------
# PPE Zones
# -----------------------------
HELMET_ZONE = 0.35

VEST_TOP = 0.25
VEST_BOTTOM = 0.70

# Violation logging settings
LOG_COOLDOWN = 5
LOG_FILENAME = "violations.csv"
