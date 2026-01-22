import matplotlib.pyplot as plt
import cv2
import os
import numpy as np

t = []
for root, dirs, files in os.walk("images"):
    for file in files:
        t.append(os.path.join(root, file))

# Получаем список файлов масок
mask = []
for root, dirs, files in os.walk("labels"):
    for file in files:
        mask.append(os.path.join(root, file))

print(mask)

for i in range(len(mask)):
    img_bgr = cv2.imread(t[i])
    mask_bgr = cv2.imread(mask[i])
    image_gray = cv2.cvtColor(mask_bgr, cv2.COLOR_RGB2GRAY)
    contours, hierarchy = cv2.findContours(image_gray, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    image_out = cv2.drawContours(img_bgr, contours, -1, (0, 255, 0), 2)
    cv2.imshow('Frame',img_bgr)
    cv2.moveWindow('Frame', 0, 100)
    cv2.imshow('Mask',mask_bgr)
    cv2.moveWindow('Mask', 700, 100)
    key = cv2.waitKey(0)
    if key == ord('q') or key == ord('Q'):
        cv2.destroyWindow('Frame')
        cv2.destroyWindow('Mask') 

