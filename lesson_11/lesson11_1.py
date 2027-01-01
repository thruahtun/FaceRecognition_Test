
import cv2
import mediapipe as mp
import time
import numpy as np

from pathlib import Path
from feature_extractor import extract_features

# Model path
MODEL_PATH = "models/face_landmarker.task"

# MediaPipe setup
BaseOptions = mp.tasks.BaseOptions
FaceLandmarker = mp.tasks.vision.FaceLandmarker
FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode

options = FaceLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path=MODEL_PATH
    ),
    running_mode=RunningMode.VIDEO,
    num_faces=1
)

# Create output folder
Path("extracted_features").mkdir(exist_ok=True)

# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open webcam")
    exit()

with FaceLandmarker.create_from_options(options) as landmarker:

    frame_count = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        # Convert BGR to RGB
        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        # Convert to MediaPipe Image
        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )

        timestamp = int(time.monotonic() * 1000)

        # Detect facial landmarks
        result = landmarker.detect_for_video(
            mp_image,
            timestamp
        )

        if result.face_landmarks:

            landmarks = result.face_landmarks[0]

            # Extract numerical features
            features = extract_features(landmarks)

            # Draw landmark points
            height, width, _ = frame.shape

            for point in landmarks:

                x = int(point.x * width)
                y = int(point.y * height)

                cv2.circle(
                    frame,
                    (x, y),
                    1,
                    (0, 255, 0),
                    -1
                )

            cv2.putText(
                frame,
                f"Features: {len(features)}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            if frame_count == 0:
                np.save(
                    "extracted_features/face_features.npy",
                    features
                )

                print("Feature extraction successful!")
                print("Feature shape:", features.shape)

            frame_count += 1

        cv2.imshow(
            "Phase 4 - Facial Feature Extraction",
            frame
        )

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

cap.release()
cv2.destroyAllWindows()
