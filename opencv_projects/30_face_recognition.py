# Problem: Recognize a face by comparing against a known image.
import cv2
image = cv2.imread("known.jpg")
if image is not None:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    print(gray.shape)
#wirking on it 
