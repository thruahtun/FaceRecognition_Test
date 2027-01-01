import numpy as np

from config import THRESHOLD 
from database import validate_embedding

def recognize_face(query_embedding, known_face, threshold=THRESHOLD):
    if not np.isfinite(threshold) or threshold < 0:
        raise ValueError("Threshold must be finite and nonnegative")
    if not known_face:
        return None, "Unknown", None

    query = validate_embedding(query_embedding)

    embeddings = np.stack([face["embedding"] for face in known_face])

    distace = np.linalg.norm(embeddings - query, axis=1)

    best_index = int(np.argmin(distace))

    best_distance = float(distace[best_index])

    if best_distance <= threshold:
        person = known_face[best_index]
        return person["student_id"], person["name"], best_distance

    return None, "Unknown", best_distance
