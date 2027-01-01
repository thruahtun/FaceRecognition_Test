import numpy as np


def cosine_similarity(a, b):

    denominator = (
        np.linalg.norm(a) * np.linalg.norm(b)
    )

    if denominator == 0:
        return -1.0

    return float(np.dot(a, b) / denominator)


def recognize_face(query, known_faces,
                   threshold=0.8):

    best_match = None
    best_score = -1.0

    for face in known_faces:

        score = cosine_similarity(
            query, face["embedding"]
        )

        if score > best_score:
            best_score = score
            best_match = face

    if best_match is not None and best_score >= threshold:

        return (
            best_match["student_id"],
            best_match["name"],
            best_score
        )

    return None, "Unknown", best_score
