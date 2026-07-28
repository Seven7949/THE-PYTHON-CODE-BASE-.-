# Problem: Detect faces in an image using Haar cascades.
import cv2
image = cv2.imread("image.jpg")
if image is not None:
    detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    faces = detector.detectMultiScale(gray, 1.3, 5)
    print(len(faces))
