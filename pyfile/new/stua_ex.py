import pandas as pd

# Student data
students = {
    "name": ["Ram", "Priya", "Amit", "Sneha", "Karan", "Anjali", "Ravi", "Meena", "Vikram", "Pooja"],
    "age":  [17,    16,      18,     17,      16,      17,       18,    15,      17,       16],
    "marks": [
        [88, 92, 85, 90, 87],  # Ram
        [78, 90, 84, 82, 80],  # Priya
        [82, 76, 91, 79, 85],  # Amit
        [95, 89, 93, 94, 90],  # Sneha
        [67, 72, 70, 68, 65],  # Karan
        [90, 94, 89, 92, 91],  # Anjali
        [76, 80, 85, 82, 78],  # Ravi
        [88, 85, 83, 87, 84],  # Meena
        [70, 68, 75, 72, 69],  # Vikram
        [92, 96, 94, 95, 93]   # Pooja
    ]
}

# Create DataFrame
df = pd.DataFrame(students)

# Calculate total and average
df["Total Marks"] = df["marks"].apply(sum)
df["Average Marks"] = df["marks"].apply(lambda x: round(sum(x)/len(x), 2))

# Add rank (1 = highest)
df["Rank"] = df["Total Marks"].rank(method='min', ascending=False).astype(int)

# Drop 'marks' column
df.drop(columns=["marks"], inplace=True)

# Sort by Rank
df.sort_values("Rank", inplace=True)

# Save to Excel
df.to_excel(r"C:/Users/ADMIN/Documents/pyfile/module_pro/pandas_module/rank_list_pandas/students_ranked.xlsx", index=False)


print("✅ Excel file 'students_ranked.xlsx' created successfully.")
