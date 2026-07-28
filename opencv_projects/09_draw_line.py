# Problem: Draw a line over an image.
import cv2
image = cv2.imread("image.jpg")
if image is not None:
    cv2.line(image, (10, 10), (300, 300), (0, 0, 255), 3)
    cv2.imwrite("line_image.jpg", image)
