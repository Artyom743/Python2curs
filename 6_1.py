import matplotlib.pyplot as plt
import cv2
import os
import numpy as np
import random

t = []
for root, dirs, files in os.walk("images"):
    for file in files:
        t.append(os.path.join(root, file))

# Получаем список файлов масок
mask = []
for root, dirs, files in os.walk("labels"):
    for file in files:
        mask.append(os.path.join(root, file))

image_mask = []
for i in range(len(mask)):
    e = []
    e.append(t[i])
    e.append(mask[i])
    image_mask.append(e) 

t.clear()
mask.clear()
n = int(input("Сколько примеров: "))
random.shuffle(image_mask)
for i in range(n):
    t.append(image_mask[i][0])
    mask.append(image_mask[i][1])
    image = cv2.imread(t[i])
    mask_img = cv2.imread(mask[i])
    image_size = cv2.resize(image, (256, 256))
    mask_size = cv2.resize(mask_img, (256, 256))
    r = random.randint(0,5)
    if(r == 0):
        gradus = random.randint(0,361)
        rot_mat = cv2.getRotationMatrix2D((128, 128), gradus, 1.0)
        image_size =  cv2.warpAffine(image_size, rot_mat, (256, 256), flags=cv2.INTER_LINEAR)
        mask_size = cv2.warpAffine(mask_size, rot_mat, (256, 256), flags=cv2.INTER_LINEAR)
    if(r == 1):
        image_size = cv2.flip(image_size,1)
        mask_size = cv2.flip(mask_size,1)
    if(r == 2):
        res1 = random.randint(0,255)
        res2 = random.randint(res1 + 1, 257)
        res3 = random.randint(0,255)
        res4 = random.randint(res3 + 1, 257)
        image_size = image_size[res1:res2, res3:res4]
        mask_size = mask_size[res1:res2, res3:res4]
    if(r == 3):
        image_size = cv2.blur(image_size,(3,3))
    if(r == 4):
        image_size = cv2.flip(image_size,0)
        mask_size = cv2.flip(mask_size,0)
    cv2.imshow('Frame',image_size)
    cv2.moveWindow('Frame', 200, 100)
    cv2.imshow('Mask',mask_size)
    cv2.moveWindow('Mask', 500, 100) 
    key = cv2.waitKey(0)
    if key == ord('q') or key == ord('Q'):
        cv2.destroyWindow('Frame')
        cv2.destroyWindow('Mask')

    


    


