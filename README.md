# Iris Dataset Analysis

## Task 1: Load and Explore
- The dataset was loaded from a CSV file (`iris.csv`) using pandas.  
- Error handling was included to catch missing or corrupted files.  
- The first few rows, dataset information, and missing values were checked.  
- Missing values (if any) were cleaned using `.dropna()`.

## Task 2: Basic Data Analysis
- Descriptive statistics (mean, median, standard deviation, etc.) were generated.  
- The dataset was grouped by **species**, and average values were calculated.  
- Findings:  
  - *Setosa* has the smallest petals.  
  - *Virginica* has the largest measurements.  
  - *Versicolor* lies between the two.

## Task 3: Data Visualization
Four visualizations were created to better understand the dataset:
1. **Line Chart** – Showed sepal length trend across the dataset.  
2. **Bar Chart** – Compared average petal length per species.  
3. **Histogram** – Displayed the distribution of sepal width.  
4. **Scatter Plot** – Visualized the relationship between sepal length and petal length, clearly separating species.

## Conclusion
- The Iris dataset was successfully loaded, cleaned, and analyzed.  
- Statistical analysis and visualizations confirmed clear differences between species.  
- These methods demonstrate the basics of data handling, analysis, and visualization in Python.
