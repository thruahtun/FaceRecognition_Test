from config import CAMERA_INDEX, BASE_DIR
from database import create_database, save_face
from pathlib import Path

import argparse
import cv2
import face_recognition

def extract_embedding(image):
    locations = face_recognition.face_locations(image, model="hog")
    if len(locations) != 1:
        raise ValueError(f"Expected Exactly One face. Found {len(locations)}")
    embeddings = face_recognition.face_encodings(image, locations)
    if len(embeddings) != 1:
        raise ValueError("Embedding Extraction Failed.")
    return embeddings[0]


def register_face(student_id, name, image_path):
    path = Path(image_path).expanduser()
    if not path.is_absolute():
        path = BASE_DIR / path

    if not path.is_file():
        raise FileNotFoundError(f"Image is not found {path}")
    image = face_recognition.load_image_file(str(path))
    save_face(student_id, name, extract_embedding(image))

def register_camera(student_id, name):
    cap = cv2.VideoCapture(CAMERA_INDEX)

    try:

        if not cap.isOpened():
            raise RuntimeError("Camera is not open, check camera permission.")

        print("Press space to capture or q to cancel")
        
        while True:

            success, frame = cap.read()

            if not success:
                raise RuntimeError("Cannot read camera frame")

            cv2.imshow("Registration - Space to capture and Q to quit", frame)

            key = cv2.waitKey(1) & 0xFF

            if key == ord('q'):
                print("Registration Cancel.")
                return
            elif key == ord(" "):
                try:
                    embedding = extract_embedding(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                except ValueError as exc:
                    print(exc)
                    continue
                save_face(student_id, name, embedding)
                print(f"{name} ({student_id}) registered successfully.")
                return
    finally:
        cap.release()
        cv2.destroyAllWindows()

def main():

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("student_id")
    parser.add_argument("name")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--image', help="Image path, absolute or relative to project")
    source.add_argument('--camera', action="store_true")

    parser.add_argument('--consent', action="store_true",
                        help="Confirm participant consent for biometric enrollment")
    args = parser.parse_args()
    if not args.consent:
        parser.error("Enrollment requires participant consent; use --consent only if obtained.")
    try:
        create_database()
        if args.camera:
            register_camera(args.student_id, args.name)
        else:
            register_face(args.student_id, args.name, args.image)
    except (OSError, ValueError, RuntimeError, ImportError) as exc:
        parser.exit(1, f"Registration error: {exc}\n")

if __name__ == "__main__":
    main()

