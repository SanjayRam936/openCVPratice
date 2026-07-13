import cv2 as cv

def rescaleFrame(frame,scale=0.75):
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)
    dimensions = (width,height)
    return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA)



# capture = cv.VideoCapture('videos/dog.mp4')
# while True:
#     isTrue, frame = capture.read()
#     frame_resize = rescaleFrame(frame)
#     cv.imshow('video',frame)
#     cv.imshow('video resize',frame_resize)
#     if cv.waitKey(25) & 0xFF == ord('d'):
#         break
# capture.release()
# cv.destroyAllWindows()

img = cv.imread('photos/cat.jpg')
img_resize = rescaleFrame(img)
cv.imshow('cat_resize',img_resize)
cv.imshow('cat',img)
cv.waitKey(0)