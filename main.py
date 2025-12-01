import cv2
import numpy as np

img = cv2.imread("image.jpg")
annotated = img.copy()


start = (60, 40)
end = (260, 180)
cv2.rectangle(annotated, start, end, (0, 255, 0), 2)


center = (350, 150)
radius = 50
cv2.circle(annotated, center, radius, (255, 0, 0), 2)


p1 = np.array([60, 40])
p2 = np.array([260, 180])
dist = int(np.linalg.norm(p2 - p1))

cv2.line(annotated, tuple(p1), tuple(p2), (0, 0, 255), 2)

cv2.putText(
    annotated,
    f"Distance: {dist}px",
    (p1[0], p1[1] - 10),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.7,
    (0, 0, 255),
    2
)


cv2.imshow("Original", img)
cv2.imshow("Annotated", annotated)
cv2.waitKey(0)
cv2.destroyAllWindows()
