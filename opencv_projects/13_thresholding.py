# Problem: Apply thresholding to an image.
import cv2
image = cv2.imread("image.jpg")
if image is not None:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    cv2.imwrite("thresholded.jpg", thresh)
