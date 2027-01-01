# import cv2
# import numpy as np

# from pathlib import Path

# path = Path(__file__).parent.parent / "images" / "face_test.jpg"

# image = cv2.imread(str(path))

# #  Check the image exist or not
# if image is None:
#     print("Error: Image is not found.")
#     exit(1)



import numpy as np

pixels = np.array(
    [50, 100, 150, 200],
    dtype=np.float32
)

min_value = pixels.min()
max_value = pixels.max()
if min_value == max_value:
    normalized = np.zeros.like(pixels)
else:
    normalized = (
        (pixels - min_value)
        / (max_value - min_value)
    )

print("Original", pixels)
print("Minimum", min_value)
print("Maximum", max_value)
print("Normalized", normalized)
