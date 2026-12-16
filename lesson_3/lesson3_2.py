import cv2

image = cv2.imread("images/face_test.jpg")

rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

cv2.imshow("BGR Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()


