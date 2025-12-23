import cv2
import numpy as np

def nothing(x):
    pass # Funció buida necessaria per als trackbars

cap = cv2.VideoCapture(1)

# Creem una finestra per als controls
cv2.namedWindow("Controls")
cv2.resizeWindow("Controls", 640, 240)

# Creem 6 trackbars: Mínim i Màxim per a Hue (H), Saturation (S) i Value (V)
# Arguments: Nom, Finestra, Valor Inicial, Valor Màxim, Funció
cv2.createTrackbar("H Min", "Controls", 20, 179, nothing)
cv2.createTrackbar("H Max", "Controls", 40, 179, nothing)

cv2.createTrackbar("S Min", "Controls", 100, 255, nothing)
cv2.createTrackbar("S Max", "Controls", 255, 255, nothing)

cv2.createTrackbar("V Min", "Controls", 100, 255, nothing)
cv2.createTrackbar("V Max", "Controls", 255, 255, nothing)

while True:
    ret, frame = cap.read()
    
    # Pas 1: Convertir a HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    # Pas 2: Llegir els valors actuals de les barres
    h_min = cv2.getTrackbarPos("H Min", "Controls")
    h_max = cv2.getTrackbarPos("H Max", "Controls")
    s_min = cv2.getTrackbarPos("S Min", "Controls")
    s_max = cv2.getTrackbarPos("S Max", "Controls")
    v_min = cv2.getTrackbarPos("V Min", "Controls")
    v_max = cv2.getTrackbarPos("V Max", "Controls")
    
    # Creem els arrays amb els valors que has triat
    lower = np.array([h_min, s_min, v_min])
    upper = np.array([h_max, s_max, v_max])
    
    # Pas 3: Crear la màscara
    mask = cv2.inRange(hsv, lower, upper)
    
    # EXTRA: Combinar màscara amb imatge original per veure el color real
    # Això ensenya només la part de la imatge que passa el filtre
    result = cv2.bitwise_and(frame, frame, mask=mask)
    
    # Ensenyem resultats
    # cv2.imshow("Original", frame) # Descomenta si vols veure l'original també
    cv2.imshow("Calibrador (Resultat)", result)
    
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()