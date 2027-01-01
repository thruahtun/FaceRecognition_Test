import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Camera is not opened.")
    exit(1)

# Get camera propeties
width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
fps = cap.get(cv2.CAP_PROP_FPS)

print("Height: ", height)
print("Width: ", width)
print("FPS: ", fps)

try:
    while True:
        ret, frame = cap.read()

        if not ret:
            break

        h,w = frame.shape[:2]

        cv2.putText(
            frame,
            f"Resolution: {w} x {h}",
            (20,40),
            cv2.FONT_HERSHEY_COMPLEX,
            0.8,
            (0,255,0),
            2
        )

        cv2.imshow("Video Properties", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    cap.release()
    cv2.destroyAllWindows()
