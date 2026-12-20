import pandas as pd
import matplotlib.pyplot as plt

data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],

    'Revenue': [50000, 55000, 60000, 58000, 65000, 70000,
                75000, 72000, 80000, 85000, 90000, 95000],

    'Expenses': [30000, 32000, 35000, 33000, 38000, 40000,
                 42000, 41000, 45000, 47000, 50000, 52000],

    'Ad_Spend': [5000, 6000, 6500, 5500, 7000, 7500,
                 8000, 7800, 8500, 9000, 9500, 10000]
}

df = pd.DataFrame(data)

df['Profit'] = df['Revenue'] - df['Expenses']

category = ['Electronics', 'Clothing', 'Food', 'Furniture']
sales = [80000, 60000, 45000, 70000]

order_values = [
    500, 700, 800, 1000, 1200, 1500,
    1800, 2000, 2200, 2500, 2700, 3000,
    3200, 3500, 3800, 4000, 4500, 5000
]

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

axes[0, 0].plot(df['Month'], df['Revenue'],
                marker='o', label='Revenue')

axes[0, 0].plot(df['Month'], df['Expenses'],
                marker='s', label='Expenses')

axes[0, 0].set_title("Monthly Revenue vs Expenses")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Amount")
axes[0, 0].legend()
axes[0, 0].grid(True)

axes[0, 1].scatter(df['Ad_Spend'], df['Profit'],
                   label='Profit')

axes[0, 1].set_title("Advertising Spend vs Profit")
axes[0, 1].set_xlabel("Advertising Spend")
axes[0, 1].set_ylabel("Profit")
axes[0, 1].legend()
axes[0, 1].grid(True)

axes[1, 0].bar(category, sales, label='Sales')

axes[1, 0].set_title("Category-wise Sales")
axes[1, 0].set_xlabel("Category")
axes[1, 0].set_ylabel("Sales Amount")
axes[1, 0].legend()
axes[1, 0].grid(axis='y')

axes[1, 1].hist(order_values, bins=6,
                edgecolor='black', label='Orders')

axes[1, 1].set_title("Order Value Distribution")
axes[1, 1].set_xlabel("Order Value")
axes[1, 1].set_ylabel("Frequency")
axes[1, 1].legend()
axes[1, 1].grid(axis='y')

fig.suptitle("Executive Business Analytics Dashboard",
             fontsize=16)

plt.tight_layout()

plt.savefig("dashboard.png", dpi=300)

plt.show()

print("Dashboard saved successfully!")