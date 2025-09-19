# Task 1: Load and Explore the Dataset
# import necessary libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load the dataset from CSV
try:
    df = pd.read_csv("iris.csv")
    print("Dataset loaded successfully!")
except FileNotFoundError:
    print(" Error: iris.csv file not found. Please check the file path.")
    exit()
except Exception as e:
    print(" Error loading dataset:", e)
    exit()

# Step 2: Inspect the dataset
print("\nFirst 5 rows:")
print(df.head())
# 
print("\nDataset information:")
print(df.info())
# 
print("\nMissing values:")
print(df.isnull().sum())

# Clean missing values (if any)
df = df.dropna()


# Task 2: Basic Data Analysis
# 
print("\nBasic statistics:")
print(df.describe())
# 
print("\nAverage values grouped by species:")
print(df.groupby("species").mean(numeric_only=True))


# Task 3: Data Visualization
# 
# 1. Line chart (index vs sepal_length)
plt.plot(df.index, df["sepal_length"], label="Sepal Length")
plt.title("Sepal Length Trend")
plt.xlabel("Index")
plt.ylabel("Sepal Length (cm)")
plt.legend()
plt.show()

# 2. Bar chart (average petal length per species)
sns.barplot(x="species", y="petal_length", data=df, estimator="mean")
plt.title("Average Petal Length per Species")
plt.show()

# 3. Histogram (distribution of sepal width)
plt.hist(df["sepal_width"], bins=15, color="skyblue", edgecolor="black")
plt.title("Distribution of Sepal Width")
plt.xlabel("Sepal Width (cm)")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter plot (sepal length vs petal length, by species)
sns.scatterplot(x="sepal_length", y="petal_length", hue="species", data=df)
plt.title("Sepal Length vs Petal Length")
plt.show()
