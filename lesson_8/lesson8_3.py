import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Camera is not opened.")
    exit(1)


try:
    while True:
        ret, frame = cap.read()

        if not ret:
            break

        # Resized image frame
        resized_image = cv2.resize(
            frame,
            None,
            fx=0.5,
            fy=0.5,
            interpolation=cv2.INTER_AREA
        )

        cv2.imshow("Original Image", frame)
        cv2.imshow("Resized Image", resized_image)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    cap.release()
    cv2.destroyAllWindows()