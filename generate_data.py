import numpy as np

# Set a random seed for reproducibility
np.random.seed(42)

# True parameters for our line (y = ax + b)
a_true = 2.5
b_true = -1.0

# Generate 50 random x data points between 0 and 10
N = 50
x = np.sort(10 * np.random.rand(N))

# Generate y data with some Gaussian noise
yerr = 0.5 + 0.1 * np.random.rand(N) # Error bars
y = a_true * x + b_true + yerr * np.random.randn(N)

# Save to a text file
data_filename = "mock_data.txt"
np.savetxt(data_filename, np.column_stack((x, y, yerr)), header="x, y, yerr")

print(f"Generated {N} data points and saved to {data_filename}.")
print(f"True values: a = {a_true}, b = {b_true}")
