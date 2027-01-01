from database import create_database,load_faces
from config import CAMERA_INDEX , PROCESS_EVERY_N_FRAMES, FRAME_SCALE
from recognizer import recognize_face

import cv2
import time
import face_recognition

def main():

    create_database()

    known_faces = load_faces()

    if not known_faces:
        print("No registered faces.")
        return

    print(f"Loaded {len(known_faces)} faces.")

    cap = cv2.VideoCapture(CAMERA_INDEX)

    if not cap.isOpened():
        print("Cannot camrea opened.")
        cap.release()
        return

    frame_count = 0
    results = []

    previous_time = time.perf_counter()

    try:

        while True:

            success, frame = cap.read()

            if not success:
                break

            frame_count += 1

            if (
                frame_count - 1 
            ) % PROCESS_EVERY_N_FRAMES == 0:
                small_frame = cv2.resize(
                    frame,
                    None,
                    fx = FRAME_SCALE,
                    fy = FRAME_SCALE
                )

                rgb_frame = cv2.cvtColor(
                    small_frame,
                    cv2.COLOR_BGR2RGB
                )

                locations = (
                    face_recognition.face_locations(
                        rgb_frame,
                        model="hog"
                    )
                )

                embedding = (
                    face_recognition.face_encodings(
                        rgb_frame,
                        locations
                    )
                )

                results = []

                for location , embedding in zip(locations, embedding):

                    student_id, name, distance = recognize_face(embedding, known_faces)

                    results.append((
                        location,
                        student_id,
                        name,
                        distance
                    ))

            for location, student_id, name, distance in results:

                top, right, bottom, left = location

                top = int(top / FRAME_SCALE)
                right = int(right / FRAME_SCALE)
                bottom = int(bottom / FRAME_SCALE)
                left = int(left / FRAME_SCALE)

                if student_id is None:
                    color = (0,0,255)

                else:
                    color = (0,255,0)

                cv2.rectangle(
                    frame,
                    (left, top),
                    (right, bottom),
                    color,
                    2
                )

                label = name

                if distance is not None:
                    label += f" | D: {distance:.2f}"

                cv2.putText(
                    frame,
                    label,
                    (left, max(20, top - 10)),
                    cv2.FONT_HERSHEY_COMPLEX,
                    0.6,
                    color,
                    2
                )
            current_time = time.perf_counter()

            fps = 1 / max(
                current_time - previous_time,
                1e-6
            ) 

            previous_time = current_time

            cv2.putText(
                frame,
                f"FPS: {fps:.1f}",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 0),
                2
            )

            cv2.imshow(
                "Real-time Face Recognition",
                frame
            )

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    finally:

        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()



