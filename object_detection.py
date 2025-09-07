import cv2
from ultralytics import YOLO #Yolo class imported from ultralytics


model = YOLO("yolov8n.pt") # Yolo class imported - Change the 'n' of 'yolov8n' to s,m,l,xl for different accuracy - Warning program man run slower on larger models


cap = cv2.VideoCapture(0) #Video capturing on first camera seen - Likely webcam, change number to find different cam if needed

while True: #Loop to gain frames from webcam
    ret, frame = cap.read()
    if not ret: #if frame isn't captured, break here - likely disconnect
        break


    results = model(frame) #Frame filtered through the model
    annotated_frame = results[0].plot() #New frame created with boxes and accuracy
    cv2.imshow("Yolo live detection frame", annotated_frame) #Yolo frame feed produced
    cv2.imshow("Standard Frame", frame) #Standard frame produced, comment this out with a # before cv2.imshow for only the new frame


    if cv2.waitKey(1) & 0xFF == ord("c"):
        break #Use letter 'c' on keyboard to stop operations


cap.release() #Stop webcam feed
cv2.destroyAllWindows() #Close all OpenCV windows created