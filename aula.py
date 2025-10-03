import cv2
# Carregar imagem
img = cv2.imread("vascaino1 (2).png")
cv2.imshow("Sou vascaino com amor", img)
# Espera até pressionar uma tecla
cv2.waitKey(0)
cv2.destroyAllWindows()
