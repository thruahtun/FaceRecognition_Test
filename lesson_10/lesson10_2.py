import cv2

# load Classifier
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 
    "haarcascade_frontalface_default.xml"
)

if face_cascade.empty():
    print("Error: Classifier is not loaded.")
    exit(1)


# Open Camera

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Camera is not opened.")
    exit(1)

try:

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame = cv2.flip(frame, 1)

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30,30)
        )

        for i , (x,y,w,h) in enumerate(faces, start=1):

            cv2.rectangle(
                frame,
                (x,y),
                (x + w, y + h),
                (0,255,0),
                2
            )

            cv2.putText(
                frame,
                f"Faces: {i}",
                (x, max(y, y-20)),
                cv2.FONT_HERSHEY_COMPLEX,
                0.7,
                (0,255,0),
                2
            )

        cv2.putText(
            frame,
            f"Total Faces {len(faces)}",
            (20,30),
            cv2.FONT_HERSHEY_COMPLEX,
            0.7,
            (0,255,0),
            2
        )

        cv2.imshow("Face Detection Started", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    cap.release()
    cv2.destroyAllWindows()

    
