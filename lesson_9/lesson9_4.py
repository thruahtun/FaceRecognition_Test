import cv2

# Load haar Casacde Classifier
faces_csacade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 
    "haarcascade_frontalface_default.xml"
)

if faces_csacade.empty():
    print("Error: Classified is not loaded.")
    exit(1)

# open camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Camera is not opened.")
    exit(1)

print("Real Face detection started")

try:
    while True:

        ret , frame = cap.read()

        if not ret:
            break

        frame = cv2.flip(frame,1)


        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        faces = faces_csacade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30,30)
        )

        for (x, y, w, h) in faces:
            cv2.rectangle(
                frame,
                (x,y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

        cv2.imshow("Real Face Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    cap.release()
    cv2.destroyAllWindows() 