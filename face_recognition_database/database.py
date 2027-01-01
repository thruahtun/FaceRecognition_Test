import sqlite3
import numpy as np

DB_NAME = "faces.db"
EMBEDDING_DIM = 128

def create_database():
    with sqlite3.connect(DB_NAME) as conn:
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

    print("Database created successfully.")


def save_face(student_id, name, embedding):

    embedding = np.asarray(
        embedding, dtype=np.float32
    )

    if embedding.shape != (EMBEDDING_DIM,):
        raise ValueError("Invalid embedding dimension")

    if not np.all(np.isfinite(embedding)):
        raise ValueError("Invalid embedding values")

    if np.linalg.norm(embedding) == 0:
        raise ValueError("Zero embedding is not allowed")

    embedding_bytes = embedding.tobytes()

    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            INSERT INTO faces
            (student_id, name, embedding)
            VALUES (?, ?, ?)
        """, (student_id, name, embedding_bytes))

    print(f"{name} registered successfully.")

def load_faces():

    with sqlite3.connect(DB_NAME) as conn:
        rows = conn.execute("""
            SELECT student_id, name, embedding
            FROM faces
        """).fetchall()

    faces = []

    for student_id, name, data in rows:

        embedding = np.frombuffer(
            data, dtype=np.float32
        )

        faces.append({
            "student_id": student_id,
            "name": name,
            "embedding": embedding
        })

    return faces
