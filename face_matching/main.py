import numpy as np
from database import known_faces
from matcher import match_face


input_face = np.array([0.13, 0.44, 0.79])

name, distance = match_face(
    input_face,
    known_faces,
    threshold=0.3
)

print("Recognition Result")
print("__________________")
print("Name: ", name)
print("Distance: ", round(distance, 4))