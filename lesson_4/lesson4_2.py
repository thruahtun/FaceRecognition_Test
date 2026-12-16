import cv2
from pathlib import Path


path = Path(__file__).parent.parent / "images" / "face_test.jpg"

image = cv2.imread(str(path))

if image is None:
    print("Error: Image is not found.")
    exit(1)

# Boundaries Box Coordinates
x = 100
y = 50
w = 200
h = 200

height , width = image.shape[:2]

if x + w > width or y + h > height :
    print("Boundary Box exceeds image size")
    exit(1)

# Crop ROI 
face = image[y:y+h, x:x+w].copy()

display = image.copy()

cv2.rectangle(display,(x,y), (x+w-1, y+h-1), (0,255,0), 2)

cv2.putText(display, "Face ROI", (x, max(20,y-10)), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2 )

cv2.imshow("Bounding Box", display)
cv2.imshow("Cropped Face", face)

cv2.waitKey(0)
cv2.destroyAllWindows()