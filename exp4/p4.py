import os

import cv2


base_dir = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(base_dir, "input.jpg")

image = cv2.imread(image_path)
if image is None:
    raise SystemExit("Image not found: {}".format(image_path))

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
equalized = cv2.equalizeHist(gray)

cv2.imshow("4 - Original", gray)
cv2.imshow("4 - Histogram Equalized", equalized)
cv2.imshow("4 - Comparison", cv2.hconcat([gray, equalized]))

cv2.imwrite(os.path.join(base_dir, "histogram_equalized.jpg"), equalized)
cv2.waitKey(0)
cv2.destroyAllWindows()
