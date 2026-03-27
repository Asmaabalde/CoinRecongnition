import cv2

def preprocess_image(path):
    """
    Prétraitement de base pour la détection des pièces.
    - Chargement
    - Conversion en niveaux de gris
    - Flou gaussien
    - Détection de contours (Canny)
    """

    #  Chargement de l'image
    img = cv2.imread(path)
    if img is None:
        raise ValueError(f"Impossible de charger l'image : {path}")

    # Conversion en niveaux de gris
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Flou gaussien (réduction du bruit)
    blurred = cv2.GaussianBlur(gray, (9, 9), 2)



    return img, gray, blurred
