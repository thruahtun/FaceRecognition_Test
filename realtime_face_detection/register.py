import face_recognition
from database import create_database, save_faces
from pathlib import Path

path = Path(__file__).resolve().parent.parent

def register_face(student_id, name, image_path):

    image = face_recognition.load_image_file(image_path)

    location = face_recognition.face_locations(image)

    if len(location) != 1:
        print("Image must contain exactly one face.")
        return


    

    embeddings = face_recognition.face_encodings(
        image,
        location
    )



    if not embeddings:
        print("Embedding Extraction Failed")
        return

    save_faces(
        student_id,
        name,
        embeddings[0]
    )

    print(f"{name} registered successfully")


if __name__ == "__main__":
    create_database()

    register_face(
        "STOO1",
        "Student A",
        f"{path}/known_faces/student_2.png"
    )

    register_face(
        "STOO2",
        "Student B",
        f"{path}/known_faces/student_1.jpg"
    )




    

