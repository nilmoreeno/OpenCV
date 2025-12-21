import cv2

cap = cv2.VideoCapture(0) # Open the default camera

while True:
    ret, frame = cap.read() # read next frame (ret = 'estat' boolean that is true if it is ok, and frame = 'the picture')
    frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) #change color BGR to GRAY scale
    frame[200:300, 200:400] = [255, 0, 0]
    cv2.imshow("My webcam", frame) #show picture
    key = cv2.waitKey(1) #waitime to refresh graphic interface and check if user has pressed any key 1 milisecond (returns code of key you have pressed or a NULL if nothing happened)
    if(key == ord('q')): #ord('q') retuns the numerical code of key 'q'
        break
cap.release()
cv2.destroyAllWindows()