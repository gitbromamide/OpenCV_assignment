import cv2 as cv
import numpy as np
from matplotlib import pyplot as plt

img = cv.imread('images/category.jpg')
assert img is not None, "file could not be read, check with os.path.exists()"

blur = cv.blur(img,(5,5))
gaussianblur = cv.GaussianBlur(img,(5,5), 0)
bilateral = cv.bilateralFilter(img,9,75,75)

plt.subplot(221),plt.imshow(img),plt.title('Original')
plt.xticks([]), plt.yticks([])
plt.subplot(222),plt.imshow(blur),plt.title('Blurred')
plt.xticks([]), plt.yticks([])
plt.subplot(223),plt.imshow(gaussianblur),plt.title('GaussianBlurred')
plt.xticks([]), plt.yticks([])
plt.subplot(224),plt.imshow(bilateral),plt.title('BilateralFiltered')
plt.xticks([]), plt.yticks([])
plt.show()