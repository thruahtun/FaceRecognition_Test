import numpy as np
import cv2

from pathlib import Path

path = Path(__file__).resolve().parent.parent / "images" / "face_test.jpg"

# Read the image
image = cv2.imread(str(path))

#  Check the image exist or not
if image is None:
    print("Error: Image is not found.")
    exit(1)


# Normalized Image
normalized_image = image.astype(np.float32) / 255.0

# Original Information
print("Original Image shape is", image.shape)
print("Original Image data type is", image.dtype)
print("Original Min is ", image.min())
print("Original Max is ", image.max())

# Normalized Image information
print("Normalized Iamge shape is", normalized_image.shape)
print("Normalized Image data type is", normalized_image.dtype)
print("Normalized Image Min is ", normalized_image.min())
print("Normalized Image Max is ", normalized_image.max())

# Display Image
cv2.imshow("Originale image" , image)
cv2.imshow("Normalized image", normalized_image)

cv2.waitKey(0)
cv2.destroyAllWindows()