import cv2 as cv
import numpy as np

img = cv.imread('images/apple.png',0)
ret,thresh = cv.threshold(img,127,255,0)
contours,hierarchy = cv.findContours(thresh, 1, 2)
cnt = contours[0]
height, width = img.shape[:2]

cv.imshow("img", img)
cv.waitKey(0)

blank_canvas = np.zeros((height, width, 3), dtype=np.uint8)
cv.drawContours(blank_canvas, [cnt], -1, (0, 255, 0), 2)
cv.imshow("dp", blank_canvas)
cv.waitKey(0)

hull = cv.convexHull(cnt)

blank_canvas2 = np.zeros((height, width, 3), dtype=np.uint8)
cv.drawContours(blank_canvas2, [hull], -1, (0, 255, 0), 2)

cv.imshow('Green on Black', blank_canvas2)
cv.waitKey(0)