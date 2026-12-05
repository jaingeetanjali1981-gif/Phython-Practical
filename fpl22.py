import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

n = int(input().strip())
records = []

for _ in range(n):
    parts = input().strip().split()
    label = parts[0]
    sales = float(parts[1])
    records.append({
        "label": label,
        "sales": sales
    })

df = pd.DataFrame(records)

# Preserve input order explicitly
labels = df["label"].tolist()

# 1. Matplotlib line chart
plt.figure(figsize=(8, 5))
plt.plot(df["label"], df["sales"], marker="o")
plt.title("Sales Trend by Label")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# 2. Seaborn bar chart
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="label", y="sales", order=labels)
plt.title("Sales Comparison by Label")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

# Total sales and highest sales label (first occurrence on ties)
total_sales = df["sales"].sum()
max_idx = df["sales"].idxmax()
top_label = df.loc[max_idx, "label"]

print(f"Total Sales: {total_sales:.2f}")
print(f"Highest Sales Label: {top_label}")