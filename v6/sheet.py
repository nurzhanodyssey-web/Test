"""contact sheet: python3 v6/sheet.py dir out.jpg cols width f f f ..."""
import sys
import cv2
import numpy as np
d, out, cols, w = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
C = []
for f in sys.argv[5:]:
    im = cv2.imread(f"{d}/{int(f):04d}.png")
    if im is None:
        im = np.zeros((9 * w // 16, w, 3), np.uint8)
    im = cv2.resize(im, (w, 9 * w // 16), interpolation=cv2.INTER_AREA)
    cv2.putText(im, f, (6, 18), 0, 0.5, (255, 0, 255), 1, cv2.LINE_AA)
    C.append(im)
while len(C) % cols:
    C.append(np.zeros_like(C[0]))
cv2.imwrite(out, np.vstack([np.hstack(C[i:i + cols]) for i in range(0, len(C), cols)]), [1, 88])
