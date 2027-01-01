from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CLASSIFIER_DIR = BASE_DIR / "classifiers"
CASCADE_PATH = CLASSIFIER_DIR / "haarcascade_frontalface_default.xml"
CAPTURE_DIR = BASE_DIR / "captured_faces"

CAMERA_INDEX = 0
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720
SCALE_FACTOR = 1.1
MIN_NEIGHBORS = 5
MIN_FACE_SIZE = (40, 40)
WINDOW_NAME = "Phase 3 - Real-time Face Detection"

# Official OpenCV Haar Cascade file. The application downloads it if it is missing.
CASCADE_URL = (
    "https://raw.githubusercontent.com/opencv/opencv/master/"
    "data/haarcascades/haarcascade_frontalface_default.xml"
)
