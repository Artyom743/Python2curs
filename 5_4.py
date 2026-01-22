import matplotlib.pyplot as plt
import cv2
import os
import numpy as np

cap = cv2.VideoCapture("Rick Astley - Never Gonna Give You Up (Official Video) (4K Remaster).mp4")
while True:
    ret, frame = cap.read()
    key = cv2.waitKey(20) & 0xff
    image_gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
    cv2.imshow('Frame', image_gray)
    if key == 27: # Esc
        break
        
cv2.destroyWindow('Frame')
cap.release()

