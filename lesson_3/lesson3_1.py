import numpy as np
import cv2


image = cv2.imread("images/test_1.png")

if image is not None:
    Height, Width, Channels = image.shape
    print("Image Width is " , Width)
    print("Image Height is" , Height)
    print("Image Channels is ", Channels)
    print("Total Pixels in Image is", image.size)

    cv2.imshow("Image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else: 
    print("Error: Image not found or unable to load.")
