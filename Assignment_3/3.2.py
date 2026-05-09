import cv2 as cv
import numpy as np
cap = cv.VideoCapture(0)

while True:
    ret, frame = cap.read() # frame is a numpy array
    frame_canny = cv.Canny(frame, 100, 200)
    _, frame_bnw = cv.threshold(frame_canny, 127, 255, cv.THRESH_BINARY)
    cv.imshow("Live", frame_canny)
    if cv.waitKey(1) == ord('q'): #wait 1 ms for keypress
        print(frame)
        break

cap.release()
cv.destroyAllWindows()