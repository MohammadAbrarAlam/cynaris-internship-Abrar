# 📊 Week 4 — Day 1: Descriptive Statistics

Part of the **Cynaris Solutions Pvt. Ltd. – Data Analyst Internship** learning program.

## 1. Project Overview

Apply descriptive statistics to summarize, understand, and communicate patterns in real-world datasets. This practice covers measures of central tendency, measures of spread, distribution shapes, percentiles, quartiles, and box plots using Python.

## 2. Learning Objectives

- Calculate mean, median, mode, variance, and standard deviation.
- Create and interpret frequency distributions.
- Identify normal, positively skewed, negatively skewed, and bimodal distributions.
- Calculate and interpret percentiles, quartiles, and the interquartile range (IQR).
- Read box plots and identify potential outliers.
- Compare the distributions of two groups using side-by-side box plots.
- Explain statistical findings in a business context.

## 3. Tools & Technologies

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Git & GitHub

## 4. Dataset Overview

For practice, create a small student marks dataset. The same workflow can later be applied to sales, salaries, customer spending, delivery times, or other business data.

| Column | Description |
|---|---|
| Student | Student name |
| Group | Class or group |
| Marks | Marks scored by the student |

## 5. Setup & Create the Dataset

### Step 1: Install the libraries

Run this command in your terminal or notebook if the packages are not already installed:

```bash
pip install pandas numpy matplotlib jupyter
```

### Step 2: Import the libraries

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
```

### Step 3: Create a DataFrame

```python
data = {
    "Student": [
        "Rahul", "Amit", "Priya", "Neha", "Rohit",
        "Anjali", "Vikas", "Karan", "Pooja", "Sneha"
    ],
    "Group": [
        "A", "A", "A", "A", "A",
        "B", "B", "B", "B", "B"
    ],
    "Marks": [35, 40, 45, 50, 55, 60, 65, 70, 80, 90]
}

df = pd.DataFrame(data)

print(df)
```

### Step 4: Inspect the dataset

```python
print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())
```

`describe()` gives a quick statistical summary of numerical columns. Always check the data and missing values before interpreting the results.

---

## 6. Mean (Average)

### What is mean?

The **mean** is the arithmetic average of a dataset. Add all observations and divide the sum by the number of observations.

### Why is it important?

- Summarizes a dataset using one average value.
- Helps compare performance across groups or time periods.
- Is used in further calculations such as variance and standard deviation.
- Gives businesses a quick overview of typical numerical performance.

### Real-world applications

- **Education:** Average marks of students.
- **Retail:** Average daily sales or order value.
- **HR:** Average employee salary.
- **Operations:** Average delivery time.

### Formula

\[
\text{Mean} = \frac{\sum_{i=1}^{n} x_i}{n}
\]

Where \(x_i\) is each observation and \(n\) is the number of observations.

### Practice: Calculate mean step by step

**Step 1 — Select the numerical column**

```python
marks = df["Marks"]
```

**Step 2 — Calculate using NumPy**

```python
mean_numpy = np.mean(marks)
print("Mean using NumPy:", mean_numpy)
```

**Step 3 — Calculate using Pandas**

```python
mean_pandas = df["Marks"].mean()
print("Mean using Pandas:", mean_pandas)
```

**Step 4 — Visualize the mean**

```python
plt.figure(figsize=(8, 4))
plt.hist(marks, bins=5, edgecolor="black")
plt.axvline(mean_numpy, linestyle="--", linewidth=2,
            label=f"Mean = {mean_numpy:.2f}")
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.show()
```

**Interpretation:** The mean gives the average marks in this dataset. It can be pulled upward or downward by unusually high or low values.

---

## 7. Median

### What is median?

The **median** is the middle value after arranging observations in ascending or descending order. If there is an even number of observations, it is the average of the two middle values.

### Why is it important?

- Represents the centre of an ordered dataset.
- Is less affected by extreme values than the mean.
- Is useful when data is skewed.
- Often describes a typical value better when a few observations are unusually large or small.

### Real-world applications

- **Salary analysis:** Median salary is often more representative when a few people earn extremely high salaries.
- **Property:** Median house price.
- **Retail:** Median customer spending.
- **Delivery:** Median delivery time when a few orders are severely delayed.

### Formula

For odd \(n\):

\[
\text{Median} = x_{(n+1)/2}
\]

For even \(n\):

\[
\text{Median} =
\frac{x_{(n/2)} + x_{(n/2)+1}}{2}
\]

Here, values are sorted before selecting the middle position.

### Practice: Calculate median step by step

**Step 1 — Sort the marks**

```python
sorted_marks = sorted(df["Marks"])
print(sorted_marks)
```

**Step 2 — Calculate using NumPy**

```python
median_numpy = np.median(df["Marks"])
print("Median using NumPy:", median_numpy)
```

**Step 3 — Calculate using Pandas**

```python
median_pandas = df["Marks"].median()
print("Median using Pandas:", median_pandas)
```

**Step 4 — Visualize the median**

```python
plt.figure(figsize=(8, 4))
plt.hist(df["Marks"], bins=5, edgecolor="black")
plt.axvline(median_numpy, linestyle="--", linewidth=2,
            label=f"Median = {median_numpy:.2f}")
plt.title("Student Marks with Median")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.show()
```

**Interpretation:** Approximately half the observations are at or below the median and half are at or above it.

---

## 8. Mode

### What is mode?

The **mode** is the value that occurs most frequently in a dataset. A dataset can have one mode, multiple modes, or no mode if no value occurs more often than the others.

### Why is it important?

- Identifies the most common value or category.
- Works with categorical data as well as numerical data.
- Helps businesses understand popular products, choices, or behaviours.

### Real-world applications

- **Retail:** Most frequently sold product size.
- **Customer analytics:** Most common payment method.
- **Education:** Most frequently obtained marks.
- **Operations:** Most common customer complaint category.

### Formula

\[
\text{Mode} = \text{value with the highest frequency}
\]

### Practice: Calculate mode step by step

Use a small dataset with repeated values so that the mode is visible.

**Step 1 — Create sample values**

```python
scores = pd.Series([40, 50, 50, 60, 60, 60, 70, 80])
```

**Step 2 — Calculate using Pandas**

```python
mode_pandas = scores.mode()
print("Mode using Pandas:")
print(mode_pandas)
```

**Step 3 — Calculate frequencies**

```python
print(scores.value_counts().sort_index())
```

**Step 4 — Visualize the frequency**

```python
frequency = scores.value_counts().sort_index()

plt.figure(figsize=(8, 4))
plt.bar(frequency.index.astype(str), frequency.values,
        edgecolor="black")
plt.title("Frequency of Scores")
plt.xlabel("Score")
plt.ylabel("Count")
plt.show()
```

**Interpretation:** The mode is 60 because it occurs more often than any other score in this example. Pandas `mode()` returns all modes if there is a tie.

---

## 9. Variance

### What is variance?

**Variance** measures how spread out observations are from the mean. It is calculated by averaging the squared differences between each value and the mean.

### Why is it important?

- Measures data variability or consistency.
- Helps compare how spread out two datasets are.
- Supports risk and quality analysis.
- Is the basis for standard deviation.

### Real-world applications

- **Finance:** Understanding variability in investment returns.
- **Quality control:** Measuring variation in product dimensions.
- **Education:** Comparing consistency in marks across classes.
- **Business:** Understanding variation in daily sales.

### Formula

Population variance:

\[
\sigma^2 = \frac{\sum_{i=1}^{N}(x_i-\mu)^2}{N}
\]

Sample variance:

\[
s^2 = \frac{\sum_{i=1}^{n}(x_i-\bar{x})^2}{n-1}
\]

Population variance divides by \(N\). Sample variance divides by \(n-1\), applying Bessel's correction when estimating population variance from a sample.

### Practice: Calculate variance step by step

**Step 1 — Calculate population variance using NumPy**

```python
population_variance = np.var(df["Marks"], ddof=0)
print("Population variance:", population_variance)
```

**Step 2 — Calculate sample variance using NumPy**

```python
sample_variance = np.var(df["Marks"], ddof=1)
print("Sample variance:", sample_variance)
```

**Step 3 — Calculate using Pandas**

```python
print("Sample variance:", df["Marks"].var())
print("Population variance:", df["Marks"].var(ddof=0))
```

**Step 4 — Visualize deviations from the mean**

```python
mean_value = df["Marks"].mean()

plt.figure(figsize=(8, 4))
plt.scatter(df.index, df["Marks"], label="Student marks")
plt.axhline(mean_value, linestyle="--",
            label=f"Mean = {mean_value:.2f}")
plt.title("Marks and Their Distance from the Mean")
plt.xlabel("Student index")
plt.ylabel("Marks")
plt.legend()
plt.grid(alpha=0.3)
plt.show()
```

**Interpretation:** A larger variance means observations are more spread out around the mean. Variance is measured in squared units, such as marks².

---

## 10. Standard Deviation

### What is standard deviation?

**Standard deviation (SD)** measures how far observations typically spread around the mean. It is the square root of variance and is expressed in the same unit as the original data.

### Why is it important?

- Explains how consistent or variable data is.
- Makes spread easier to interpret than variance because it uses the original unit.
- Helps compare variability across groups measured in the same units.
- Supports monitoring, forecasting, and risk analysis.

### Real-world applications

- **Finance:** Volatility of investment returns.
- **Manufacturing:** Consistency of product measurements.
- **Education:** Variation in student marks.
- **Delivery operations:** Consistency of delivery times.

### Formula

Population standard deviation:

\[
\sigma = \sqrt{\frac{\sum_{i=1}^{N}(x_i-\mu)^2}{N}}
\]

Sample standard deviation:

\[
s = \sqrt{\frac{\sum_{i=1}^{n}(x_i-\bar{x})^2}{n-1}}
\]

### Practice: Calculate standard deviation step by step

**Step 1 — Calculate using NumPy**

```python
population_sd = np.std(df["Marks"], ddof=0)
sample_sd = np.std(df["Marks"], ddof=1)

print("Population SD:", population_sd)
print("Sample SD:", sample_sd)
```

**Step 2 — Calculate using Pandas**

```python
print("Sample SD:", df["Marks"].std())
print("Population SD:", df["Marks"].std(ddof=0))
```

**Step 3 — Visualize mean ± one standard deviation**

```python
mean_value = df["Marks"].mean()
sd_value = df["Marks"].std()  # sample standard deviation

plt.figure(figsize=(8, 4))
plt.hist(df["Marks"], bins=5, edgecolor="black")
plt.axvline(mean_value, linestyle="--",
            label=f"Mean = {mean_value:.2f}")
plt.axvline(mean_value - sd_value, linestyle=":",
            label="Mean - 1 SD")
plt.axvline(mean_value + sd_value, linestyle=":",
            label="Mean + 1 SD")
plt.title("Marks with Mean and Standard Deviation")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.legend()
plt.show()
```

**Interpretation:** A low standard deviation means values are relatively close to the mean. A high standard deviation means values are more spread out. The 68% rule applies approximately to normally distributed data, not every dataset.

---

## 11. Frequency Distribution

### What is frequency distribution?

A **frequency distribution** is a table or graph that shows how often each value or range of values occurs in a dataset.

### Why is it important?

- Summarizes large datasets into understandable groups.
- Reveals common values and patterns.
- Helps identify distribution shape, gaps, and unusual observations.
- Makes comparisons easier.

### Real-world applications

- **Retail:** Number of orders in different price ranges.
- **Education:** Number of students in each marks range.
- **HR:** Employees in salary bands.
- **Operations:** Number of deliveries within time intervals.

### Formula

\[
\text{Frequency} = \text{count of observations in a value or class}
\]

### Practice: Create a frequency distribution step by step

**Step 1 — Create marks intervals**

```python
bins = [0, 40, 50, 60, 70, 80, 100]
```

**Step 2 — Group observations into intervals**

```python
frequency_table = pd.cut(
    df["Marks"],
    bins=bins,
    include_lowest=True
).value_counts().sort_index()

print(frequency_table)
```

**Step 3 — Plot a histogram**

```python
plt.figure(figsize=(8, 4))
plt.hist(df["Marks"], bins=bins, edgecolor="black")
plt.title("Frequency Distribution of Student Marks")
plt.xlabel("Marks interval")
plt.ylabel("Frequency")
plt.grid(axis="y", alpha=0.3)
plt.show()
```

**Interpretation:** The frequency table and histogram show how many observations fall in each interval. The appearance can change depending on the selected bin widths.

---

## 12. Normal Distribution

### What is normal distribution?

A **normal distribution** is a symmetric, bell-shaped probability distribution in which values cluster around the mean. In an ideal normal distribution, mean, median, and mode are equal.

### Why is it important?

- Provides a reference model for understanding variation.
- Is used in statistical tests and confidence intervals under suitable assumptions.
- Helps identify whether data is approximately symmetric and bell-shaped.
- Supports quality monitoring and modelling.

### Real-world applications

- **Manufacturing:** Variation in product dimensions.
- **Education:** Exam scores may sometimes be approximately normal.
- **Analytics:** Modelling measurement errors.
- **Research:** Statistical inference when model assumptions are appropriate.

### Key properties

For an ideal normal distribution:

- Mean = Median = Mode.
- The curve is symmetric around the mean.
- Approximately 68% of values fall within 1 standard deviation of the mean.
- Approximately 95% fall within 2 standard deviations.
- Approximately 99.7% fall within 3 standard deviations.

These percentages are the empirical rule and apply to normally distributed data.

### Practice: Visualize a normal distribution step by step

**Step 1 — Generate sample data**

```python
np.random.seed(42)

normal_data = np.random.normal(
    loc=50,      # mean
    scale=10,    # standard deviation
    size=1000
)
```

**Step 2 — Calculate descriptive statistics**

```python
print("Mean:", np.mean(normal_data))
print("Median:", np.median(normal_data))
print("Standard deviation:", np.std(normal_data))
```

**Step 3 — Plot the histogram**

```python
plt.figure(figsize=(8, 4))
plt.hist(normal_data, bins=30, density=True, edgecolor="black")
plt.title("Approximately Normal Distribution")
plt.xlabel("Value")
plt.ylabel("Density")
plt.show()
```

**Interpretation:** The generated sample should look roughly bell-shaped and symmetric. Random samples will not be perfectly symmetric.

---

## 13. Skewed Distribution

### What is skewness?

**Skewness** describes the asymmetry of a distribution. A distribution is skewed when one tail is longer than the other.

### Why is it important?

- Shows whether data is balanced or asymmetric.
- Helps decide whether mean or median better represents the centre.
- Can reveal unusually high or low values.
- Helps analysts choose suitable summaries and visualizations.

### Real-world applications

- **Income:** A small number of very high incomes can create right skew.
- **Delivery time:** A few very delayed orders can create right skew.
- **Customer spending:** A few high-spending customers can create right skew.
- **Test scores:** A test that most students find difficult may create left skew.

### A. Positive Skew (Right-Skewed)

**Definition:** A positively skewed distribution has a longer tail toward the right, where a few unusually high values may occur.

Typical relationship:

\[
\text{Mode} < \text{Median} < \text{Mean}
\]

This is a common pattern, not a rule for every dataset.

**Real-world example:** Most customers spend modest amounts, while a few customers spend much more.

**Practice:**

```python
np.random.seed(42)

positive_skew = np.random.lognormal(
    mean=2, sigma=0.6, size=1000
)

print("Mean:", np.mean(positive_skew))
print("Median:", np.median(positive_skew))
print("Skewness:", pd.Series(positive_skew).skew())

plt.figure(figsize=(8, 4))
plt.hist(positive_skew, bins=35, edgecolor="black")
plt.title("Positive (Right) Skewed Distribution")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.show()
```

**Interpretation:** The long right tail is caused by relatively few large values. The mean is often greater than the median.

### B. Negative Skew (Left-Skewed)

**Definition:** A negatively skewed distribution has a longer tail toward the left, where a few unusually low values may occur.

Typical relationship:

\[
\text{Mean} < \text{Median} < \text{Mode}
\]

This is a common pattern, not a rule for every dataset.

**Real-world example:** Most students score highly on an easy exam, while a few students receive very low marks.

**Practice:**

```python
np.random.seed(42)

negative_skew = 100 - np.random.lognormal(
    mean=2, sigma=0.6, size=1000
)

print("Mean:", np.mean(negative_skew))
print("Median:", np.median(negative_skew))
print("Skewness:", pd.Series(negative_skew).skew())

plt.figure(figsize=(8, 4))
plt.hist(negative_skew, bins=35, edgecolor="black")
plt.title("Negative (Left) Skewed Distribution")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.show()
```

**Interpretation:** The long left tail is caused by relatively few low values. The mean is often less than the median.

### Step 3 — Compare positive and negative skew

```python
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

axes[0].hist(positive_skew, bins=30, edgecolor="black")
axes[0].set_title("Positive Skew (Right Tail)")
axes[0].set_xlabel("Value")
axes[0].set_ylabel("Frequency")

axes[1].hist(negative_skew, bins=30, edgecolor="black")
axes[1].set_title("Negative Skew (Left Tail)")
axes[1].set_xlabel("Value")
axes[1].set_ylabel("Frequency")

plt.tight_layout()
plt.show()
```

---

## 14. Bimodal Distribution

### What is bimodal distribution?

A **bimodal distribution** has two distinct peaks (two modes) in its frequency distribution. It can indicate that the data contains two groups or processes.

### Why is it important?

- Reveals possible subgroups in a dataset.
- Helps identify different customer or employee segments.
- Prevents analysts from assuming all observations come from one group.
- Encourages further investigation into the reasons for two peaks.

### Real-world applications

- **Customer analytics:** Two customer groups with different spending patterns.
- **Education:** Scores from two classes with different preparation levels.
- **HR:** Salaries from two job levels or departments.
- **Retail:** Demand patterns from two different customer segments.

### Practice: Generate and plot bimodal data

**Step 1 — Generate two groups**

```python
np.random.seed(42)

group_1 = np.random.normal(loc=30, scale=5, size=500)
group_2 = np.random.normal(loc=70, scale=5, size=500)

bimodal_data = np.concatenate([group_1, group_2])
```

**Step 2 — Plot the distribution**

```python
plt.figure(figsize=(8, 4))
plt.hist(bimodal_data, bins=35, edgecolor="black")
plt.title("Bimodal Distribution")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.show()
```

**Interpretation:** Two visible peaks suggest two clusters in the data. Investigate group labels or other variables to understand why the groups differ. A histogram with two peaks does not by itself prove there are exactly two underlying populations.

---

## 15. Percentiles

### What is a percentile?

A **percentile** is a value below which a specified percentage of observations in a dataset falls. For example, the 80th percentile is a value at or below which approximately 80% of observations lie.

A percentile is not the same as a percentage score. Being at the 80th percentile does not mean scoring 80 marks.

### Why is it important?

- Shows the relative position of an observation.
- Helps compare an individual with a larger group.
- Describes the distribution without assuming it is normal.
- Helps set thresholds for business performance.

### Real-world applications

- **Education:** Comparing a student's marks with other students.
- **HR:** Comparing salary levels across employees.
- **Web analytics:** Understanding page-load times at the 90th or 95th percentile.
- **Retail:** Studying customer spending thresholds.

### Formula / notation

The \(p\)th percentile is commonly written as:

\[
P_p = \text{value at percentile } p
\]

The exact calculation can vary by statistical software and percentile method, especially for small datasets.

### Practice: Calculate percentiles step by step

**Step 1 — Calculate with NumPy**

```python
marks = df["Marks"]

p25 = np.percentile(marks, 25)
p50 = np.percentile(marks, 50)
p75 = np.percentile(marks, 75)
p90 = np.percentile(marks, 90)

print("25th percentile:", p25)
print("50th percentile:", p50)
print("75th percentile:", p75)
print("90th percentile:", p90)
```

**Step 2 — Calculate with Pandas**

```python
print(df["Marks"].quantile([0.25, 0.50, 0.75, 0.90]))
```

**Step 3 — Interpret the result**

If a value is at the 90th percentile, approximately 90% of observations are at or below that value, and approximately 10% are above it. Ties and interpolation methods can affect exact interpretations.

---

## 16. Quartiles

### What are quartiles?

**Quartiles** divide an ordered dataset into four parts. The three cut points are Q1, Q2, and Q3.

- **Q1:** 25th percentile; approximately 25% of observations are at or below it.
- **Q2:** 50th percentile; the median.
- **Q3:** 75th percentile; approximately 75% of observations are at or below it.

### Why are they important?

- Summarize the centre and spread of data.
- Help compare groups.
- Are used to calculate IQR.
- Help identify potential outliers.

### Real-world applications

- **Salary analysis:** Compare lower, middle, and upper salary ranges.
- **Education:** Understand the spread of student marks.
- **Retail:** Compare customer spending distributions.
- **Operations:** Analyze delivery or service times.

### Formula / relationship

\[
Q1 = P_{25}, \quad Q2 = P_{50}, \quad Q3 = P_{75}
\]

### Practice: Calculate quartiles step by step

**Step 1 — Use Pandas**

```python
q1 = df["Marks"].quantile(0.25)
q2 = df["Marks"].quantile(0.50)
q3 = df["Marks"].quantile(0.75)

print("Q1:", q1)
print("Q2:", q2)
print("Q3:", q3)
```

**Step 2 — Use NumPy**

```python
q1, q2, q3 = np.percentile(df["Marks"], [25, 50, 75])
print(q1, q2, q3)
```

**Step 3 — Interpret the quartiles**

Use the values to describe the lower quarter, middle of the dataset, and upper quarter. Quartile algorithms can differ slightly between tools and methods.

---

## 17. Interquartile Range (IQR)

### What is IQR?

The **interquartile range (IQR)** measures the spread of the middle 50% of observations. It is the difference between the third and first quartiles.

### Why is it important?

- Measures spread while being less affected by extreme values than the range.
- Helps identify potential outliers.
- Is useful for skewed data.
- Forms the basis of the box plot.

### Real-world applications

- **Salary analysis:** Measure the spread of the middle half of salaries.
- **Retail:** Understand the middle 50% of order values.
- **Quality control:** Flag unusually high or low measurements.
- **Operations:** Study the typical spread of delivery times.

### Formula

\[
IQR = Q3 - Q1
\]

Potential outlier fences:

\[
\text{Lower Fence} = Q1 - 1.5 \times IQR
\]

\[
\text{Upper Fence} = Q3 + 1.5 \times IQR
\]

### Practice: Calculate IQR step by step

**Step 1 — Calculate Q1 and Q3**

```python
q1 = df["Marks"].quantile(0.25)
q3 = df["Marks"].quantile(0.75)
```

**Step 2 — Calculate IQR**

```python
iqr = q3 - q1
print("IQR:", iqr)
```

**Step 3 — Calculate the fences**

```python
lower_fence = q1 - 1.5 * iqr
upper_fence = q3 + 1.5 * iqr

print("Lower fence:", lower_fence)
print("Upper fence:", upper_fence)
```

**Step 4 — Identify potential outliers**

```python
outliers = df[
    (df["Marks"] < lower_fence) |
    (df["Marks"] > upper_fence)
]

print(outliers)
```

**Interpretation:** Values outside the fences are potential outliers, not automatically incorrect records. Investigate them before deciding whether to keep, correct, or remove them.

---

## 18. Box Plot (Box-and-Whisker Plot)

### What is a box plot?

A **box plot** is a chart that summarizes a numerical distribution using the median, quartiles, whiskers, and potential outliers.

### Main parts of a box plot

- **Q1:** Left or lower edge of the box.
- **Median (Q2):** Line inside the box.
- **Q3:** Right or upper edge of the box.
- **IQR:** Length or height of the box, equal to Q3 − Q1.
- **Whiskers:** Extend to the most extreme observations within the 1.5 × IQR fences in the standard Tukey box plot.
- **Potential outliers:** Individual points beyond the whiskers.

The whiskers do not necessarily show the absolute minimum and maximum. Their exact definition depends on the plotting convention.

### Why is it important?

- Summarizes a distribution compactly.
- Makes spread and median easy to compare.
- Can reveal skewness and potential outliers.
- Is useful for comparing two or more groups.

### Real-world applications

- **HR:** Compare salary distributions across departments.
- **Education:** Compare marks across classrooms.
- **Retail:** Compare order values across marketplaces.
- **Operations:** Compare delivery times across delivery partners.

### Practice A: Create a box plot step by step

**Step 1 — Create a box plot using Matplotlib**

```python
plt.figure(figsize=(8, 4))
plt.boxplot(df["Marks"], vert=False)
plt.title("Box Plot of Student Marks")
plt.xlabel("Marks")
plt.grid(axis="x", alpha=0.3)
plt.show()
```

**Step 2 — Calculate the five-number summary**

```python
five_number_summary = {
    "Minimum": df["Marks"].min(),
    "Q1": df["Marks"].quantile(0.25),
    "Median": df["Marks"].median(),
    "Q3": df["Marks"].quantile(0.75),
    "Maximum": df["Marks"].max()
}

print(pd.Series(five_number_summary))
```

**Step 3 — Interpret the box plot**

- A longer upper whisker or upper half of the box can indicate right-side spread.
- A longer lower whisker or lower half of the box can indicate left-side spread.
- A point beyond a whisker is a potential outlier.
- A wider box means the middle 50% of observations are more spread out.

A box plot gives clues about shape, but a histogram is often better for seeing peaks and whether a distribution is bimodal.

### Practice B: Compare two groups using side-by-side box plots

**Step 1 — Create two sample groups**

```python
group_a = [35, 40, 45, 50, 55, 60, 65]
group_b = [45, 55, 60, 65, 70, 75, 90]
```

**Step 2 — Plot both groups**

```python
plt.figure(figsize=(8, 4))

plt.boxplot(
    [group_a, group_b],
    tick_labels=["Group A", "Group B"]
)

plt.title("Comparison of Marks Across Two Groups")
plt.xlabel("Group")
plt.ylabel("Marks")
plt.grid(axis="y", alpha=0.3)
plt.show()
```

**Step 3 — Interpret the comparison**

Compare the median lines to understand which group has the higher central value. Compare box sizes to understand which group has greater spread in its middle 50%. Check whiskers and points for possible outliers.

---

## 19. Mean vs Median: When Should You Use Them?

| Situation | Recommended measure | Reason |
|---|---|---|
| Data is fairly symmetric with no influential outliers | Mean | Uses all observations |
| Data is strongly skewed | Median | Less affected by extreme values |
| A few salaries are extremely high | Median | Better represents the typical employee |
| Need the arithmetic average of sales | Mean | Useful for average calculations |
| Need the most common category | Mode | Identifies the most frequent value |

**Important:** Choose a measure based on the data distribution and the business question, not by habit.

## 20. Quick Reference: Statistical Measures

| Concept | What it tells us | Pandas / NumPy |
|---|---|---|
| Mean | Average | `.mean()` / `np.mean()` |
| Median | Middle value | `.median()` / `np.median()` |
| Mode | Most frequent value | `.mode()` |
| Variance | Squared spread around mean | `.var()` / `np.var()` |
| Standard deviation | Spread in original units | `.std()` / `np.std()` |
| Frequency | Number of occurrences | `.value_counts()` |
| Skewness | Distribution asymmetry | `.skew()` |
| Percentile | Position-based cut point | `.quantile()` / `np.percentile()` |
| Quartiles | 25th, 50th, 75th percentiles | `.quantile()` |
| IQR | Spread of middle 50% | `Q3 - Q1` |
| Box plot | Median, quartiles, whiskers, potential outliers | `plt.boxplot()` |

**Pandas and NumPy note:** Pandas `Series.var()` and `Series.std()` use sample calculations by default (`ddof=1`). NumPy `np.var()` and `np.std()` use population calculations by default (`ddof=0`). Set `ddof` explicitly when the distinction matters.

---

## 21. Practical Task Checklist

- [ ] Create a dataset using Pandas.
- [ ] Inspect the dataset and check missing values.
- [ ] Calculate mean, median, and mode.
- [ ] Calculate variance and standard deviation.
- [ ] Create a frequency table and histogram.
- [ ] Identify normal, positive skew, negative skew, and bimodal shapes.
- [ ] Calculate percentiles and quartiles.
- [ ] Calculate IQR and potential outlier fences.
- [ ] Create a box plot.
- [ ] Compare two groups using side-by-side box plots.
- [ ] Write short interpretations of the results.
- [ ] Save the notebook as `statistics_analysis.ipynb`.

## 22. Viva Questions

**Q1. What is the difference between mean, median, and mode?**  
Mean is the average, median is the middle value, and mode is the most frequent value.

**Q2. When should you use median instead of mean?**  
Use median when data is skewed or contains influential extreme values.

**Q3. What does variance tell you?**  
Variance measures the average squared deviation from the mean.

**Q4. What does standard deviation tell you?**  
It describes the spread of values around the mean in the original unit.

**Q5. What is a normal distribution?**  
It is a symmetric, bell-shaped distribution where mean, median, and mode coincide in the ideal case.

**Q6. What is positive skewness?**  
A distribution with a longer right tail.

**Q7. What is negative skewness?**  
A distribution with a longer left tail.

**Q8. What is a bimodal distribution?**  
A distribution with two distinct peaks.

**Q9. What is the 90th percentile?**  
A value at or below which approximately 90% of observations fall.

**Q10. What is IQR?**  
The difference between Q3 and Q1; it measures the spread of the middle 50%.

**Q11. How can a box plot help identify outliers?**  
It displays potential outliers as points beyond the whiskers, commonly based on the 1.5 × IQR fences.

**Q12. What is the difference between population and sample standard deviation?**  
Population SD divides squared deviations by N; sample SD uses n − 1.

---

## 23. Git & GitHub Workflow

### Create a feature branch

```bash
git checkout main
git pull origin main
git checkout -b feature/week-4-day-1
```

### Stage, commit, and push

```bash
git add .
git commit -m "feat: descriptive-statistics week-4-day-1 complete"
git push -u origin feature/week-4-day-1
```

**Pull Request Title:**

`Week 4 Day 1 – Descriptive Statistics`

**Pull Request Description:**

- Added explanations of descriptive statistics concepts.
- Practiced calculations using Pandas and NumPy.
- Created distribution charts and box plots using Matplotlib.
- Interpreted percentiles, quartiles, IQR, and potential outliers.

## 24. Suggested Project Structure

```text
cynaris-internship-Abrar/
└── week4/
    └── Day1/
        ├── README.md
        └── statistics_analysis.ipynb
```

## 25. Learning Outcomes

After completing this practice, I can calculate and interpret measures of central tendency and spread, summarize frequency distributions, recognize common distribution shapes, calculate percentiles and quartiles, detect potential outliers using IQR, and compare groups using box plots.

This practical strengthens my skills in **Statistics, Exploratory Data Analysis (EDA), Python, Data Visualization, and Business Reporting**.

## 26. References

- [Cynaris Learning Portal](https://cynarissolutions.com/candidate/learn)
- [NumPy Documentation](https://numpy.org/doc/stable/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Documentation](https://matplotlib.org/stable/)
- [Kaggle Datasets](https://www.kaggle.com/datasets)
- [Descriptive Statistics Tutorial – YouTube](https://www.youtube.com/watch?v=SplCk-t1BeA)

---

**Internship:** Cynaris Solutions Pvt. Ltd.  
**Program:** Data Analyst Intern  
**Week:** 4  
**Day:** 1  
**Topic:** Descriptive Statistics  
**Deliverable:** `statistics_analysis.ipynb`  
**Technologies:** Python, Pandas, NumPy, Matplotlib, Jupyter Notebook, Git & GitHub  

**Project Status:** Learning notes and practical implementation.

#DataAnalytics #Statistics #Python #Pandas #NumPy #Matplotlib #EDA #DataVisualization #Cynaris #GitHub
