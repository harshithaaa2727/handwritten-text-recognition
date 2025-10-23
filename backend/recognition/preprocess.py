import cv2

def preprocess_image(image):
    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    # Optional: Blur to remove high frequency noise
    blur = cv2.GaussianBlur(gray, (3, 3), 0)
    # Threshold to binary image (white text on black background)
    _, thresh = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    print("[Debug] Preprocessing done: Thresholding applied")
    return thresh
