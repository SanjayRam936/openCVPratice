import cv2 as cv
import numpy as np

img = cv.imread('photos/elephant.jpg')
cv.imshow('img',img)

blank = np.zeros(img.shape,dtype=np.uint8)
cv.imshow('blank',blank)
gray = cv.cvtColor(img,cv.COLOR_BGR2GRAY)

blur = cv.blur(gray,(2,2),cv.BORDER_DEFAULT)

canny = cv.Canny(blur,125,175)
cv.imshow('canny',canny)

# ret , thresh = cv.threshold(gray,125,255,cv.THRESH_BINARY)
# cv.imshow('thresh',thresh)

contours , hierarchies = cv.findContours(canny,cv.RETR_LIST,cv.CHAIN_APPROX_NONE)
print(f'{len(contours)} is avaliable')

cv.drawContours(blank,contours,-1,(0,0,255),1)
cv.imshow('contours created',blank)
cv.waitKey(0)