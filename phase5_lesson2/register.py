import argparse
import face_recognition

from pathlib import Path

from config import BASE_DIR
from database import create_database
from embedding import (
    create_embedding_table,
    save_embedding
)


def register_images(student_id, image_paths):

    count = 0

    for image_path in image_paths:

        path = Path(image_path).expanduser()

        if not path.is_absolute():
            path = BASE_DIR / path

        if not path.is_file():
            print(f"Image not found: {path}")
            continue

        image = face_recognition.load_image_file(
            str(path)
        )

        locations = face_recognition.face_locations(
            image,
            model="hog"
        )

        if len(locations) != 1:

            print(f"Skipped {path.name}: expected one face.")
            continue

        embeddings = face_recognition.face_encodings(
            image,
            locations
        )

        if len(embeddings) != 1:
            continue

        save_embedding(
            student_id,
            embeddings[0]
        )

        count += 1

        print(f"Saved: {path.name}")

    print(f"Registered {count} embeddings.")


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument("student_id")

    parser.add_argument(
        "images",
        nargs="+"
    )

    parser.add_argument(
        "--consent",
        action="store_true"
    )

    args = parser.parse_args()

    if not args.consent:
        parser.error("Participant consent is required.")

    create_database()
    create_embedding_table()

    register_images(
        args.student_id,
        args.images
    )