
import pickle
import numpy as np
import matplotlib.pyplot as plt

from sklearn.manifold import TSNE

# Step 1: Load dataset
with open("mnist.pkl", "rb") as file:
    data = pickle.load(file, encoding="latin1")

# Step 2: Extract training data
(X_train, y_train), (X_valid, y_valid), (X_test, y_test) = data

print("Original Shape:", X_train.shape)

# Step 3: Select 5000 random samples
np.random.seed(42)

indices = np.random.choice(
    len(X_train),
    5000,
    replace=False
)

X_sample = X_train[indices]
y_sample = y_train[indices]

print("Sample Shape:", X_sample.shape)

# Step 4: Apply t-SNE
tsne = TSNE(
    n_components=2,
    perplexity=30,
    learning_rate="auto",
    init="pca",
    random_state=42,
    max_iter=1000
)

X_tsne = tsne.fit_transform(X_sample)

print("After t-SNE:", X_tsne.shape)

# Step 5: Visualize t-SNE
plt.figure(figsize=(10, 7))

scatter = plt.scatter(
    X_tsne[:, 0],
    X_tsne[:, 1],
    c=y_sample,
    cmap="tab10",
    s=5
)

plt.colorbar(scatter, label="Digit")
plt.title("MNIST - t-SNE Visualization")
plt.xlabel("t-SNE Component 1")
plt.ylabel("t-SNE Component 2")

plt.show()
