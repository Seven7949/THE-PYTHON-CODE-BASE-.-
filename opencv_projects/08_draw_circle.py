# Problem: Draw a circle over an image.
import cv2
image = cv2.imread("image.jpg")
if image is not None:
    cv2.circle(image, (150, 150), 60, (255, 0, 0), 3)
    cv2.imwrite("circle_image.jpg", image)
