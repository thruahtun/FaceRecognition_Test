import cv2
from pathlib import Path

path = Path(__file__).parent.parent / "images" / "face_test.jpg"

image = cv2.imread(str(path))

if image is None:
    print("Error: Image is not found")
    exit(1)

crop_image = image[50:250, 100:300]

if crop_image.size == 0:
    print("Error: Invalid crop region")
    exit(1)

print("Original Image Shape is ", image.shape)
print("Cropped Image Shape is ", crop_image.shape)

cv2.imshow("Original Image is ", image)
cv2.imshow("Cropped Image is", crop_image)

cv2.waitKey(0)
cv2.destroyAllWindows()