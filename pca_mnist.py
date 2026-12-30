import pickle
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

with open("mnist.pkl", "rb") as file:
    data = pickle.load(file, encoding="latin1")

(X_train, y_train), (X_valid, y_valid), (X_test, y_test) = data

print("Original Shape:", X_train.shape)
# Create PCA object
pca = PCA(n_components=2)

# Reduce dimensions
X_pca = pca.fit_transform(X_train)

print("After PCA:", X_pca.shape)
print("Explained Variance Ratio:")
print(pca.explained_variance_ratio_)

print("Total Variance Retained:")
print(sum(pca.explained_variance_ratio_) * 100, "%")
plt.figure(figsize=(10, 7))

scatter = plt.scatter(
    X_pca[:, 0],
    X_pca[:, 1],
    c=y_train,
    cmap="tab10",
    s=5
)

plt.colorbar(scatter, label="Digit")
plt.title("MNIST Dataset - PCA Visualization")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")

plt.show()