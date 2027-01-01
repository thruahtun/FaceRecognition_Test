import cv2

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 
    "haarcascade_frontalface_default.xml"
)

if face_cascade.empty():
    print("Error: Classifier is not loaded.")
    exit(1)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Camera is not opened.")
    exit(1)

try:

    while True:

        ret,frame = cap.read()

        if not ret:
            break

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

        display = frame.copy()

        if len(faces) > 0 :
            x, y, w, h = max(
                faces,
                key=lambda face: face[2] * face[3]
            )

            face_roi = frame[y : y+h, x : x+w]

            if face_roi.size > 0:
                resized_image = cv2.resize(
                    face_roi,
                    (160, 160)
                )

                cv2.imshow("Face ROI", resized_image)

        else:
            blank = frame[:160, :160].copy()
            blank[:] = 0
            cv2.imshow("Face ROI", blank)


        for (x, y, w, h) in faces:
            cv2.rectangle(
                display,
                (x,y),
                (x+w, y+h),
                (0, 255, 0),
                2
            )

        cv2.imshow("Live detection", display)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break


finally:
    cap.release()
    cv2.destroyAllWindows()
    