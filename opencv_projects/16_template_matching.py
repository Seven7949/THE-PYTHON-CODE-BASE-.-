# Problem: Match a template inside an image.
import cv2
image = cv2.imread("image.jpg")
if image is not None:
    template = cv2.imread("template.jpg")
    if template is not None:
        result = cv2.matchTemplate(image, template, cv2.TM_CCOEFF_NORMED)
        print(result.max())
