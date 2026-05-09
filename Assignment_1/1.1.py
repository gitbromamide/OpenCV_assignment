import cv2 as cv
import os
cwd = os.getcwd()
papa_dir = os.path.dirname(cwd)

nemo = cv.imread(os.path.join(papa_dir, "images/nemo0.jpg"))
nemo_grayscale = cv.cvtColor(nemo, cv.COLOR_BGR2GRAY)
_, nemo_blackandwhite = cv.threshold(nemo_grayscale, 127,                255,       cv.THRESH_BINARY) 
                                    #image           threshhold value.   max value

cv.imshow("Normal" ,nemo)
k = cv.waitKey(0)
cv.imshow("Gray", nemo_grayscale)
k = cv.waitKey(0)
cv.imshow("Black and White" ,nemo_blackandwhite)
k = cv.waitKey(0)

cv.imwrite("normal.jpg", nemo)
cv.imwrite("gray.jpg", nemo_grayscale)
cv.imwrite("blackandwhite.jpg", nemo_blackandwhite)

