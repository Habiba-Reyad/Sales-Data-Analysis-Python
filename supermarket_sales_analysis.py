import pandas as pd
import matplotlib.pyplot as plt

# Create sales dataset
data = {
    'Product': ['Laptop', 'Phone', 'Tablet', 'Headphones', 'Smart Watch', 'Keyboard'],
    'Sales': [15000, 12000, 8000, 4000, 6000, 3000],
    'City': ['Cairo', 'Alex', 'Cairo', 'Mansoura', 'Alex', 'Cairo']
}

# Create DataFrame
df = pd.DataFrame(data)

# Display dataset
print(df)

# Total Sales
total_sales = df['Sales'].sum()
print("\nTotal Sales:", total_sales)

# Best selling product
best_product = df.loc[df['Sales'].idxmax()]
print("\nBest Selling Product:")
print(best_product)

# Sales by product
plt.figure(figsize=(8,5))
plt.bar(df['Product'], df['Sales'])
plt.title('Sales by Product')
plt.xlabel('Product')
plt.ylabel('Sales')
plt.show()

# Sales distribution
plt.figure(figsize=(6,6))
plt.pie(df['Sales'], labels=df['Product'], autopct='%1.1f%%')
plt.title('Sales Distribution')
plt.show()

# Sales by city
city_sales = df.groupby('City')['Sales'].sum()

plt.figure(figsize=(6,4))
plt.plot(city_sales.index, city_sales.values, marker='o')
plt.title('Sales by City')
plt.xlabel('City')
plt.ylabel('Sales')
plt.show()
