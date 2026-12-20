# Q2: NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

data = np.random.randint(100, 1000, 120)

sales = data.reshape(30, 4)

print("30 Days Sales Data:")
print(sales)

weekly = sales.reshape(3, 10, 4)

print("\nWeekly Sales Data:")
print(weekly)

print("\nDaily Total:")
print(np.sum(sales, axis=1))

print("\nDaily Average:")
print(np.mean(sales, axis=1))

print("\nDaily Standard Deviation:")
print(np.std(sales, axis=1))

print("\nStore Total:")
print(np.sum(sales, axis=0))

print("\nStore Average:")
print(np.mean(sales, axis=0))

print("\nStore Standard Deviation:")
print(np.std(sales, axis=0))

print("\nMaximum Sales Store:")
print(np.argmax(np.sum(sales, axis=0)) + 1)

print("\nFirst Week Sales:")
print(weekly[0])

print("\nFirst Store Sales:")
print(sales[:, 0])

limit = np.percentile(sales, 90)

outliers = sales[sales > limit]

print("\n90th Percentile:", limit)
print("Outliers:", outliers)

tax = sales * 0.10

print("\n10% Tax:")
print(tax)

total = sales + tax

print("\nSales with Tax:")
print(total)

share = sales / np.sum(sales, axis=1, keepdims=True) * 100

print("\nDaily Percentage Share:")
print(share)

sales = sales.astype(float)

sales[0, 0] = np.nan
sales[1, 1] = np.nan

median = np.nanmedian(sales)

sales = np.where(np.isnan(sales), median, sales)

print("\nData After Replacing Missing Values:")
print(sales)