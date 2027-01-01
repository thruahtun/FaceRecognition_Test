import numpy as np

def euclidean_distance(input_face, embedding):
    return np.linalg.norm(input_face - embedding)

def match_face(input_face, known_faces, threshold = 0.3):
    best_name = "Unknown"
    best_distance = float("inf")

    for name, embedding in known_faces.items():

        distance = euclidean_distance (
            input_face,
            embedding
        )

        if distance < best_distance:
            best_distance = distance
            best_name = name

    if best_distance > threshold:
        best_name = "Unknown"

    return best_name, best_distance

