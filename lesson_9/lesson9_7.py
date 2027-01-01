import cv2
import time
from pathlib import Path
from datetime import datetime

#  Load Haar Cascade

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 
    "haarcascade_frontalface_default.xml"
)

if face_cascade.empty():
    print("Error: Classifier is not loaded.")
    exit(1)

# Open Camera

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise RuntimeError("Cannot open camera")

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

# Initialize settings
detection_mode = True
mirror_mode = True

fps = 0.0
frame_count = 0
start_time = time.perf_counter()


# Create capture folder
save_folder = Path(__file__).resolve().parent.parent / "captured_face"

save_folder.mkdir(parents=True, exist_ok=True)

print("SMART ATTENDANCE DETECTION STARTED!")
print("D: Detection ON/OFF")
print("M: Mirror ON/OFF")
print("S: Save Face")
print("Q: Quit")

try:

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame = cv2.resize(
            frame,
            None,
            fx=0.5,
            fy=0.5,
            interpolation=cv2.INTER_AREA
        )

        if mirror_mode:
            frame = cv2.flip(frame, 1)

        display = frame.copy()

        faces = []
        detection_time = 0.0

        # Step5: Detection Time
        if detection_mode:
            gray = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2GRAY
            )

            detection_start = time.perf_counter()

            faces = face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30,30)
            )

            detection_time = ( time.perf_counter() - detection_start ) * 1000


        # Draw Face BOxes
        for i, (x,y,w,h) in enumerate(faces):

            cv2.rectangle(
                display,
                (x,y),
                (x+w,y+h),
                (0,255,0),
                2
            )

            cv2.putText(
                display,
                f"Face {i+1}",
                (x,max(y, y-10)),
                cv2.FONT_HERSHEY_COMPLEX,
                0.6,
                (0,255,0),
                2
            )


        # Calculate FPS

        frame_count += 1
        current_time = time.perf_counter()
        elapsed = current_time - start_time

        if elapsed >= 1.0:
            fps = frame_count / elapsed
            frame_count = 0
            start_time = current_time



        # Display Information
        status = "ON" if detection_mode else "OFF"

        face_count = (
            str(len(faces))
            if detection_mode else "N/A"
        )

        information = [
            f"FPS: {fps:.2f}",
            f"Faces: {face_count}",
            f"Detection: {status}",
            f"Time: {detection_time:.2f}ms"
        ]

        for i, text in enumerate(information):

            cv2.putText(
                display,
                text,
                (15, 25 + i * 25),
                cv2.FONT_HERSHEY_COMPLEX,
                0.6,
                (0,255,0),
                2
            )

        cv2.imshow(
            "Smart Attendance - Face Detection",
            display
        )

        # KeyBoard Control

        key =  cv2.waitKey(1) & 0xFF

        if key == ord('d'):
            detection_mode = not detection_mode

        elif key == ord('m'):
            mirror_mode = not mirror_mode

        elif key == ord('s'):

            if len(faces) == 1:

                x,y,w,h = faces[0]
                face_roi = frame[y:y+h, x:x+w]

                if face_roi.size > 0:
                    face_roi = cv2.resize(
                        face_roi,
                        (160,160)
                    )

                    timestamp = datetime.now().strftime(
                        "%Y%m%d_%H%M%S_%f"
                    )

                    filePath = save_folder / f"face_{timestamp}.jpg"

                    saved = cv2.imwrite(str(filePath),face_roi)

                    if saved:
                        print("Face saved:", filePath)
                    else:
                        print("Error: Can't save.")

            elif len(faces) == 0:
                print("No face detected.")

            else:
                print("Only one user face")

        
        elif key == ord('q'):
            break

finally:
    cap.release()
    cv2.destroyAllWindows()

    print("Face Detection Stop.")       



