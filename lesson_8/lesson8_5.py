import cv2
import time

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Camera is not opened.")
    exit(1)

previous_time = time.perf_counter()
fps = 0.0

try:
    while True:
        ret , frame = cap. read()

        if not ret:
            break

        # Calculated elapsed Time
        current_time = time.perf_counter()
        elapsed_time = current_time - previous_time

        # Calculated FPS
        if elapsed_time > 0:
            fps = 1.0 / elapsed_time

        previous_time = current_time

        #Display FPS
        cv2.putText(
            frame,
            f"FPS: {fps:.2f}",
            (20,40),
            cv2.FONT_HERSHEY_COMPLEX,
            1,
            (0,255,0),
            2
        )

        cv2.imshow("FPS rate", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    cap.release()
    cv2.destroyAllWindows()


