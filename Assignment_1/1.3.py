import cv2 as cv
import numpy as np
cap = cv.VideoCapture(0)

while True:
    ret, frame = cap.read() # frame is a numpy array
    frame_r2b = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    cv.imshow("Live", frame_r2b)
    if cv.waitKey(1) == ord('q'): #wait 1 ms for keypress
        print(frame)
        break

cap.release()
cv.destroyAllWindows()