# Problem: Rotate an image by 90 degrees.
import cv2
image = cv2.imread("image.jpg")
if image is not None:
    rotated = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
    cv2.imwrite("rotated_image.jpg", rotated)
