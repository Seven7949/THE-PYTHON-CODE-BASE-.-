# Problem: Crop a region of interest from an image.
import cv2
image = cv2.imread("image.jpg")
if image is not None:
    cropped = image[50:250, 100:300]
    cv2.imwrite("cropped_image.jpg", cropped)
