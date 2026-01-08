"""
Rostom Kachouri _ E5FI_5I-IN7 

===== Q1 ===== 
"""
import cv2 
import numpy as np 
img = np.zeros((128,128,3),np.uint8)  
print(img) # pour afficher dans la console 
cv2.imshow("Image",img) 
cv2.waitKey(0) 
cv2. destroyWindow ("Image") 

# ==== Q2 ====

h, w = 512, 512

# Rouge (canal R = 255 => index 2)
img_red = np.zeros((h, w, 3), np.uint8)
img_red[:, :, 2] = 255

# Vert (canal G = 255 => index 1)
img_green = np.zeros((h, w, 3), np.uint8)
img_green[:, :, 1] = 255

# Bleu (canal B = 255 => index 0)
img_blue = np.zeros((h, w, 3), np.uint8)
img_blue[:, :, 0] = 255


# ===== Q3 =====

# --- sur l'image rouge ---
cv2.line(img_red, (50, 50), (460, 50), (255, 255, 255), 3)                 # ligne blanche
cv2.rectangle(img_red, (80, 100), (300, 250), (0, 255, 0), 3)              # rectangle vert (contour)
cv2.circle(img_red, (400, 200), 60, (255, 0, 0), -1)                       # cercle bleu rempli
cv2.putText(img_red, "ROUGE", (180, 480),
            cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 2, cv2.LINE_AA)

# --- sur l'image verte ---
cv2.line(img_green, (50, 450), (460, 100), (0, 0, 0), 4)                   # ligne noire
cv2.rectangle(img_green, (60, 60), (220, 220), (0, 0, 255), -1)            # rectangle rouge rempli
cv2.circle(img_green, (350, 250), 80, (255, 255, 255), 3)                  # cercle blanc contour
cv2.putText(img_green, "VERT", (200, 480),
            cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 0), 2, cv2.LINE_AA)

# --- sur l'image bleue ---
cv2.line(img_blue, (20, 20), (500, 500), (255, 255, 255), 2)               # diagonale blanche
cv2.rectangle(img_blue, (120, 140), (420, 360), (0, 255, 255), 4)          # rectangle jaune contour
cv2.circle(img_blue, (260, 250), 70, (0, 0, 255), -1)                      # cercle rouge rempli
cv2.putText(img_blue, "BLEU", (210, 480),
            cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 2, cv2.LINE_AA)


cv2.imshow("Rouge 512x512", img_red)
cv2.imshow("Vert 512x512", img_green) 
cv2.imshow("Bleu 512x512", img_blue)
cv2.waitKey(0)
cv2.destroyAllWindows()
