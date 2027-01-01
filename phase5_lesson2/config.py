from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DB_NAME = BASE_DIR / "school.db"

EMBEDDING_DIM = 128

THRESHOLD = 0.6

MODEL_NAME = "dlib-128"