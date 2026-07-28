# Problem: Draw a rectangle over an image.
import cv2
image = cv2.imread("image.jpg")
if image is not None:
    cv2.rectangle(image, (50, 50), (200, 200), (0, 255, 0), 3)
    cv2.imwrite("rectangle_image.jpg", image)
