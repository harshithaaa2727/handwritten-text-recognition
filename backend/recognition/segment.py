import cv2

def segment_characters(image):
    # Find contours in the thresholded image
    contours, _ = cv2.findContours(image.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    rois = []
    bounding_boxes = []

    for c in contours:
        (x, y, w, h) = cv2.boundingRect(c)
        # Filter out small/noisy contours
        if 10 < w < 100 and 10 < h < 100:
            roi = image[y:y+h, x:x+w]
            rois.append(roi)
            bounding_boxes.append((x, y, w, h))

    # Sort from left to right
    rois = [roi for _, roi in sorted(zip(bounding_boxes, rois), key=lambda b: b[0][0])]
    print(f"[Debug] Segmentation done: Found {len(rois)} segments")
    return rois
