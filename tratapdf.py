from pdf2image import convert_from_path
import pytesseract
import cv2
import numpy as np

def tratamentopdf(pdf):
    paginas = convert_from_path(pdf, dpi=300)

    for i, page in enumerate(paginas):
        open_cv_img = np.array(page)
        open_cv_img = cv2.cvtColor(open_cv_img, cv2.COLOR_RGB2BGR)
        #open_cv_img = cv2.cvtColor(open_cv_img, cv2.COLOR_BGR2GRAY)
        #thresh = cv2.adaptiveThreshold(open_cv_img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 31, 2)

        #copia = open_cv_img

        #scale = 50
        #width = int(copia.shape[1] * scale/100)
        #height = int(copia.shape[0] * scale/100)
        #dim = (width, height)
        #resized = cv2.resize(copia, dim, interpolation=cv2.INTER_AREA)

        #cv2.imshow(f"Página {i+1}", resized)
        #cv2.waitKey(0)
        #cv2.destroyAllWindows()

        texto = pytesseract.image_to_string(open_cv_img, lang="por")
        print(f"Página {i+1}:")
        print(texto)
    