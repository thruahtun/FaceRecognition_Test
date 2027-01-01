import numpy as np

from database import connect
from config import EMBEDDING_DIM, MODEL_NAME

def create_embedding_table():

    with connect() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS face_embeddings (
                embedding_id INTEGER PRIMARY KEY AUTOINCREMENT,

                student_id TEXT NOT NULL,

                embedding BLOB NOT NULL
                    CHECK(length(embedding) = 512),

                model_name TEXT NOT NULL,

                created_at DATETIME
                    DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY(student_id)
                    REFERENCES students(student_id)
            )
        """)


def save_embedding(student_id, embedding):

    embedding = np.asarray(
        embedding,
        dtype=np.float32
    )

    if embedding.shape != (EMBEDDING_DIM,):
        raise ValueError("Invalid embedding dimension.")

    if not np.all(np.isfinite(embedding)):
        raise ValueError("Invalid embedding values.")

    if np.linalg.norm(embedding) == 0:
        raise ValueError("Zero embedding is not allowed.")

    with connect() as conn:

        conn.execute("""
            INSERT INTO face_embeddings (
                student_id,
                embedding,
                model_name
            )

            VALUES (?, ?, ?)

        """, (
            student_id,
            embedding.tobytes(),
            MODEL_NAME
        ))


def load_embeddings():

    with connect() as conn:

        rows = conn.execute("""
            SELECT
                e.student_id,
                s.name,
                e.embedding

            FROM face_embeddings AS e

            INNER JOIN students AS s

            ON e.student_id = s.student_id

            WHERE e.model_name = ?

            ORDER BY e.embedding_id

        """, (MODEL_NAME,)).fetchall()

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

