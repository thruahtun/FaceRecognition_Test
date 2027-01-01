import numpy as np

def extract_features(landmarks):

    features = []

    for point in landmarks:

        features.append([
            point.x,
            point.y,
            point.z
        ])

    return np.array(features, dtype=np.float32)

def get_selected_landmarks(landmarks):


    indices = [33, 263, 1, 61, 291, 10, 152]
    selected = []

    for index in indices:
        point = landmarks[index]

        selected.append([
            point.x,
            point.y,
            point.z
        ])

    return np.array(selected, dtype=np.float32)
