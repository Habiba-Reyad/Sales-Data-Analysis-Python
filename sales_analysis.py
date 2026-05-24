import pandas as pd
import matplotlib.pyplot as plt

# Sample sales data
data = {
    'Product': ['Laptop', 'Phone', 'Tablet', 'Headphones', 'Smart Watch'],
    'Sales': [15000, 12000, 8000, 4000, 6000]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display data
print("Sales Data:")
print(df)

# Total sales
total_sales = df['Sales'].sum()
print("\nTotal Sales:", total_sales)

# Best selling product
best_product = df.loc[df['Sales'].idxmax()]
print("\nBest Selling Product:")
print(best_product)

# Create chart
plt.bar(df['Product'], df['Sales'])
plt.title('Sales Analysis')
plt.xlabel('Products')
plt.ylabel('Sales')
plt.show()
