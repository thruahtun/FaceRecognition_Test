import sqlite3
import numpy as np

from config import DB_NAME, EMBEDDING_DIM

def create_database():

    with sqlite3.connect(DB_NAME) as conn:

        conn.execute("""
             CREATE TABLE IF NOT EXISTS faces (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                embedding BLOB NOT NULL,
                created_at DATETIME
                    DEFAULT CURRENT_TIMESTAMP
            )
        """)

def save_faces(student_id, name, embedding):
    embedding = np.asarray(
        embedding,
        dtype=np.float32
    )

    if embedding.shape != (EMBEDDING_DIM,):
        raise ValueError("Invalid embedding dimension")

    if not np.all(np.isfinite(embedding)):
        raise ValueError("Invalid embedding values")

    if np.linalg.norm(embedding) == 0:
        raise ValueError("Zero embedding is not allowed")

    with sqlite3.connect(DB_NAME) as conn:

        conn.execute("""
            INSERT INTO faces
            (student_id, name, embedding)
            VALUES (?, ?, ?)
            ON CONFLICT(student_id) DO UPDATE SET
                name = excluded.name,
                embedding = excluded.embedding
        """, (
            student_id,
            name,
            embedding.tobytes()
        ))


def load_faces():

    with sqlite3.connect(DB_NAME) as conn:

        rows = conn.execute("""
            SELECT student_id, name, embedding
            FROM faces
        """).fetchall()

    known_faces = []

    for student_id, name, blob in rows:

        embedding = np.frombuffer(
            blob,
            dtype=np.float32
        )

        known_faces.append({
            "student_id": student_id,
            "name": name,
            "embedding": embedding
        })

    return known_faces