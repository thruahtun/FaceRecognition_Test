import sqlite3
import numpy as np
import config

from contextlib import contextmanager

@contextmanager
def connect():
    conn = sqlite3.connect(config.DB_NAME)
    try:
        with conn:
            yield conn
    finally:
        conn.close()

def create_database():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS faces (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                embedding BLOB NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """
        )

def validate_embedding(embedding):
    vector = np.asarray(embedding, dtype=np.float32)
    if vector.shape != (config.EMBEDDING_DIM,):
        raise ValueError("Invalid embedding dimension.")
    if not np.all(np.isfinite(vector)):
        raise ValueError("Invalid embedding values.")
    if np.linalg.norm(vector) == 0:
        raise ValueError("Zero embedding is not allowed.")
    return vector


def save_face(student_id, name, embedding):
    student_id, name = student_id.strip(), name.strip()
    if not student_id or not name:
        raise ValueError("Student ID and name are required.")
    vector = validate_embedding(embedding)
    with connect() as conn:
        conn.execute("""
            INSERT INTO faces (student_id, name, embedding)
            VALUES (?, ?, ?)
            ON CONFLICT(student_id) DO UPDATE SET
                name = excluded.name,
                embedding = excluded.embedding
        """, (student_id, name, vector.tobytes()))


def load_faces():
    with connect() as conn:
        rows = conn.execute("""
            SELECT student_id, name, embedding FROM faces
            ORDER BY student_id
        """).fetchall()

    return [
        {"student_id": sid, "name": name,
         "embedding": validate_embedding(np.frombuffer(blob, dtype=np.float32))}
        for sid, name, blob in rows
    ]
