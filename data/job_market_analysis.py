import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load dataset (absolute path avoids path errors)
df = pd.read_csv(r"C:\Users\Samjhana\Desktop\AI-Job-Market-Analysis\notebook\ai-impact-jobs-layoff-risk-dataset.csv")

# Show first rows
print("First 5 rows:")
print(df.head())

# 2. Explore dataset
print("\nDataset Info:")
print(df.info())
print("\nMissing Values:")
print(df.isnull().sum())
print("\nSummary Statistics:")
print(df.describe())

# 3. Clean dataset
df = df.drop_duplicates()
df = df.fillna(df.median(numeric_only=True))

# 4. Analysis
if "Industry" in df.columns and "Routine_Task_Percentage" in df.columns:
    print("\nAverage Routine Task Percentage by Industry:")
    print(df.groupby("Industry")["Routine_Task_Percentage"].mean().sort_values(ascending=False))

if "Job_Role" in df.columns and "Creative_Task_Percentage" in df.columns:
    print("\nAverage Creativity Requirement by Job Role:")
    print(df.groupby("Job_Role")["Creative_Task_Percentage"].mean().sort_values(ascending=False))

if "Layoff_Risk" in df.columns:
    print("\nLayoff Risk Counts:")
    print(df["Layoff_Risk"].value_counts())

# 5. Visualizations
if "Industry" in df.columns and "Creative_Task_Percentage" in df.columns:
    plt.figure(figsize=(10,5))
    sns.barplot(x="Industry", y="Creative_Task_Percentage", data=df)
    plt.xticks(rotation=45)
    plt.title("Creativity Requirement by Industry")
    plt.tight_layout()
    plt.show()

if "Job_Level" in df.columns and "Routine_Task_Percentage" in df.columns:
    plt.figure(figsize=(10,5))
    sns.boxplot(x="Job_Level", y="Routine_Task_Percentage", data=df)
    plt.title("Routine Task Percentage by Job Level")
    plt.tight_layout()
    plt.show()

if "Layoff_Risk" in df.columns:
    plt.figure(figsize=(6,4))
    df["Layoff_Risk"].value_counts().plot(kind="bar", color="skyblue")
    plt.title("Layoff Risk Distribution")
    plt.tight_layout()
    plt.show()
