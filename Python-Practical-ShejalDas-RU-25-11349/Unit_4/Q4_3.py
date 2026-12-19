# Name: Shejal Das | Roll No: RU-25-11349 | Unit: 4 | Question: 4.3
# NumPy numerical sales/weather matrix analyzer
import numpy as np

np.random.seed(10)
data = np.random.randint(10, 100, 120)
matrix = data.reshape(30, 4)
weekly = matrix.reshape(3, 10, 4)

print("30-day matrix:\n", matrix)
print("Weekly view shape:", weekly.shape)
print("Row-wise sums:", matrix.sum(axis=1))
print("Column-wise means:", matrix.mean(axis=0))
print("Column-wise standard deviation:", matrix.std(axis=0))
print("Maximum store index per day:", matrix.argmax(axis=1))
print("Week 1, Store 1 values:", weekly[0, :, 0])
print("Store 2 values:", matrix[:, 1])

threshold = np.percentile(matrix, 90)
print("Outliers above 90th percentile:", matrix[matrix > threshold])
normalized = matrix / matrix.sum(axis=1, keepdims=True) * 100
print("Daily percentage share:\n", normalized.round(2))

matrix = matrix.astype(float)
matrix[0, 0] = np.nan
median = np.nanmedian(matrix, axis=0)
inds = np.where(np.isnan(matrix))
matrix[inds] = np.take(median, inds[1])
print("Invalid value replaced with column median. First row:", matrix[0])
