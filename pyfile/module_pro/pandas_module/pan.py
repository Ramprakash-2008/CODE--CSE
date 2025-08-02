import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Math': [78, 92, 56, 89],
    'Science': [83, 74, 65, 91],
    'English': [85, 67, 74, 88]
}

df = pd.DataFrame(data)
df['Average'] = df[['Math', 'Science', 'English']].mean(axis=1)
df['Result'] = df['Average'].apply(lambda x: 'Pass' if x >= 60 else 'Fail')

print("Topper:\n", df.loc[df['Average'].idxmax()])
print("\nResult Summary:\n", df[['Name', 'Average', 'Result']])
