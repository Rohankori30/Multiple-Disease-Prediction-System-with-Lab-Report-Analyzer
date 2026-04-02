import pytesseract
import cv2
from PIL import Image
import numpy as np

def extract_text(image_file):
    img = Image.open(image_file)
    img = np.array(img)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray)

    return text