# Problem: Resize an image to a new dimension.
import cv2
image = cv2.imread("image.jpg")
if image is not None:
    resized = cv2.resize(image, (400, 300))
    cv2.imwrite("resized_image.jpg", resized)
