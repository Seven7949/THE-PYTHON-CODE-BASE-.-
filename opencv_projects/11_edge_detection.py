# Problem: Detect edges in an image using Canny.
import cv2
image = cv2.imread("image.jpg")
if image is not None:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)
    cv2.imwrite("edges.jpg", edges)
