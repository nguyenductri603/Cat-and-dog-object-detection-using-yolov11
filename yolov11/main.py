from ultralytics import YOLO

model = YOLO('/Users/macbook/Vscode/yolov11/cat&dog_detection_yolov11.pt')
results = model(source = 1, show = True, conf = 0.6, save = True)