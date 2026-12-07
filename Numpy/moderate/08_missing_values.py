import numpy as np

temperatures = np.array([29.5, 30.0, np.nan, 31.2, np.nan, 28.7, 30.5])

print("Original temperatures:", temperatures)
print("Missing-value positions:", np.where(np.isnan(temperatures))[0])
print("Number of missing values:", np.isnan(temperatures).sum())
print("Average ignoring missing values:", np.nanmean(temperatures))

# Replace missing values with the mean of the available values.
filled = np.where(np.isnan(temperatures), np.nanmean(temperatures), temperatures)
print("After filling missing values:", filled)
