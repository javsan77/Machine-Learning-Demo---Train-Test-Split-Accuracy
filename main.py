# --- 1. Import libraries ---
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import numpy as np

# --- 2. Create example data ---
# X = characteristics (fictitious data)
# y = labels (real values)
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])
y = np.array([0, 0, 0, 0, 1, 1, 1, 1, 1, 1])

# --- 3. Split in train and test ---
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# --- 4. Create simulated predictions ---
# Assume our "model predicts 1
y_pred = np.ones((len(y_test), 1))  # matrix (as if it came from model)

# --- 5. Flatten the predictions ---
# (convert [[1], [1], [1]] en [1, 1, 1])
y_pred = y_pred.flatten()

# --- 6. Calculate precision ---
accuracy = accuracy_score(y_test, y_pred)

# --- 7. Display result in nice format ---
print(f"\nModel accuracy on the test set: {accuracy:.4f}")
