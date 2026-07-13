import cv2 as cv
import numpy as np

img = cv.imread('photos/cat.jpg')
cv.imshow('img',img)

average = cv.blur(img,(7,7))
cv.imshow('average',average)

gauss = cv.GaussianBlur(img,(7,7),0)
cv.imshow('gaussian',gauss)

cv.waitKey(0)