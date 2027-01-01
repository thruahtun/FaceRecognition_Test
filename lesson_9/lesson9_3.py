import cv2
from pathlib import Path

# Load Haar Cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 
    "haarcascade_frontalface_default.xml"
)

if face_cascade.empty():
    print("Error: Classifier is not Cascade.")
    exit(1)

# Load image
path = Path(__file__).resolve().parent.parent / "images" / "group.png"

image = cv2.imread(str(path))

if image is None:
    print("Error: Image is not found")
    exit(1)

# Convert Gray Scale
gray = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2GRAY
)

# Test 1
faces_1 = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.05,
    minNeighbors=3,
    minSize=(30,30)
)

# Test2
faces_2 = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,
    minNeighbors=5,
    minSize=(30,30)
)

# Test3
faces_3 = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.3,
    minNeighbors=8,
    minSize=(30,30)
)

print("Test 1 Faces:", len(faces_1))
print("Test 2 Faces:", len(faces_2))
print("Test 3 Faces:", len(faces_3))

results = [
    ("Test 1", faces_1),
    ("Test 2", faces_2),
    ("Test 3", faces_3)
]

for title, faces in results:

    output = image.copy()

    for (x,y,w,h) in faces:

        cv2.rectangle(
            output,
            (x,y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            output,
            f"Face: {title}",
            (x, y - 10),
            cv2.FONT_HERSHEY_COMPLEX,
            1,
            (0,255,0),
            2
        )

    cv2.imshow(title, output)

cv2.waitKey(0)
cv2.destroyAllWindows()
    