import cv2
from pathlib import Path

# Step1: Load Haar Cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 
    "haarcascade_frontalface_default.xml"
)


# Step2: Check classifier
if face_cascade.empty():
    print("Error: Face classifier is not loaded.")
    exit(1)

# Step3: Load Image
image_path = (
    Path(__file__).resolve().parent.parent / "images" / "face_test.jpg"
)

image = cv2.imread(str(image_path))

if image is None:
    print("Error: Image is not found.")
    exit()


# Step4: Convert BGR2GRAY
gray = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2GRAY
)

# Step5: Detect Face
faces = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,
    minNeighbors=5,
    minSize=(30,30)
)

# Step6: Drawing Bounding Box
for(x,y,w,h) in faces:
    cv2.rectangle(
        image,
        (x,y),
        (x + w, y + h),
        (0, 255, 0),
        2
    )

# Print Face Count
print("Faces Detected: ", len(faces))

# Display result
cv2.imshow("Face Detection", image)

cv2.waitKey(0)
cv2.destroyAllWindows()