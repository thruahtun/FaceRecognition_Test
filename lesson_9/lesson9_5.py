import cv2
import time

faces_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 
    "haarcascade_frontalface_default.xml"
)

if faces_cascade.empty():
    print("Errors: Classifier isn't loaded.")
    exit(1)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Camera is not opened.")
    exit(1)

fps = 0.0
frame_count = 0
start_time = time.perf_counter()

try: 

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        detection_start = time.perf_counter()

        faces = faces_cascade.detectMultiScale(
            frame,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30,30)
        )

        detection_time = ( time.perf_counter() - detection_start ) * 1000

        for (x, y, w, h) in faces:

            cv2.rectangle(
                frame,
                (x,y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

        frame_count += 1

        current_time = time.perf_counter()

        elapsed_time = current_time - start_time

        if elapsed_time >= 1.0:
            fps = frame_count / elapsed_time

            frame_count = 0
            start_time = current_time

        cv2.putText(
            frame,
            f"FPS: {fps:.2f}",
            (20,30),
            cv2.FONT_HERSHEY_COMPLEX,
            0.7,
            (0,255,0),
            1
        )

        cv2.putText(
            frame,
            f"Detection: {detection_time:.2f} ms",
            (20,60),
            cv2.FONT_HERSHEY_COMPLEX,
            0.7,
            (0,255,0),
            1
        )

        cv2.imshow("Detection Preformance", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    cap.release()
    cv2.destroyAllWindows()


        



