import cv2 as cv
import numpy as np

img = cv.imread('images/apple.png', 0) # loads image in grayscale
ret, thresh = cv.threshold(img, 127, 255, 0)
contours, hierarchy = cv.findContours(thresh, 1, 2)

cnt = contours[0]
leaf = contours[1]
height, width = img.shape[:2]

img_color = cv.cvtColor(img, cv.COLOR_GRAY2BGR)
x, y, w, h = cv.boundingRect(cnt)
cv.rectangle(img_color, (x, y), (x + w, y + h), (0, 255, 0), 2)
cv.imshow("rectangle", img_color)
cv.waitKey(0)

blank_canvas = np.zeros((height, width, 3), dtype=np.uint8)
cv.drawContours(blank_canvas, [leaf], -1, (0, 255, 0), 2)
cv.drawContours(blank_canvas, [cnt], -1, (0, 255, 0), 2)
cv.imshow("dp", blank_canvas)
cv.waitKey(0)

rect = cv.minAreaRect(leaf)
box = cv.boxPoints(rect)
box = np.intp(box)
blank_canvas = cv.drawContours(blank_canvas,[box],0,(0,0,255),2)
cv.imshow("dp", blank_canvas)
cv.waitKey(0)

cv.destroyAllWindows()