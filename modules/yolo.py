import cv2
import numpy as np
import onnxruntime as ort

class YOLO:
    def __init__(self, model_path, conf_thres=0.6, iou_thres=0.7):
        self.conf_thres = conf_thres
        self.iou_thres = iou_thres
        
        providers = ['DmlExecutionProvider', 'CPUExecutionProvider']
        self.session = ort.InferenceSession(model_path, providers=providers)
        
        self.input_name = self.session.get_inputs()[0].name
        input_shape = self.session.get_inputs()[0].shape
        self.input_h, self.input_w = input_shape[2], input_shape[3]

    def count(self, image):
        if image is None:
            return 0

        blob = cv2.dnn.blobFromImage(image, 1/255.0, (self.input_w, self.input_h), swapRB=True, crop=False)
        
        outputs = self.session.run(None, {self.input_name: blob})
        
        output = outputs[0][0]
        
        mask = output[:, 4] >= self.conf_thres
        valid_detections = output[mask]
        
        if len(valid_detections) == 0:
            return 0
            
        boxes = valid_detections[:, :4].copy()
        boxes[:, 2] -= boxes[:, 0]
        boxes[:, 3] -= boxes[:, 1]
        
        scores = valid_detections[:, 4]
        indices = cv2.dnn.NMSBoxes(boxes.tolist(), scores.tolist(), self.conf_thres, self.iou_thres)
        
        return len(indices)