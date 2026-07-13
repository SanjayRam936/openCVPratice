import cv2 as cv
import numpy as np

img = cv.imread('photos/cat.jpg')
cv.imshow('img',img)



blank = np.zeros(img.shape[:2],dtype=np.uint8)
cv.imshow('blank',blank)

circle = cv.circle(blank,(img.shape[1]//2,img.shape[0]//2),100,255,-1)
cv.imshow('mask',circle)

center_x = img.shape[1] // 2
center_y = img.shape[0] // 2

width = 160
height = 160

top_left = (
    center_x - width // 2,
    center_y - height // 2
)

bottom_right = (
    center_x + width // 2,
    center_y + height // 2
)

rectangle = cv.rectangle(blank, top_left, bottom_right, 255, -1)

mask = cv.bitwise_and(circle,circle,rectangle)
cv.imshow('mask',mask)

masked = cv.bitwise_and(img,img,mask=mask)
cv.imshow('masked',masked)

cv.waitKey(0)