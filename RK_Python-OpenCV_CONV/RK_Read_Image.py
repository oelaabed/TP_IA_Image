"""
Edited by Rostom Kachouri
M1-IRV_ST2IAI _ Mars 2021
"""


#Read Image

import cv2
import numpy as np

# Fonction : conversion gris avec la formule donnée
# Gray = 0.2989 R + 0.5870 G + 0.1140 B
def to_gray_formule(bgr_img):
    B = bgr_img[:, :, 0].astype(np.float32)
    G = bgr_img[:, :, 1].astype(np.float32)
    R = bgr_img[:, :, 2].astype(np.float32)

    gray = 0.2989*R + 0.5870*G + 0.1140*B
    gray = np.clip(gray, 0, 255).astype(np.uint8)
    return gray

# LOAD AN IMAGE USING 'IMREAD'
img = cv2.imread("RK_Data/lena.jpg")
if img is None:
    print("ERREUR : Image introuvable :", "RK_Data/lena.jpg")
    exit()
#img = cv2.imread("RK_Data/Campus_ESIEE.jpg")

# 1) Gris - formule
gray = to_gray_formule(img)

# 2) Gris- fonction OpenCV 
g_cv = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 3) HSV OpenCV
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
H, S, V = cv2.split(hsv)

# 4) Comparaison (différence absolue)
diff = cv2.absdiff(gray, g_cv)

# DISPLAY
cv2.imshow("Lena Soderberg",img)
cv2.imshow("Gris - formule", gray)
cv2.imshow("Gris - fonction OpenCV", g_cv)
cv2.imshow("Diff - formule # cvtColor",diff)


cv2.imshow("HSV - H", H)
cv2.imshow("HSV - S", S)
cv2.imshow("HSV - V", V)

cv2.waitKey(0)

cv2. destroyWindow ('Lena Soderberg')


