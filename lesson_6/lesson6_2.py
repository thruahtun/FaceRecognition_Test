import numpy as np

image = np.zeros(
    (160, 160, 3),
    dtype=np.float32
)

batch = np.expand_dims(image, axis=0)


print("Image shape is: ", image.shape)
print("Batch Image shape is: ", batch.shape)