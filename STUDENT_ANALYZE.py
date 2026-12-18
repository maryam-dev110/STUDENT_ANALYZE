import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Sample Data banayein
data = {
    'Student': ['Ali', 'Sara', 'Ahmed', 'Zara', 'Bilal', 'Hina', 'Usman', 'Ayesha'],
    'Math': [85, 92, 76, 95, 68, 89, 74, 91],

    'Science':[90, 84, 96, 72, 85, 79, 88,92],
    'English': [78, 88, 82, 94, 70, 90, 75, 86]
}

df = pd.DataFrame(data)

# 2. Average aur Grade nikalna
df['Average'] = df[['Math', 'Science', 'English']].mean(axis=1).round(2)
df['Result'] = df['Average'].apply(lambda x: 'Pass' if x >= 75 else 'Needs Improvement')

print("--- Student Performance Report ---")
print(df)

# 3. Seaborn se Chart banana aur save karna
sns.set_theme(style="whitegrid")
plt.figure(figsize=(8, 5))
sns.barplot(x='Student', y='Average', data=df, palette='viridis')
plt.title('Student Average Marks Comparison')
plt.ylabel('Average Score')
plt.savefig('performance_chart.png')
plt.show()
