import cv2
import numpy as np
import pyautogui as py
py.PAUSE = 0
py.FAILSAFE = False

w_cam, h_cam = 1280, 720
frame_reduction =  200

click_done = False

cap = cv2.VideoCapture(1)

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1) #flip camera horizonaly
    cv2.rectangle(frame, (frame_reduction, frame_reduction), (w_cam - frame_reduction, h_cam - frame_reduction), (255, 0, 255), 2)
    #converst from bgr to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    #create lower value of yellow
    lower_yellow = np.array([19, 146, 130])
    #create upper value of yellow
    upper_yellow = np.array([44, 255, 255])
    #create mask, is pixel is in the range, put it white (255), if not, in black (0)
    mask = cv2.inRange(hsv, lower_yellow, upper_yellow)
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.erode(mask, kernel, iterations = 3)
    mask = cv2.dilate(mask, kernel, iterations = 3)
    
    contour, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if (len(contour) != 0):
        c = max(contour, key=cv2.contourArea)
        (x, y), radi = cv2.minEnclosingCircle(c)
        if (radi > 15):
            x_new = np.interp(x, [frame_reduction, w_cam - frame_reduction], [0, 1920])
            y_new = np.interp(y, [frame_reduction, h_cam - frame_reduction], [0, 1080])
            py.moveTo(x_new, y_new) #move the mouse to that point 
            
            if (radi > 80):
                if (click_done == False):
                    py.click()
                    click_done = True
            else:
                click_done = False
                
    
    cv2.imshow("Original", frame)
    #cv2.imshow("Mask", mask)
    
    key = cv2.waitKey(1)
    if (key == ord('q')):
        break
    
cap.release()
cv2.destroyAllWindows()