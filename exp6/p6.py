import os

import cv2
import numpy as np


base_dir = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(base_dir, "input.jpg")

image = cv2.imread(image_path)
if image is None:
    raise SystemExit("Image not found: {}".format(image_path))

kernel = np.ones((5, 5), np.uint8)
eroded = cv2.erode(image, kernel, iterations=1)

cv2.imshow("6 - Original", image)
cv2.imshow("6 - Eroded", eroded)
cv2.imwrite(os.path.join(base_dir, "eroded.jpg"), eroded)
cv2.waitKey(0)
cv2.destroyAllWindows()
