import matplotlib.pyplot as plt
import cv2
import os
import numpy as np
import random

image = cv2.imread("lab7.png")
result = image
MATCH_DISTANCE_THRESHOLD = 650
cv2.imshow('Ghost', result)
key = cv2.waitKey(0)
if key == ord('q') or key == ord('Q'):
    cv2.destroyWindow('Ghosts')

def mirror_to_original_coords(mirror_coords, mirror_width, original_width):
    original_coords = mirror_coords.copy()
    original_coords[:, :, 0] = original_width - mirror_coords[:, :, 0]
    return original_coords

def mirror2_to_original_coords(mirror_coords, mirror_height, original_height):
    original_coords = mirror_coords.copy()
    original_coords[:, :, 1] = original_height - mirror_coords[:, :, 1]
    return original_coords

def find_ghost(ghost, result, image, is_mirror, is_mirror2):
    ghost_img = cv2.imread(ghost)
    ghost_gray = cv2.cvtColor(ghost_img, cv2.COLOR_BGR2GRAY)
    image_gray = cv2.cvtColor(result, cv2.COLOR_BGR2GRAY)
    sift = cv2.SIFT_create()
    sift_image = cv2.SIFT_create()
    kp, ds = sift.detectAndCompute(ghost_gray, None)
    kp_image, ds_image = sift_image.detectAndCompute(image_gray, None)
    
    if ds is None or ds_image is None or len(ds) < 4 or len(ds_image) < 4:
        return
    
    bf = cv2.BFMatcher(cv2.NORM_L1, crossCheck=True)
    matches = bf.match(ds, ds_image)
    matches = sorted(matches, key = lambda x:x.distance)
    
    good_matches = [m for m in matches if m.distance < MATCH_DISTANCE_THRESHOLD]
    
    if len(good_matches) < 10:
        return
    
    src_pts = np.float32([kp[m.queryIdx].pt for m in good_matches]).reshape(-1, 1, 2)
    dst_pts = np.float32([kp_image[m.trainIdx].pt for m in good_matches]).reshape(-1, 1, 2)
    M, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, ransacReprojThreshold=5.0)
    
    if M is None:
        return
    
    h, w, cannals = ghost_img.shape
    corners = np.float32([[0, 0], [0, h-1], [w-1, h-1], [w-1, 0]]).reshape(-1, 1, 2)
    transformed_corners = cv2.perspectiveTransform(corners, M)
    
    if is_mirror:
        transformed_corners = mirror_to_original_coords(transformed_corners, result.shape[1], image.shape[1])
    if is_mirror2:
        transformed_corners = mirror2_to_original_coords(transformed_corners, result.shape[0], image.shape[0])
    
    cv2.polylines(image, [np.int32(transformed_corners)], True, (0, 255, 0), 3)

ghosts = ["pampkin_ghost.png","scary_ghost.png","candy_ghost.png"]
find_ghost(ghosts[0], image, image, False, False)
find_ghost(ghosts[1], image, image, False, False)
find_ghost(ghosts[2], image, image, False, False)
re_image = cv2.flip(image, 1)
find_ghost(ghosts[0], re_image, image, True, False)
find_ghost(ghosts[1], re_image, image, True, False)
find_ghost(ghosts[2], re_image, image, True, False)
re_image2 = image[::-1]
find_ghost(ghosts[0], re_image2, image, False, True)
find_ghost(ghosts[1], re_image2, image, False, True)
find_ghost(ghosts[2], re_image2, image, False, True)
re_image3 = cv2.flip(image[::-1], 1)
find_ghost(ghosts[0], re_image3, image, True, True)
find_ghost(ghosts[1], re_image3, image, True, True)
find_ghost(ghosts[2], re_image3, image, True, True)

#ОТДЕЛЬНЫЙ ПРИЗРАК

result2 = image[180:370,180:370]
#cv2.imshow('Ghost', image[0:500, 0:500])
#key = cv2.waitKey(0)
#if key == ord('q') or key == ord('Q'):
#    cv2.destroyWindow('Ghosts')

ghost1 = cv2.imread("pampkin_ghost.png")
ghost2 = cv2.imread("scary_ghost.png")
ghost3 = cv2.imread("candy_ghost.png")

ghost1_gray = cv2.cvtColor(ghost1, cv2.COLOR_BGR2GRAY)
ghost2_gray = cv2.cvtColor(ghost2, cv2.COLOR_BGR2GRAY)
ghost3_gray = cv2.cvtColor(ghost3, cv2.COLOR_BGR2GRAY)
image_gray = cv2.cvtColor(result2, cv2.COLOR_BGR2GRAY)

sift1 = cv2.SIFT_create()
sift2 = cv2.SIFT_create()
sift3 = cv2.SIFT_create()
sift_image = cv2.SIFT_create()

kp1, ds1 = sift1.detectAndCompute(ghost1_gray, None)
kp2, ds2 = sift2.detectAndCompute(ghost2_gray, None)
kp3, ds3 = sift3.detectAndCompute(ghost3_gray, None)
kp_image, ds_image = sift_image.detectAndCompute(image_gray, None)

bf = cv2.BFMatcher(cv2.NORM_L1, crossCheck=True)
matches1 = bf.match(ds1,ds_image)
matches2 = bf.match(ds2,ds_image)
matches3 = bf.match(ds3,ds_image)
matches1 = sorted(matches1, key = lambda x:x.distance)
matches2 = sorted(matches2, key = lambda x:x.distance)
matches3 = sorted(matches3, key = lambda x:x.distance)

# Собираем информацию о всех возможных рамках
all_bounding_boxes = []

# Обработка первого призрака
if len(matches1) > 0:
    src_pts = np.float32([kp1[m.queryIdx].pt for m in matches1]).reshape(-1, 1, 2)
    dst_pts = np.float32([kp_image[m.trainIdx].pt for m in matches1]).reshape(-1, 1, 2)
    M, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, ransacReprojThreshold=5.0)
    if M is not None:
        h, w, cannals = ghost1.shape
        corners = np.float32([[0, 0], [0, h-1], [w-1, h-1], [w-1, 0]]).reshape(-1, 1, 2)
        transformed_corners = cv2.perspectiveTransform(corners, M)
        all_bounding_boxes.append((len(matches1), transformed_corners, "Ghost1"))

# Обработка второго призрака
if len(matches2) > 0:
    src_pts = np.float32([kp2[m.queryIdx].pt for m in matches2]).reshape(-1, 1, 2)
    dst_pts = np.float32([kp_image[m.trainIdx].pt for m in matches2]).reshape(-1, 1, 2)
    M, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, ransacReprojThreshold=5.0)
    if M is not None:
        h, w, cannals = ghost2.shape
        corners = np.float32([[0, 0], [0, h-1], [w-1, h-1], [w-1, 0]]).reshape(-1, 1, 2)
        transformed_corners = cv2.perspectiveTransform(corners, M)
        all_bounding_boxes.append((len(matches2), transformed_corners, "Ghost2"))

# Обработка третьего призрака
if len(matches3) > 0:
    src_pts = np.float32([kp3[m.queryIdx].pt for m in matches3]).reshape(-1, 1, 2)
    dst_pts = np.float32([kp_image[m.trainIdx].pt for m in matches3]).reshape(-1, 1, 2)
    M, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, ransacReprojThreshold=5.0)
    if M is not None:
        h, w, cannals = ghost3.shape
        corners = np.float32([[0, 0], [0, h-1], [w-1, h-1], [w-1, 0]]).reshape(-1, 1, 2)
        transformed_corners = cv2.perspectiveTransform(corners, M)
        all_bounding_boxes.append((len(matches3), transformed_corners, "Ghost3"))

# Выбираем лучшую рамку (с наибольшим количеством совпадений)
if all_bounding_boxes:
    # Сортируем по количеству совпадений (по убыванию)
    all_bounding_boxes.sort(key=lambda x: x[0], reverse=True)
    
    # Берем первую (лучшую) рамку
    best_match_count, best_corners, best_ghost = all_bounding_boxes[0]
    
    print(f"Лучшее совпадение: {best_ghost} с {best_match_count} совпадениями")
    print(f"Координаты рамки: {best_corners}")

    best_corners[0][0][0]+=180
    best_corners[0][0][1]+=180
    best_corners[1][0][0]+=180
    best_corners[1][0][1]+=180
    best_corners[2][0][0]+=180
    best_corners[2][0][1]+=180
    best_corners[3][0][0]+=180
    best_corners[3][0][1]+=180
    
    # Рисуем только лучшую рамку
    cv2.polylines(image, [np.int32(best_corners)], True, (0, 255, 0), 3)
else:
    print("Не найдено подходящих совпадений")


cv2.imshow('Ghost', image)
key = cv2.waitKey(0)
if key == ord('q') or key == ord('Q'):
    cv2.destroyWindow('Ghosts')