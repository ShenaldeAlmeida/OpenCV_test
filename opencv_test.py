import cv2 as cv

# img = cv.imread('cat.png')
# print("cat shape:", img.shape)
# cv.rectangle(img,(0,0), (600,600), (255,0,0), 10)
# cv.putText(img, "Box",(600,600), cv.FONT_HERSHEY_PLAIN, 5, (255,0,0),10)
# cv.imshow('cat', img)
# k = cv.waitKey(0)
# if k == ord("s"):
#     cv.imwrite("edited_cat.png",img)

# cv.destroyAllWindows() 

# video = cv.VideoCapture("LOL.mov")
# counter = 0
# while counter <10: 
#     ret, frame = video.read()
#     if not ret:
#         print("read failed")
#         break
#     print(counter, frame.shape)
#     cv.imshow('frame',frame)
#     k = cv.waitKey(1)
#     if cv.waitKey(1) == ord("q"):
#         break
#     counter +=1
# cap.release()
# cv.destroyAllWindows()

video = cv.VideoCapture("LOL.mov")

#get fps
fps = video.get(cv.CAP_PROP_FPS)

#get width and height
width  = int(video.get(cv.CAP_PROP_FRAME_WIDTH))
height = int(video.get(cv.CAP_PROP_FRAME_HEIGHT))

#create saved video object
fourcc = cv.VideoWriter_fourcc(*'mp4v')
out = cv.VideoWriter('output.mp4', fourcc, fps, (width,  height))

frame_idx = 0
while True:
    ret, frame = video.read()
    if not ret: 
        break 
    timestamp = frame_idx/fps 
    cv.rectangle(frame,(0,0), (600,600), (255,0,0), 10)
    cv.putText(frame, str(timestamp),(0,height), cv.FONT_HERSHEY_PLAIN, 5, (255,0,0),10)
    cv.putText(frame, str(frame_idx),(width - 100,height), cv.FONT_HERSHEY_PLAIN, 5, (255,0,0),10)
    frame_idx += 1

    out.write(frame)

    cv.imshow('frame', frame)
    if cv.waitKey(1) == ord('q'):
        break

video.release()
out.release()
cv.destroyAllWindows()
