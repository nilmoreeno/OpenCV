import cv2

cap = cv2.VideoCapture(0)

points = []

def detect_click(event, x, y, flags, param): #create a vigilator function to check if left button of mouse is pressed and location
    if(event == cv2.EVENT_LBUTTONDOWN): 
        print("Click!: (", x, y, ")")
        points.append((x, y)) #save points to paint them later

        
cv2.namedWindow("La Meva Pissarra") #create window
cv2.setMouseCallback("La Meva Pissarra", detect_click) #call detect_click when something happens to my screen

while True:
    ret, frame  = cap.read()
    
    for i in points:
        cv2.circle(frame, i, 10, (0, 0, 255), -1) # loop to paint every circle
    
    cv2.imshow("La Meva Pissarra", frame)
    key = cv2.waitKey(1)
    if(key == ord('q')):
        break
    elif(key == ord('c')):
        points = []
    
cap.release()
cv2.destroyAllWindows()