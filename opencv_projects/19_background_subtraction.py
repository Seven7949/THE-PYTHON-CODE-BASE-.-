# Problem: Subtract the background from a video frame.
import cv2
cap = cv2.VideoCapture(0)
back_sub = cv2.createBackgroundSubtractorMOG2()
while True:
    ret, frame = cap.read()
    if not ret:
        break
    mask = back_sub.apply(frame)
    cv2.imshow("Mask", mask)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
cap.release()
cv2.destroyAllWindows()
