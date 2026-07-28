# Problem: Save webcam frames to a video file.
import cv2
cap = cv2.VideoCapture(0)
writer = cv2.VideoWriter("output.avi", cv2.VideoWriter_fourcc(*"MJPG"), 20.0, (640, 480))
while True:
    ret, frame = cap.read()
    if not ret:
        break
    writer.write(frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
cap.release()
writer.release()
