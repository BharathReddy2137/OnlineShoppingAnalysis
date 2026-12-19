
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_data.csv")

# Create folder for charts
os.makedirs("visualizations/charts", exist_ok=True)

sns.set_theme(style="whitegrid")

# Chart 1: Revenue Distribution
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="Revenue")
plt.title("Online Shopping Revenue Distribution")
plt.xlabel("Purchase Made")
plt.ylabel("Number of Visitors")
plt.savefig("visualizations/charts/revenue_distribution.png")
plt.close()

# Chart 2: Monthly Visitor Distribution
month_columns = [col for col in df.columns if col.startswith("Month_")]
monthly_counts = df[month_columns].sum().sort_values(ascending=False)

plt.figure(figsize=(9, 5))
sns.barplot(x=monthly_counts.index, y=monthly_counts.values)
plt.title("Visitors by Month")
plt.xlabel("Month")
plt.ylabel("Number of Visitors")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/charts/monthly_visitors.png")
plt.close()

# Chart 3: Visitor Type Distribution
visitor_columns = [
    col for col in df.columns if col.startswith("VisitorType_")
]
visitor_counts = df[visitor_columns].sum()

plt.figure(figsize=(7, 5))
sns.barplot(x=visitor_counts.index, y=visitor_counts.values)
plt.title("Visitor Type Distribution")
plt.xlabel("Visitor Type")
plt.ylabel("Number of Visitors")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("visualizations/charts/visitor_types.png")
plt.close()

# Chart 4: Page Values vs Revenue
plt.figure(figsize=(7, 5))
sns.boxplot(data=df, x="Revenue", y="PageValues")
plt.title("Page Values vs Purchase")
plt.xlabel("Purchase Made")
plt.ylabel("Page Value")
plt.savefig("visualizations/charts/page_values.png")
plt.close()

# Chart 5: Weekend vs Revenue
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="Weekend", hue="Revenue")
plt.title("Weekend Shopping Behaviour")
plt.xlabel("Weekend")
plt.ylabel("Number of Visitors")
plt.savefig("visualizations/charts/weekend_revenue.png")
plt.close()

print("SUCCESS: 5 charts created!")
print("Charts saved inside visualizations/charts/")
