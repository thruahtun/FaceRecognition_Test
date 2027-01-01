import cv2
from pathlib import Path

# Load Harr Cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 
    "haarcascade_frontalface_default.xml"
)

# Check classifier
if face_cascade.empty():
    print("Error: Classifier loading failed.")
    exit(1)

# Load group photo
path = Path(__file__).resolve().parent.parent / "images" / "group.png"

image = cv2.imread(str(path))

if image is None:
    print("Error: Image is not found.")
    exit(1)

# Conert gray Scale
gray = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2GRAY
)

# Detect multiple face
faces = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,
    minNeighbors=5,
    minSize=(30,30)
)

# Draw all faces boxes
for i,(x,y,w,h) in enumerate(faces):

    cv2.rectangle(
        image,
        (x,y),
        (x + w, y + h),
        (0 , 255, 0),
        2
    )

    cv2.putText(
        image,
        f"Person {i + 1}",
        (x , y - 10),
        cv2.FONT_HERSHEY_COMPLEX,
        0.6,
        (0,255,0),
        2
    )


print("Detect Faces", len(faces))

cv2.imshow("Multiple Face Detection", image)
cv2.waitKey(0)
cv2.destroyAllWindows()



