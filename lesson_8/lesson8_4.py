import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: camera is not opened.")
    exit(1)

try:
    while True:
        ret , frame = cap.read()

        if not ret:
            break

        # flip horizontal
        mirror = cv2.flip(frame, 1)

        cv2.imshow("Originale Image", frame)
        cv2.imshow("Mirror Image", mirror)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    cap.release()
    cv2.destroyAllWindows()