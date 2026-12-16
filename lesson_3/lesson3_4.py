import cv2
from pathlib import Path

path = Path(__file__).parent.parent / "images" / "face_test.jpg"

image = cv2.imread(str(path))

if image is None:
    print("Error: Image not found or unable to load.")
    exit(1)


resized_image = cv2.resize(image, (400,300))

print("Original Image shape is", image.shape)
print("Resized Image shape is", resized_image.shape)

cv2.imshow("Original Image", image)
cv2.imshow("Resized Image", resized_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
