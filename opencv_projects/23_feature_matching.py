# Problem: Match features between two images.
import cv2
image1 = cv2.imread("image1.jpg")
image2 = cv2.imread("image2.jpg")
if image1 is not None and image2 is not None:
    orb = cv2.ORB_create()
    kp1, des1 = orb.detectAndCompute(image1, None)
    kp2, des2 = orb.detectAndCompute(image2, None)
    print(len(kp1), len(kp2))
