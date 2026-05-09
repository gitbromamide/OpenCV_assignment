import numpy as np
import cv2 as cv

im = cv.imread('images/nemo4.jpg',cv.IMREAD_COLOR)
imgray = cv.cvtColor(im,cv.COLOR_BGR2GRAY)
cv.imshow('gray_image', imgray)
cv.waitKey(0)
ret,thresh = cv.threshold(imgray,127,255,cv.THRESH_BINARY)
contours, hierarchy = cv.findContours(thresh,cv.RETR_TREE,cv.CHAIN_APPROX_SIMPLE) #Retrieval mode, maintains heirarchy of shapes, CHAIN_APPROX_SIMPLE is a memory saving method
for data in contours:
    print("The contours have this data %r" %data)
cv.drawContours(imgray,contours,-1, 0, 3) #-1 means draw all contours, if it was 0, then draw first contour, 3 means thickness of line
cv.imshow('output',imgray)
cv.waitKey(0)