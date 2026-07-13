import cv2 as cv
img = cv.imread('photos/cat.jpg')
cv.imshow('cat',img)
cv.waitKey(0)
# capture = cv.VideoCapture('videos/dog.mp4')
# while True:
#     isTrue, frame = capture.read()
#     cv.imshow('video',frame)
#     if cv.waitKey(25) & 0xFF == ord('d'):
#         break
# capture.release()
# cv.destroyAllWindows()