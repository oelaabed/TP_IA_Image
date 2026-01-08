import cv2
import numpy as np

# ====== Charger une image ======
img = cv2.imread("RK_Data/lena.jpg")  # <-- mets ton image ici
if img is None:
    print("ERREUR : image introuvable")
    exit()

# ====== 1) Gris (OpenCV) ======
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# ====== 2) Filtre moyenneur 5x5 ======
blur = cv2.blur(gray, (5, 5))  # noyau 5x5

# ====== 3) Sobel (sur l'image lissée, c’est mieux) ======
sx = cv2.Sobel(blur, cv2.CV_32F, 1, 0, ksize=3)  # dérivée x
sy = cv2.Sobel(blur, cv2.CV_32F, 0, 1, ksize=3)  # dérivée y

# magnitude = sqrt(sx^2 + sy^2)
mag = cv2.magnitude(sx, sy)

# Conversion en uint8 pour affichage
sx_u8  = cv2.convertScaleAbs(sx)
sy_u8  = cv2.convertScaleAbs(sy)
mag_u8 = cv2.convertScaleAbs(mag)

# ====== Affichage ======
cv2.imshow("1 - Original (BGR)", img)
cv2.imshow("2 - Gris", gray)
cv2.imshow("3 - Lisse (Moyenneur 5x5)", blur)
cv2.imshow("4 - Sobel X", sx_u8)
cv2.imshow("5 - Sobel Y", sy_u8)
cv2.imshow("6 - Contours (Magnitude)", mag_u8)

cv2.waitKey(0)
cv2.destroyAllWindows()
