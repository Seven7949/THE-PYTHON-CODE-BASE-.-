# Problem: Write text on an image.
import cv2
image = cv2.imread("image.jpg")
if image is not None:
    cv2.putText(image, "OpenCV", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    cv2.imwrite("text_image.jpg", image)
