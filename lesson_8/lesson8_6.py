import cv2
import time

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Camera is not opened.")
    exit(1)


# Step1: Request Camera resolution
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1200)

# Step2: Initialzied Settings

grayscale_mode = False
mirror_mode = False

fps = 0.0
frame_count = 0.0
start_time = time.perf_counter()

print("Video Processing System Start")
print("G: Gray Scale")
print("C: Color")
print("M: Mirror ON/OFF")
print("Q: Quit")

try:

    while True:

        # Step3: Read camera frame
        ret, frame = cap.read()

        if not ret:
            break

        # Step4: Resized Frame
        resized_frame = cv2.resize(
            frame,
            None,
            fx=0.5,
            fy=0.5,
            interpolation=cv2.INTER_AREA
        )

        # Step5: Mirror Mode
        if mirror_mode:
            frame = cv2.flip(frame,1)

        # Step6: Color Mode
        if grayscale_mode:

            gray = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2GRAY
            )

            # Convert for text display
            display = cv2.cvtColor(
                gray,
                cv2.COLOR_GRAY2BGR
            )

            mode = "GRAYSCALE"

        else:
            display = frame.copy()
            mode = "COLOR"

        # Step7: Calculate average FPS

        frame_count += 1
        current_time = time.perf_counter()
        elapsed_time = current_time - start_time

        if elapsed_time >= 1.0:
            fps = frame_count / elapsed_time

            frame_count = 0
            start_time = current_time


        # Step8: Get Frame resolution
        h,w = display.shape[:2]

        # Step9: Display Information

        cv2.putText(
            display,
            f"FPS: {fps:.2f}",
            (20,40),
            cv2.FONT_HERSHEY_COMPLEX,
            1,
            (0,255,0),
            2
        )

        cv2.putText(
            display,
            f"Size: {w} * {h}",
            (20,60),
            cv2.FONT_HERSHEY_COMPLEX,
            1,
            (0,255,0),
            2
        )

        cv2.putText(
            display,
            f"Mode: {mode}",
            (20,80),
            cv2.FONT_HERSHEY_COMPLEX,
            1,
            (0,255,0),
            2
        )

        # Step10: Show Processed Video
        cv2.imshow("Smart Attandance Video Processing", display)

        # Keyboard Control
        
        key = cv2.waitKey(1) & 0xFF

        if key == ord('g'):
            grayscale_mode = True
        elif key == ord('c'):
            grayscale_mode = False
        elif key == ord('m'):
            mirror_mode = not mirror_mode
        elif key == ord('q'):
            break


finally:
    cap.release()
    cv2.destroyAllWindows()     



