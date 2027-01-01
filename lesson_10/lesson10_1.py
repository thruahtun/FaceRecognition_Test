import cv2
from pathlib import Path

# Load Cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 
    "haarcascade_frontalface_default.xml"
)

if face_cascade.empty():
    print("Error: Classifier is not loaded.")
    exit(1)

# Load Image
base_dir = Path(__file__).resolve().parent.parent
path = base_dir / "images" / "group.png"

image = cv2.imread(str(path))

if image is None:
    print('Error, Image is not found')
    exit(1)

# Convert Gray Scale
gray = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2GRAY
)

# Detect Multiple Faces
faces = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.3,
    minNeighbors=8,
    minSize=(30,30)
)

# Draw Boundary Boxes
for i, (x,y,w,h) in enumerate(faces, start=1):

    cv2.rectangle(
        image,
        (x,y),
        (x + w, y + h),
        (0,255,0),
        2
    )

    cv2.putText(
        image,
        f"Face {i}",
        (x, max(y, y - 20)),
        cv2.FONT_HERSHEY_COMPLEX,
        0.7,
        (0,255,0),
        2
    )


# Display Total Faces
cv2.putText(
    image,
    f"Total Faces {len(faces)}",
    (20,30),
    cv2.FONT_HERSHEY_COMPLEX,
    0.7,
    (0,255,0),
    2
)

print("Total Faces: ", len(faces))

cv2.imshow("Show Result: ", image)

cv2.waitKey(0)
cv2.destroyAllWindows()
