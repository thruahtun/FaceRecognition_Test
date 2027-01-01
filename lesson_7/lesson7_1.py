import cv2

# Open webcam
cap = cv2.VideoCapture(0)

# Check camera
if not cap.isOpened():
    print("Error: Camera is not opened.")
    exit()

print("Camera start opend successfully.")

# Read video frames
while True:
    ret, frame = cap.read()

    if not ret:
        print("Error: Camera cannot receive frame.")
        break

    #  display webcam
    cv2.imshow("My webcam: ", frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release camera
cap.release()