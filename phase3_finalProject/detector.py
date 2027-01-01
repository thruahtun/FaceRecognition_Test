import cv2
from pathlib import Path
from urllib.request import urlopen


from config import (
    CASCADE_PATH,CASCADE_URL,
)

def ensure_classifier() -> Path:
    """Download the official Haar XML file if it is not already present."""
    CASCADE_PATH.parent.mkdir(parents=True, exist_ok=True)

    if not CASCADE_PATH.exists() or CASCADE_PATH.stat().st_size == 0:
        print("Haar Cascade XML not found. Downloading from OpenCV...")
        try:
            with urlopen(CASCADE_URL, timeout=20) as response:
                data = response.read()
            if not data.lstrip().startswith(b"<?xml"):
                raise RuntimeError("Downloaded classifier does not look like XML.")
            CASCADE_PATH.write_bytes(data)
        except Exception as exc:
            raise RuntimeError(
                "Could not download the Haar Cascade XML. Check your internet "
                "connection, then run the program again."
            ) from exc

    return CASCADE_PATH


class FaceDetector:

    def __init__(self):
        # CascadeClassifier is available in standard OpenCV 4.x builds.
        if not hasattr(cv2, "CascadeClassifier"):
            raise RuntimeError(
                f"Your cv2 build ({cv2.__version__}) does not expose "
                "CascadeClassifier. Create a clean environment and install "
                "`opencv-python` (not a conflicting package named `cv2`)."
            )

        cascade_file = ensure_classifier()
        self.classifier = cv2.CascadeClassifier(str(cascade_file))

        if self.classifier.empty():
            raise RuntimeError(
                f"OpenCV could not load the classifier: {cascade_file}"
            )

    def detect(self, frame):
        gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        gray = cv2.equalizeHist(gray)

        faces = self.classifier.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30,30)
        )

        return faces