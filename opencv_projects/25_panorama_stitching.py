# Problem: Stitch two images into a panorama.
import cv2
images = [cv2.imread("img1.jpg"), cv2.imread("img2.jpg")]
stitcher = cv2.Stitcher.create()
status, result = stitcher.stitch(images)
if status == cv2.Stitcher_OK:
    cv2.imwrite("panorama.jpg", result)
