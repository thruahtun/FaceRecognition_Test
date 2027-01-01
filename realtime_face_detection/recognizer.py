import numpy as np

from config import THRESHOLD

def recognize_face(
        query_embedding,
        known_face,
        thresholding = THRESHOLD
):
    if not known_face:
        return None, "Unknonw", None

    query_embedding = np.asarray(
        query_embedding,
        dtype=np.float32
    )

    embedding = np.array([
        face['embedding']
        for face in known_face
    ])

    distance = np.linalg.norm(
        embedding - query_embedding,
        axis=1
    )

    best_index = np.argmin(distance)

    best_distance = float(distance[best_index])

    if best_distance <= thresholding:

        person = known_face[best_index]

        return (
            person["student_id"],
            person["name"],
            best_distance
        )

    return None, "Unknown", None


