import cv2
import numpy as np
import pyautogui as py
py.PAUSE = 0
py.FAILSAFE = False

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

cap = cv2.VideoCapture(1)

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (11, 11), 3)
    
    faces = face_cascade.detectMultiScale(gray, 1.3, 8)
    
    for(x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h ), (255, 0, 0))
        roi_gray = gray[y:y+int(h/2), x:x+w]
        roi_color = frame[y:y+int(h/2), x:x+w]
        
        eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 15)
        
        for(x_e, y_e, w_e, h_e) in eyes:
            radius = w_e/3
            center = (x_e + int(w_e/2), y_e + int(h_e/2))
            cv2.circle(roi_color, center, int(radius), (0, 0, 255), 2)
            cv2.circle(roi_color, center, 3, (0, 0, 255), -1)
            cv2.line(roi_color, (center[0] - int(radius), center[1]), (center[0] + int(radius), center[1]), (0, 0, 255), 1)
            cv2.line(roi_color, (center[0], center[1] - int(radius)), (center[0], center[1] + int(radius)), (0, 0, 255), 1)


    
    cv2.imshow("Face", frame)
    
    key = cv2.waitKey(1)
    if (key == ord('q')):
        break


cap.release()
cv2.destroyAllWindows()