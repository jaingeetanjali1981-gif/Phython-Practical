import pandas as pd

n = int(input().strip())
records = []

for _ in range(n):
    parts = input().strip().split()
    name = parts[0]
    marks = float(parts[1])
    attendance = float(parts[2])
    records.append({
        "name": name,
        "marks": marks,
        "attendance": attendance
    })

df = pd.DataFrame(records)

eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)]

if eligible.empty:
    print("No Eligible Students")
else:
    eligible = eligible.sort_values(
        by=["marks", "name"],
        ascending=[False, True]
    )
    for _, row in eligible.iterrows():
        marks_val = int(row["marks"]) if float(row["marks"]).is_integer() else row["marks"]
        att_val = int(row["attendance"]) if float(row["attendance"]).is_integer() else row["attendance"]
        print(f"{row['name']} {marks_val} {att_val}")
    print(f"Total Eligible Students: {len(eligible)}")