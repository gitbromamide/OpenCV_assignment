import numpy as np
import cv2 as cv

img = cv.imread('images/category.jpg')
assert img is not None, "file could not be read, check with os.path.exists()"

res1 = cv.resize(img,None,fx=2, fy=2, interpolation = cv.INTER_CUBIC)

#OR

height, width = img.shape[:2]
print(img.shape)
res2 = cv.resize(img,(2*width, 2*height), interpolation = cv.INTER_CUBIC)
cv.imshow("Scaling1", img)
k = cv.waitKey(0)
cv.imshow("Scaling2", res1)
k = cv.waitKey(0)
cv.imshow("Scaling3", res2)
k = cv.waitKey(0)

print(img.shape)
print(res1.shape)
print(res2.shape)
