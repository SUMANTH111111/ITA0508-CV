import sys

import cv2


source = sys.argv[1] if len(sys.argv) > 1 else 0
capture = cv2.VideoCapture(source)
if not capture.isOpened():
    raise SystemExit("Could not open video source: {}".format(source))

mode = "normal"
mode_delays = {"slow": 100, "normal": 30, "fast": 1}

print("Keys: s = slow, n = normal, f = fast, q = quit")

while True:
    ret, frame = capture.read()
    if not ret:
        capture.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    cv2.imshow("7 - Captured Video ({} motion)".format(mode), frame)
    key = cv2.waitKey(mode_delays[mode]) & 0xFF

    if key == ord("q"):
        break
    if key == ord("s"):
        mode = "slow"
    elif key == ord("n"):
        mode = "normal"
    elif key == ord("f"):
        mode = "fast"

capture.release()
cv2.destroyAllWindows()
