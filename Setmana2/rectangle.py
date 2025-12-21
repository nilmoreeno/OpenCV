import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    
    cv2.rectangle(frame, (200,100), (500,400), (135, 255, 135), 5)
    cv2.imshow("rectangle", frame)
    key = cv2.waitKey(1)
    if(key == ord('q')):
        break
    
cap.release()
cv2.destroyAllWindows()
    