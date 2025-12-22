import cv2
import numpy as np

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    #converst from bgr to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    #create lower value of yellow
    lower_yellow = np.array([23, 54, 87])
    #create upper value of yellow
    upper_yellow = np.array([44, 255, 255])
    #create mask, is pixel is in the range, put it white (255), if not, in black (0)
    mask = cv2.inRange(hsv, lower_yellow, upper_yellow)
    
    cv2.imshow("Original", frame)
    cv2.imshow("Mask", mask)
    
    key = cv2.waitKey(1)
    if (key == ord('q')):
        break
    
cap.release()
cv2.destroyAllWindows()