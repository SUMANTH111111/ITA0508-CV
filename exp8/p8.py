import os

import cv2
import numpy as np


base_dir = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(base_dir, "input.jpg")

image = cv2.imread(image_path)
if image is None:
    raise SystemExit("Image not found: {}".format(image_path))

kernel = np.ones((5, 5), np.uint8)
dilated = cv2.dilate(image, kernel, iterations=1)

cv2.imshow("8 - Original", image)
cv2.imshow("8 - Dilated", dilated)
cv2.imwrite(os.path.join(base_dir, "dilated.jpg"), dilated)
cv2.waitKey(0)
cv2.destroyAllWindows()
