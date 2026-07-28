# Problem: Create Gaussian and Laplacian pyramids from an image.
import cv2
image = cv2.imread("image.jpg")
if image is not None:
    pyr = [image]
    for _ in range(3):
        pyr.append(cv2.pyrDown(pyr[-1]))
    print(len(pyr))
