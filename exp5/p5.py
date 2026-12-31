import os

import cv2
import numpy as np


def analyze_histogram(image):
    """Analyze and display an image histogram for each BGR color channel."""
    if len(image.shape) == 2:
        channels = [("Gray", image)]
    else:
        channels = [
            ("Blue", image[:, :, 0]),
            ("Green", image[:, :, 1]),
            ("Red", image[:, :, 2]),
        ]

    for name, channel in channels:
        histogram = cv2.calcHist([channel], [0], None, [256], [0, 256])
        nonzero_values = np.flatnonzero(histogram)

        if len(nonzero_values) == 0:
            minimum = maximum = mean = 0
        else:
            minimum = int(nonzero_values[0])
            maximum = int(nonzero_values[-1])
            mean = float(np.average(np.arange(256), weights=histogram.ravel()))

        print("{}: minimum level = {}, maximum level = {}, mean level = {:.2f}".format(
            name, minimum, maximum, mean
        ))

        graph = np.full((300, 512, 3), 255, dtype=np.uint8)
        normalized = cv2.normalize(histogram, None, 0, 300, cv2.NORM_MINMAX)
        color = (
            (255, 255, 255) if name == "Gray" else
            (255, 0, 0) if name == "Blue" else
            (0, 255, 0) if name == "Green" else
            (0, 0, 255)
        )
        for i in range(256):
            cv2.line(
                graph,
                (2 * i, 300),
                (2 * i, 300 - int(normalized.ravel()[i])),
                color,
                2,
            )
        cv2.imwrite(
            os.path.join(base_dir, "{}_histogram.jpg".format(name.lower())),
            graph,
        )
        cv2.imshow("5 - {} Histogram".format(name), graph)


base_dir = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(base_dir, "input.jpg")

image = cv2.imread(image_path)
if image is None:
    raise SystemExit("Image not found: {}".format(image_path))

analyze_histogram(image)
cv2.imshow("5 - Original Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
