import numpy as np

from database import (
    create_database,
    save_face,
    load_faces
)

from matcher import recognize_face


create_database()

rng = np.random.default_rng(42)

# Simulated face embeddings
face_a = rng.random(128).astype(np.float32)
face_b = rng.random(128).astype(np.float32)

# Register students only if not registered
existing_ids = {
    face["student_id"]
    for face in load_faces()
}

if "ST001" not in existing_ids:
    save_face("ST001", "Aung Aung", face_a)

if "ST002" not in existing_ids:
    save_face("ST002", "Su Su", face_b)

# Load registered faces
known_faces = load_faces()

# Simulate a new capture of Student A
query_embedding = face_a + rng.normal(
    0, 0.01, 128
).astype(np.float32)

student_id, name, score = recognize_face(
    query_embedding,
    known_faces,
    threshold=0.8
)

print("Student ID:", student_id)
print("Name:", name)
print("Similarity:", round(score, 4))
