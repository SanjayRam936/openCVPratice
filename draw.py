import cv2 as cv
import numpy as np

blank = np.zeros((500,500,3),dtype=np.uint8)
cv.imshow('blank',blank)
img = cv.imread('photos\cat.jpg')
cv.imshow('cat',img)
blank[:] = 0,255,0
cv.imshow('green',blank)
cv.waitKey(0)