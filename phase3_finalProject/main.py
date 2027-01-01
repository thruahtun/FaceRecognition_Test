import cv2
from detector import FaceDetector
from utils import draw_faces,save_faces_crop
from config import (
    CAMERA_INDEX, FRAME_WIDTH, FRAME_HEIGHT,
    WINDOW_NAME, CAPTURE_DIR
)

def main():

    detect = FaceDetector()

    camera = cv2.VideoCapture(CAMERA_INDEX)

    if not camera.isOpened():
        raise RuntimeError("Could not open this camera . Should the check your camera.")

    camera.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT,FRAME_HEIGHT)

    print("Camera Started")
    print("Press Q to quit , and Press S to save crop")

    try:

        while True:

            success, frame = camera.read()

            if not success:
                print("Could not read a frame from the camera.")
                break

            faces = detect.detect(frame)

            display_frame = draw_faces(frame.copy(),faces)

            cv2.imshow(WINDOW_NAME, display_frame)
            key = cv2.waitKey(1) & 0xFF

            if key == ord("s"):
                saved = save_faces_crop(frame, faces, CAPTURE_DIR)
                print(f"Saved {len(saved)} face image(s).")
            elif key == ord("q"):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()
        print("Camera stopped. Resources released.")

if __name__ == "__main__":
    main()

            

            