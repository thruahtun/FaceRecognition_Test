import numpy as np

from config import THRESHOLD, EMBEDDING_DIM


def recognize_face(
    query_embedding,
    known_faces,
    threshold=THRESHOLD
):

    if not known_faces:
        return None, "Unknown", None

    query_embedding = np.asarray(
        query_embedding,
        dtype=np.float32
    )

    if query_embedding.shape != (EMBEDDING_DIM,):
        raise ValueError("Invalid query dimension.")

    if not np.all(np.isfinite(query_embedding)):
        raise ValueError("Invalid query values.")

    embeddings = np.stack([
        face["embedding"]
        for face in known_faces
    ])

    distances = np.linalg.norm(
        embeddings - query_embedding,
        axis=1
    )

    best_index = int(
        np.argmin(distances)
    )

    best_distance = float(
        distances[best_index]
    )

    if best_distance <= threshold:

        person = known_faces[best_index]

        return (
            person["student_id"],
            person["name"],
            best_distance
        )

    return None, "Unknown", best_distance