from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DB_NAME = BASE_DIR / "faces.db"
KNOWN_FACES_DIR = BASE_DIR / "known_faces"
REPORT_DIR = BASE_DIR / "reports"

EMBEDDING_DIM = 128
THRESHOLD = 0.6
CAMERA_INDEX = 0
FRAME_SCALE = 0.25
PROCESS_EVERY_N_FRAMES = 2

