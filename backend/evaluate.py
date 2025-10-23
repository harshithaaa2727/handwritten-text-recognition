import os
import cv2
import numpy as np
from sklearn.metrics import accuracy_score
import joblib

TEST_DIR = 'data/test'
MODEL_PATH = 'models/knn_model.pkl'

def load_dataset(data_dir):
    X, y = [], []
    for label in os.listdir(data_dir):
        label_path = os.path.join(data_dir, label)
        if not os.path.isdir(label_path):
            continue
        for img_file in os.listdir(label_path):
            img_path = os.path.join(label_path, img_file)
            img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
            if img is None:
                continue
            img = cv2.resize(img, (20, 20))
            X.append(img.flatten())
            y.append(label)
    return np.array(X), np.array(y)

def evaluate_model():
    print('Loading test dataset...')
    X_test, y_test = load_dataset(TEST_DIR)
    print(f'Test samples: {len(X_test)}')

    print('Loading trained model...')
    model = joblib.load(MODEL_PATH)

    print('Predicting test data...')
    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    print(f'Model accuracy on test data: {accuracy * 100:.2f}%')

if __name__ == '__main__':
    evaluate_model()
