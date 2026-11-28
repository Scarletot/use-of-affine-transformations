import cv2
import numpy as np

width, height = 960, 540
angle = np.radians(10 * (2 + 1))
canvas = np.zeros((height, width, 3), dtype=np.uint8)

with open("DS2.txt") as file:
    for line in file:
        if not line.strip():
            continue
        x, y = map(int, line.split())
        x_new = round((x - 480) * np.cos(angle) - (y - 480) * np.sin(angle) + 480)
        y_new = round((x - 480) * np.sin(angle) + (y - 480) * np.cos(angle) + 480)

        if 0 <= x_new < width and 0 <= y_new < height:
            canvas[height - 1 - y_new, x_new] = (255, 0, 0)

cv2.imwrite("result.png", canvas)
cv2.imshow("Pixels", canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()