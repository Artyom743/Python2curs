import matplotlib.pyplot as plt
import cv2
import os
import numpy as np
import time

cap = cv2.VideoCapture(0)
contours_r = np.array([])
i = 0
# Настройки таймера
timer_interval = 5
last_switch_time = time.time()
motion_detection_enabled = True
# Параметры для Optical Flow
lk_params = dict(winSize=(15, 15), maxLevel=2,
                criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 10, 0.03))
feature_params = dict(maxCorners=100, qualityLevel=0.3, minDistance=7, blockSize=7)
# Инициализация
old_gray = None
p0 = None
while True:
    ret, frame = cap.read()    
    key = cv2.waitKey(20) & 0xff
    current_time = time.time()
    if current_time - last_switch_time >= timer_interval:
        motion_detection_enabled = not motion_detection_enabled
        last_switch_time = current_time
    image_gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
    _, thresh = cv2.threshold(image_gray, 200, 255, cv2.THRESH_BINARY)
    contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    image_out = np.zeros_like(frame)
    if(i == 0):
        contours_r = contours
        image_out = cv2.drawContours(image_out, contours, -1, (0, 255, 0), 2)
        old_gray = image_gray.copy()
        p0 = cv2.goodFeaturesToTrack(old_gray, mask=None, **feature_params)
    else:
        if motion_detection_enabled:
            # Вычисляем Optical Flow для обнаружения движения
            motion_detected = False
            if p0 is not None and len(p0) > 0:
                p1, st, err = cv2.calcOpticalFlowPyrLK(old_gray, image_gray, p0, None, **lk_params)
                if p1 is not None:
                    good_new = p1[st == 1]
                    good_old = p0[st == 1]
                    # Проверяем наличие значительного движения
                    for new, old in zip(good_new, good_old):
                        a, b = new.ravel()
                        c, d = old.ravel()
                        if np.sqrt((a-c)**2 + (b-d)**2) > 2:
                            motion_detected = True
                            break
                    
                    old_gray = image_gray.copy()
                    p0 = good_new.reshape(-1, 1, 2)
            
            # Отображаем контуры в зависимости от наличия движения
            for j in range(len(contours)):
                flag = 0
                for y in range(len(contours_r)):
                    area1 = cv2.contourArea(contours[j])
                    area2 = cv2.contourArea(contours_r[y])
                    if abs(area1 - area2) < area1 * 0.2:
                        M1 = cv2.moments(contours[j])
                        M2 = cv2.moments(contours_r[y])
                        if M1['m00'] != 0 and M2['m00'] != 0:
                            cx1 = int(M1['m10'] / M1['m00'])
                            cy1 = int(M1['m01'] / M1['m00'])
                            cx2 = int(M2['m10'] / M2['m00'])
                            cy2 = int(M2['m01'] / M2['m00'])
                            if abs(cx1 - cx2) < 20 and abs(cy1 - cy2) < 20:
                                # Если движение обнаружено - красный, иначе зеленый
                                if motion_detected:
                                    image_out = cv2.drawContours(image_out, [contours[j]], -1, (0, 0, 255), 2)
                                else:
                                    image_out = cv2.drawContours(image_out, [contours[j]], -1, (0, 255, 0), 2)
                                flag += 1
                                break
                if flag == 0:
                    image_out = cv2.drawContours(image_out, [contours[j]], -1, (0, 0, 255), 2)
        else:
            image_out = cv2.drawContours(image_out, contours, -1, (0, 255, 0), 2)
        contours_r = contours

    status_text = "Red" if motion_detection_enabled else "Green"
    status_color = (0, 0, 255) if motion_detection_enabled else (0, 255, 0)
    cv2.putText(image_out, status_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, status_color, 2)
    cv2.imshow('Frame', frame)
    cv2.moveWindow('Frame', 0, 100)
    cv2.imshow('Mask', image_out)
    cv2.moveWindow('Mask', 700, 100)
    i += 1
    if key == 27:
        break
        
cv2.destroyAllWindows()
cap.release()
