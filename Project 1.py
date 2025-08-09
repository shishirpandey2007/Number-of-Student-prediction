import numpy as np
import matplotlib.pyplot as plt

# Step 1: Prepare your data
X = [2022, 2023, 2024]
y = [4179, 6976, 9591]

# Step 2: Choose degree of polynomial
degree = 2

# Step 3: Fit polynomial model
coeffs = np.polyfit(X, y, degree)
model = np.poly1d(coeffs)

# Step 4: Predict values
x_range = np.linspace(2022, 2030, 100)  # Generate smooth curve
y_pred = model(x_range)

# Step 5: Plot the regression
plt.scatter(X, y, color='blue', label='Actual Data')
plt.plot(x_range, y_pred, color='red', linestyle='--', label='Regression Curve')
plt.xlabel('Year')
plt.ylabel('Marks')
plt.title('Polynomial Regression Example')
plt.legend()
plt.grid(True)
plt.show()

# Step 6: Predict specific future values
print("Predicted marks in 2026:", int(model(2026)))
