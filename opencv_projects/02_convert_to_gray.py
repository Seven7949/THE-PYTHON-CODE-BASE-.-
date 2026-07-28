# Problem: Convert an image to grayscale.
import cv2
image = cv2.imread("image.jpg")
if image is not None:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imwrite("gray_image.jpg", gray)
