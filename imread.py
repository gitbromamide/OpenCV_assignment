import cv2 as cv
import sys

img = cv.imread(cv.samples.findFile("images/Tiger.jpg")) #cv::Mat format to store image data after reading

if img is None: #just a check
    sys.exit("Could not read the image.")

cv.imshow("Display window", img) # Display window is the title of window
k = cv.waitKey(0) # 0 means wait forever

if k == ord("s"):  # If s key pressed. # ord() function returns Unicode value for ex "s" => 
    cv.imwrite("images/second_file.jpg", img)