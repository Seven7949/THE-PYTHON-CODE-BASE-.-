# Problem: Apply histogram equalization to improve contrast.
import cv2
image = cv2.imread("image.jpg")
if image is not None:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    equalized = cv2.equalizeHist(gray)
    cv2.imwrite("equalized.jpg", equalized)
