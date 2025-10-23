import cv2

def recognize_text(rois, model):
    recognized_text = ''
    for idx, roi in enumerate(rois):
        try:
            resized = cv2.resize(roi, (20, 20)).flatten().reshape(1, -1)
            pred = model.predict(resized)[0]
            recognized_text += str(pred)
            print(f"[Debug] ROI {idx}: Predicted '{pred}'")
        except Exception as e:
            print(f"[Warning] ROI {idx}: Prediction failed - {e}")
    return recognized_text
