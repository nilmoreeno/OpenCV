import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    
    cv2.line(frame, (0, 0), (300,300), (0, 255, 0), 5)
    cv2.imshow("Green Line", frame)
    key = cv2.waitKey(1)
    if(key == ord('q')):
        break

cap.release()
cv2.destroyAllWindows()