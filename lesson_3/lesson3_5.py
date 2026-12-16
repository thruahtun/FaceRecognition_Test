import cv2
from pathlib import Path

path = Path(__file__).parent.parent / "images" / "face_test.jpg"

image = cv2.imread(str(path))

if image is None:
    print("Image is not found or unable to load.")
    exit(1)



# resized 50%
small = cv2.resize(image, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)

# resized 200%
large = cv2.resize(image, None, fx=2, fy=2, interpolation=cv2.INTER_LINEAR)

cv2.imshow("Original Image Shape is", image.shape)
cv2.imshow("Small Image Shape is", small.shape)
cv2.imshow("Large Image Shape is", large.shape)


cv2.imshow("Original Image", image)
cv2.imshow("Small Image", small)
cv2.imshow("Large Image", large)

cv2.waitKey(0)
cv2.destroyAllWindows()
