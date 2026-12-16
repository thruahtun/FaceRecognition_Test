import cv2

image = cv2.imread("images/face_test.jpg")

if image is not None:
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


    cv2.imshow("Gray Image", gray_image)
    cv2.imshow("Original Image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Error: Image not found or unable to load.")
