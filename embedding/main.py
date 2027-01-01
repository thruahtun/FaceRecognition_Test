import numpy as np
from embedding_utils import compare_embeddings

student_a = np.array(
    [0.10, 0.20, 0.30, 0.40],
    dtype=np.float32
)

student_a_photo2 = np.array(
    [0.11, 0.21, 0.29, 0.41],
    dtype=np.float32
)

student_b = np.array(
    [0.80, 0.70, 0.10, 0.20],
    dtype=np.float32
)

print("Student A vs Student A Photo 2")
compare_embeddings(student_a, student_a_photo2)

print("\nStudent A vs Student B")
compare_embeddings(student_a, student_b)

np.save("Student_a.npy", student_a)
np.save("Student_b.npy", student_b)

print("\nEmbeddings saved successfully.")