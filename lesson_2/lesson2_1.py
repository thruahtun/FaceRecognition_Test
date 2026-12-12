import numpy as np
import cv2

image = np.zeros((300,400), dtype = np.uint8 )

print("Image shape is", image.shape)
print("Image Height is", image.shape[0])
print("Image Width is", image.shape[1])
print("Total Pixels in Image is", image.size)

cv2.imshow("Black Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()