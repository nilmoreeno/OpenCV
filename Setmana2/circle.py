import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame  = cap.read()
    
    cv2.circle(frame, (100,100), 50, (255,0,0), -1)
    cv2.imshow("Circle", frame)
    key = cv2.waitKey(1)
    if(key == ord('q')):
        break
    
cap.release()
cv2.destroyAllWindows()