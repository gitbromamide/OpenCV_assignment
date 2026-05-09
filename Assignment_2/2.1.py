import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

img = cv.imread("images/sample.png")
height = img.shape[0]
width = img.shape[1]

n = int(input("Enter "))


match n:
    case 1:
        #Image 1 Tranlation
        M = np.float32 ([[1, 0, 100],
                        [0, 1, 50]])

    case 2:
        #Image 2
        M = np.float32 ([[1, 0, -100],
                        [0, 1, 50]])
        
    case 3:
        #Image 3
        M = np.float32 ([[1, 0, 100],
                        [0, 1, -50]])

    case 4:
        #Image 4
        M = np.float32 ([[1, 0, -100],
                        [0, 1, -50]])
        
    case 5:
        #Image 5
        M = cv.getRotationMatrix2D((0, 0), 45, 1)

    case 6:
        #Image 6
        M = cv.getRotationMatrix2D(((width - 1)/2, (height - 1)/2), 45, 1)

    case 7:
        #Image 7
        M = cv.getRotationMatrix2D(((width - 1)/2, (height - 1)/2), 90, 1)

    case 8:
        #Image 8
        M = cv.getRotationMatrix2D((width, height), 45, 1)

    case 9:
        #Image 9
        M = cv.getRotationMatrix2D((0, 0), 0, 1)
        img = cv.blur(img, (5, 5))

    case 10:
        #Image 10
        M = cv.getRotationMatrix2D((0, 0), 0, 1)
        img = cv.GaussianBlur(img, (5, 5), 0)

out = cv.warpAffine(img, M, (width, height))
cv.imshow(f"out {n}", out)
cv.waitKey(0)