import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Cannot camera opened.")
    exit(1)

# GET camrea properties
width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
fps = cap.get(cv2.CAP_PROP_FPS)

print("Camera Inforamtion")
print("__________________")
print("Width: ", width)
print("Height: ", height)
print("FPS: ", fps)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    cv2.imshow("Camera information", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()