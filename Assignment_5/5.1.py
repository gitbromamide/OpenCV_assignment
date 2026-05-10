import cv2 as cv
import numpy as np

# 1. Load your local downloaded file
cap = cv.VideoCapture('football_match.mp4')

while cap.isOpened():
    ret, frame = cap.read()
    if not ret: break

    # 2. Pre-process for ball tracking
    # Convert to HSV (Better for color detection than BGR)
    hsv = cv.cvtColor(frame, cv.COLOR_BGR2HSV)

    # 3. Define the color of the ball (White/Light Grey)
    # Lower/Upper bounds for white in HSV
    lower_white = np.array([0, 0, 200]) 
    upper_white = np.array([180, 50, 255])

    # 4. Create a mask and find the ball
    mask = cv.inRange(hsv, lower_white, upper_white)
    
    # Use morphology to remove small grass noise
    mask = cv.erode(mask, None, iterations=2) # moves the kernel, keeps the pixel white only if all the pixels surrounding are white
    mask = cv.dilate(mask, None, iterations=2) # moves the kernel, keeps the pixel white only if atleast one pixel surrounding is white

    # 5. Find contours on the mask
    contours, _ = cv.findContours(mask, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)

    for cnt in contours:
        area = cv.contourArea(cnt)
        # Filter by size (the ball is small)
        (x, y), radius = cv.minEnclosingCircle(cnt)
        center = (int(x), int(y))
        # Draw a circle around the detected ball
        cv.circle(frame, center, int(radius) + 5, (0, 255, 0), 2)

    cv.imshow('Football Tracking', frame)
    
    if cv.waitKey(30) & 0xFF == ord('q'):
        break

cap.release()
cv.destroyAllWindows()