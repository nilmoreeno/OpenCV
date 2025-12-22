import cv2

cap = cv2.VideoCapture(0)

points = []
painting = False
colour = (255, 255, 255)

def detect_click(event, x, y, flags, param): #create a vigilator function to check if left button of mouse is pressed and location
    global painting #let this function to edit global variables
    
    if(event == cv2.EVENT_LBUTTONDOWN): 
        painting = True
        points.append((x, y)) #save points to paint them later
    elif (event == cv2.EVENT_LBUTTONUP):
        painting =  False
    elif (event == cv2.EVENT_MOUSEMOVE and painting == True):
        points.append((x,y))



cv2.namedWindow("La Meva Pissarra") #create window
cv2.setMouseCallback("La Meva Pissarra", detect_click) #call detect_click when something happens to my screen

while True:
    ret, frame  = cap.read()
    
    for i in points:
        cv2.circle(frame, i, 5, colour, -1) # loop to paint every circle
    
    cv2.imshow("La Meva Pissarra", frame)
    key = cv2.waitKey(1)
    if(key == ord('q')):
        break
    elif(key == ord('c')):
        points = []
    elif(key == ord('r')):
        colour = (0, 0, 255)
    elif(key == ord('b')):
        colour = (255, 0, 0)
    elif(key == ord('g')):
        colour = (0, 255, 0)
    elif(key == ord('w')):
        colour = (255, 255, 255)
    elif(key == ord('n')):
        colour = (0, 0, 0)
    
    
    
    
cap.release()
cv2.destroyAllWindows()