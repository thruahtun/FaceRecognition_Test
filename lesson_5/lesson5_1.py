import cv2

from pathlib import Path


path = Path(__file__).resolve().parent.parent / "images" / "face_test.jpg"

image = cv2.imread(str(path))

# Check image exist or not
if image is None:
    print("Error: Image is not found.")
    exit(1)


#  Select face region
x,y,w,h = cv2.selectROI(
    "Select Face",
    image,
    showCrosshair=True,
    fromCenter=False
)

cv2.destroyAllWindows()


# check width and height
if w == 0 or h == 0:
    print("No face region selected!")
    exit(1)

# Crop Face
face = image[y:y+h, x:x+w]


# Resized Image
resized_image = cv2.resize(face, (160,160), interpolation=cv2.INTER_LINEAR)

# convert BGR2RGB
rgb = cv2.cvtColor(resized_image, cv2.COLOR_BGR2RGB)

print("Original Image shape is ", image.shape)
print("Cropped Image shape is", face.shape)
print("Resized Image shape is", resized_image.shape)
print("RGB shape is", rgb.shape)
print("RGB dtype is", rgb.dtype)


#  save BGR image
save_path = path.parent/ "processed_face.jpg"
cv2.imwrite(str(save_path), resized_image)

# Display Image
cv2.imshow("Original Image", image)
cv2.imshow("Cropped Image", face)
cv2.imshow("Processed Image", resized_image)