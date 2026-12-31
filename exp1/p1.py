import cv2
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
img = cv2.imread(os.path.join(base_dir, "input.jpg"))
if img is None:
    raise SystemExit("Image not found")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.imshow("Original", img)
cv2.imshow("Grayscale", gray)
cv2.imwrite(os.path.join(base_dir, "gray.jpg"), gray)
cv2.waitKey(0)
cv2.destroyAllWindows()