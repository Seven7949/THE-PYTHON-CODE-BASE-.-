# Problem: Flip an image horizontally.
import cv2
image = cv2.imread("image.jpg")
if image is not None:
    flipped = cv2.flip(image, 1)
    cv2.imwrite("flipped_image.jpg", flipped)
