import cv2 as cv
import numpy as np

img = cv.imread('images/apple.png',0)
ret,thresh = cv.threshold(img,127,255,0)
contours,hierarchy = cv.findContours(thresh, 1, 2)
cnt = contours[0]
M = cv.moments(cnt)
cx = int(M['m10']/M['m00'])
cy = int(M['m01']/M['m00'])
area = cv.contourArea(cnt)
perimeter = cv.arcLength(cnt,True) # True for if it is closed, False if just a curve

epsilon = 0.1*perimeter
approx = cv.approxPolyDP(cnt,epsilon,True) # Used DP algorithm

print(cx)
print(cy)
print(area)
print(perimeter)
cv.imshow("img", img)
cv.waitKey(0)
cv.drawContours(img,contours,-1, 0, 3)
cv.imshow("dp", img)
cv.waitKey(0)

hull = cv.convexHull(cnt)
height, width = img.shape[:2]
blank_canvas = np.zeros((height, width, 3), dtype=np.uint8)
cv.drawContours(blank_canvas, hull, -1, (0, 255, 0), 2)

cv.imshow('Green on Black', blank_canvas)
cv.waitKey(0)