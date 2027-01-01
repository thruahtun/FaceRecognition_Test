import cv2
from datetime import datetime

def draw_faces(frame, faces):
    for index, (x,y,w,h) in enumerate(faces, start=1):
        cv2.rectangle(
            frame,
            (x,y),
            (x+w, y+h),
            (0,255,0),
            2
        )

        cv2.putText(
            frame, f"Face {index}", (x, max(y - 10, 20)),
            cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 0), 2
        )
    cv2.putText(
        frame, f"Faces detected: {len(faces)}", (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2
    )
    return frame

def save_faces_crop(frame,faces,output_dir: dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    save_path = []

    for index, (x,y,w,h) in enumerate(faces, start=1):
        face_roi = frame[y:y+h, x:x+w]
        timestamp = datetime.now().strftime("%Y%m%d_#H%M%S_%f")
        output_path = output_dir / f"face_{timestamp}_{index}.jpg"

        if face_roi.size:
            cv2.imwrite(str(output_path),face_roi)
            save_path.append(output_path)

    return save_path