# Problem: Apply Gaussian blur to an image.
import cv2
image = cv2.imread("image.jpg")
if image is not None:
    blurred = cv2.GaussianBlur(image, (9, 9), 0)
    cv2.imwrite("blurred_image.jpg", blurred)
