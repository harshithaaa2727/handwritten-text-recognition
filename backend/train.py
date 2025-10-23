import os
import cv2
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
import joblib

DATA_DIR = 'data/train'  # Use train folder for training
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

def train_model():
    print('Loading training dataset...')
    X, y = load_dataset(DATA_DIR)
    print(f'Training samples: {len(X)}')

    print('Training KNN classifier...')
    model = KNeighborsClassifier(n_neighbors=3)
    model.fit(X, y)

    print('Saving model...')
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print('Model saved to', MODEL_PATH)

if __name__ == '__main__':
    train_model()
