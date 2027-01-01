import numpy as np

# Original Pixels Value
pixels = np.array(
    [0, 64, 128, 192, 255],
    dtype=np.uint8
)


# Convert Data type
float_pixels = pixels.astype(np.float32)

# Normalized
normalized = float_pixels / 255.0

# Display information
print("Original: ", pixels)
print("Original type: ", pixels.dtype)

print("Normalized: ", normalized)
print("Normalized type: ", normalized.dtype)

print("Minimum: ", normalized.min())
print("Maximum: ", normalized.max())