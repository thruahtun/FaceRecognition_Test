import cv2
from pathlib import Path

path = Path(__file__).parent.parent / "images" / "face_test.jpg"

image = cv2.imread(str(path))

if image is None:
    print("Error: Image not found or unable to load.")
    exit(1)

# BGR to RGB
rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# resized image
resized_image = cv2.resize(rgb_image, (160,160), interpolation=cv2.INTER_AREA)

print("Original Image shape is", image.shape)
print("Resized Image shape is", resized_image.shape)
print("Data type is", resized_image.dtype)


display_image = cv2.cvtColor(resized_image, cv2.COLOR_RGB2BGR)
cv2.imshow("Original Image", image)
cv2.imshow("Resized Image", display_image)
cv2.waitKey(0)
cv2.destroyAllWindows()