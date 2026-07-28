# Problem: Segment an image into foreground and background.
import cv2
import numpy as np
image = cv2.imread("image.jpg")
if image is not None:
    mask = np.zeros(image.shape[:2], dtype=np.uint8)
    mask[50:200, 50:200] = 255
    result = cv2.bitwise_and(image, image, mask=mask)
    cv2.imwrite("segmented.jpg", result)
