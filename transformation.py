import cv2 as cv
import numpy as np

img = cv.imread('photos/cat.jpg')

def transform(img,x,y):
    transMat = np.float32([[1,0,x],[0,1,y]])
    dimensions= (img.shape[1],img.shape[0])
    return cv.warpAffine(img,transMat,dimensions)

def rotate(img,angle,rotPoint=None):
    (height,width) = img.shape[:2]
    if rotPoint is None:
        rotPoint =(width//2,height//2)
        rotmat = cv.getRotationMatrix2D(rotPoint,angle,1.0)
        dimensions = (width,height)
        return cv.warpAffine(img,rotmat,dimensions)
    

translated = transform(img,100,100)
cv.imshow('translate',translated)
rota = rotate(img,90)
cv.imshow('rotate',rota)

resize = cv.resize(img,(500,500),interpolation=cv.INTER_CUBIC)
cv.imshow('resize',resize)

flip = cv.flip(resize,1)
cv.imshow('flip',flip)

cropped = img[200:300,300:400]
cv.imshow('cropped',cropped)

cv.waitKey(0)

