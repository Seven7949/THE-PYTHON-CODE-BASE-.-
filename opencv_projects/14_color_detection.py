# Problem: Detect a specific color range in an image.
import cv2
import numpy as np
image = cv2.imread("image.jpg")
if image is not None:
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, np.array([0, 50, 50]), np.array([10, 255, 255]))
    cv2.imwrite("color_mask.jpg", mask)
