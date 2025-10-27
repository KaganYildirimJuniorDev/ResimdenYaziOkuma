import os
os.environ["KMP_DUPLICATE_LIB_OK"]="TRUE"


import cv2
import easyocr as ocr
import numpy as np




ocr_motoru = ocr.Reader(['tr', 'en'])
with open('res2.jpg', 'rb') as f:
       resim= f.read()

resim_ham = np.frombuffer(resim, np.uint8)
resim_cv2 = cv2.imdecode(resim_ham, cv2.IMREAD_COLOR)

bos_ekran = np.full((500, 500, 3), 255, np.uint8)
yazilar = ocr_motoru.readtext(resim)

for yazi in yazilar:
       print(yazi)

for yazi in yazilar:
       if (yazi[2] > 0.5):
              cv2.putText(resim_cv2, yazi[1], (int(yazi[0][0][0]), int(yazi[0][0][1]) - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)
              cv2.putText(bos_ekran, yazi[1], (10, 30 + 30 * yazilar.index(yazi)), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 0), 2)
              cv2.rectangle(resim_cv2, (int(yazi[0][0][0]), int(yazi[0][0][1])), (int(yazi[0][2][0]), int(yazi[0][2][1])), (0, 255, 0), 2)

cv2.imshow("Orijinal Resim", resim_cv2)
cv2.imshow("Bos Ekran", bos_ekran)

cv2.waitKey(0)
cv2.destroyAllWindows()