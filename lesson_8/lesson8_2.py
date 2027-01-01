import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Camera is not opened.")
    exit(1)

try:
    while True:
        ret , frame = cap.read()

        if not ret:
            break

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        # Display both frame

        cv2.imshow("Original Image: ", frame)
        cv2.imshow("Gray Image: ", gray)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
finally:
    cap.release()
    cv2.destroyAllWindows()