import numpy as np
from pathlib import Path
import cv2

#  Read Original Image
path = Path(__file__).parent.parent / "images" / "face_test.jpg"

image = cv2.imread(str(path))

if image is None:
    print("Error: Image is not found")
    exit(1)


# Select Face Region
x, y, w, h = cv2.selectROI(
    "Select ROI",
    image,
    showCrosshair=True,
    fromCenter=False
)

cv2.destroyAllWindows()

if w == 0 or h == 0 :
    print("No face selected.")
    exit(1)

# Cropped face Image
cropped_image = image[y:y+h, x:x+w]

# Resized Image
resized_image = cv2.resize(
    cropped_image,
    (160, 160),
    interpolation=cv2.INTER_LINEAR
)

# Convert BGR2RGB
rgb_image = cv2.cvtColor(
    resized_image,
    cv2.COLOR_BGR2RGB
)

# Convert Data type
float_image = rgb_image.astype(np.float32)

# Normalized
normalized_image = float_image / 255.0

batch = np.expand_dims(
    normalized_image,
    axis=0
)

print("Original Shape:", image.shape)
print("Cropped Shape:", cropped_image.shape)
print("Resized Shape:", resized_image.shape)
print("RGB Shape:", rgb_image.shape)

print("Normalized Shape:", normalized_image.shape)
print("Normalized Type:", normalized_image.dtype)

print("Minimum:", normalized_image.min())
print("Maximum:", normalized_image.max())

print("Final Batch Shape:", batch.shape)

# Save Processed Data
save_image_loaction = path.parent / "face-input.jpg"
np.save(str(save_image_loaction), batch)
print("Saved: ", save_image_loaction)

# Display Results
print("Original: ", image)
print("Crop Image: ", cropped_image)
print("Resized Image: ", resized_image)

display = cv2.cvtColor(
    normalized_image,
    cv2.COLOR_RGB2BGR
)

cv2.imshow("Normalized Face", display)
cv2.waitKey(0)
cv2.destroyAllWindows()