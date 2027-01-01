import numpy as np

pixels = np.array(
    [50, 100, 150, 200],
    dtype=np.float32
)

mean = np.mean(pixels)
std = np.std(pixels)

# Prevent division by zero
epsilon = 1e-8

standardized = ( pixels - mean ) / ( std + epsilon )

print("Original: ", pixels)
print("Mean: ", mean)
print("Standard Deviation: ", std)

print("Standardized: ", standardized)
print("New Mean: ", standardized.mean())
print("New Standard: ", standardized.std())