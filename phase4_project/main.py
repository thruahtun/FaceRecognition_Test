import cv2
import face_recognition
import time

from database import create_database, load_faces
from attendance import create_attendance_table, make_attendance
from config import FRAME_SCALE, PROCESS_EVERY_N_FRAMES, CAMERA_INDEX
from recognizer import recognize_face

def main():
    create_database()
    create_attendance_table

    known_faces = load_faces()

    if not known_faces:
        print("No registered faces. Run register.py first.")
        return

    if not 0 < FRAME_SCALE <= 1 or PROCESS_EVERY_N_FRAMES < 1:
        raise ValueError("Invalid frame scale or processing interval.")
    
    
    print(f"Loaded {len(known_faces)} faces.")
    print("Learning prototype: use consenting participants only.")

    cap = cv2.VideoCapture(CAMERA_INDEX)

    frame_count = 0
    fps = 0.0
    recorded_count = 0
    results = []
    last_time = time.perf_counter()

    try:
        if not cap.isOpened():
            print("Cannot open camera. Check macOS Camera permissions.")
            return

        while True:
            success, frame = cap.read()
            if not success:
                print("Cannot read camera frame.")
                break

            frame_count += 1

            if (frame_count - 1) % PROCESS_EVERY_N_FRAMES == 0:
                small_frame = cv2.resize(frame, None, fx=FRAME_SCALE, fy=FRAME_SCALE)
                rgb_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

                locations = face_recognition.face_locations(rgb_frame, model="hog")
                embeddings = face_recognition.face_encodings(rgb_frame, locations)

                results = []
                for location, embedding in zip(locations, embeddings):
                    student_id, name, distance = recognize_face(embedding,known_faces)

                    # Only mark fresh matches, never cached results from skipped frames.
                    if student_id is not None and make_attendance(student_id, name):
                        recorded_count += 1
                        print(f"Attendance recorded: {student_id} | {name}")

                    results.append((location, student_id, name, distance))

            for location, student_id, name, distance in results:
                top, right, bottom, left = (
                    int(coord / FRAME_SCALE) for coord in location
                )
                h, w = frame.shape[:2]
                top, bottom = max(0, top), min(h - 1, bottom)
                left, right = max(0, left), min(w - 1, right)

                color = (0, 255, 0) if student_id is not None else (0, 0, 255)
                label = f"{student_id} | {name}" if student_id else "Unknown"
                if distance is not None:
                    label += f" | D: {distance:.2f}"

                cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
                cv2.putText(frame, label, (left, max(25, top - 10)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)


            current_time = time.perf_counter()
            instant_fps = 1 / max(current_time - last_time, 1e-6)
            last_time = current_time
            fps = instant_fps if fps == 0 else 0.9 * fps + 0.1 * instant_fps

            cv2.putText(frame, f"FPS: {fps:.1f}", (10, 28),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.75, (255, 255, 0), 2)
            cv2.putText(frame, f"New check-ins: {recorded_count}", (10, 55),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 0), 2)
            cv2.imshow("Smart Attendance System - Q to quit", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    try:
        main()
    except (ImportError, OSError, ValueError, RuntimeError) as exc:
        raise SystemExit(f"Error: {exc}")

