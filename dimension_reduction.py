import pickle
import matplotlib.pyplot as plt

# Load dataset
with open("mnist.pkl", "rb") as file:
    data = pickle.load(file, encoding="latin1")

# Extract training data
(X_train, y_train), (X_valid, y_valid), (X_test, y_test) = data

# Display first image
image = X_train[0].reshape(28, 28)

plt.imshow(image, cmap="gray")
plt.title(f"Digit: {y_train[0]}")
plt.axis("off")

plt.show()

plt.figure(figsize=(10, 5))

for i in range(10):

    plt.subplot(2, 5, i + 1)

    image = X_train[i].reshape(28, 28)

    plt.imshow(image, cmap="gray")

    plt.title(f"Label: {y_train[i]}")

    plt.axis("off")

plt.tight_layout()
plt.show()

data.info()