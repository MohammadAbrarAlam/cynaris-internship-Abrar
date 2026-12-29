
# Week 4 — Day 4: Hypothesis Testing

Part of the **Cynaris Solutions Pvt. Ltd. — Data Analyst Internship** learning program.

> **Topic:** Hypothesis Testing and Statistical Significance  
> **Week:** 4  
> **Day:** 4  
> **Primary deliverable:** `hypothesis_testing.ipynb`  
> **Tools:** Python, Pandas, NumPy, SciPy, Matplotlib, Seaborn, Jupyter Notebook, Git and GitHub

---

## 1. Project Overview

This practical explores Hypothesis Testing, a statistical method used to test assumptions and make data-driven decisions using sample data.

The workflow includes:

1. Understand Null and Alternative Hypotheses.
2. Define significance level and p-value.
3. Perform one-sample t-tests.
4. Perform independent two-sample t-tests.
5. Perform paired t-tests.
6. Calculate and interpret confidence intervals.
7. Understand Type I and Type II errors.
8. Interpret statistical test results.
9. Apply hypothesis testing to business scenarios.

The practical uses sample data for learning and statistical analysis.

---

## 2. Learning Objectives

After completing this practical, I should be able to:

- Explain Hypothesis Testing and its importance.
- Understand Null Hypothesis (H₀) and Alternative Hypothesis (H₁).
- Differentiate between one-tailed and two-tailed tests.
- Understand significance level (α) and p-value.
- Perform one-sample t-tests using SciPy.
- Perform independent two-sample t-tests.
- Perform paired t-tests.
- Calculate and interpret confidence intervals.
- Understand Type I and Type II errors.
- Interpret statistical results in business situations.

---

## 3. Why Hypothesis Testing Matters

Businesses collect data about sales, customers, products, marketing campaigns, delivery operations and performance.

Analysts use hypothesis testing to check whether observed differences or changes provide sufficient statistical evidence to support a business claim.

Examples:

| Business Area | Example Question |
|---|---|
| Retail | Has average monthly sales increased? |
| Marketing | Did a marketing campaign improve sales? |
| Banking | Is there a significant difference in loan amounts? |
| Operations | Is average delivery time different from 30 minutes? |
| Education | Did student marks improve after training? |

**Important:** Statistical significance does not automatically mean that a result is practically important or proves causation.

---

## 4. Tools and Technologies

| Tool | Why it is used |
|---|---|
| Python | Programming language for statistical analysis |
| Jupyter Notebook | Run code and document findings |
| Pandas | Create and manage tabular data |
| NumPy | Numerical calculations |
| SciPy | Perform statistical tests |
| Matplotlib | Create statistical plots |
| Seaborn | Statistical data visualization |
| Git and GitHub | Track and submit project work |

### Install libraries

```bash
pip install pandas numpy scipy matplotlib seaborn jupyter
```

### Import libraries

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from scipy import stats
```

---

## 5. Create a Custom Pandas DataFrame

A DataFrame is a two-dimensional Pandas data structure with labelled rows and columns.

### Why create a custom DataFrame?

A custom DataFrame helps us practise statistical analysis using sample data without downloading an external dataset.

The following example contains sales information for two marketing campaigns.

```python
import pandas as pd

data = {
    "Campaign_A": [200, 220, 210, 230, 215, 225, 205, 218],
    "Campaign_B": [240, 250, 235, 260, 245, 255, 250, 265]
}

df = pd.DataFrame(data)

print(df)
print("Shape:", df.shape)
print(df.info())
print(df.describe())
```

### Inspect the DataFrame

```python
print(df.head())
print(df.tail())
print(df.isnull().sum())
print(df.mean())
```

---

## 6. Introduction to Hypothesis Testing

### 6.1 What is Hypothesis Testing?

Hypothesis Testing is a statistical method used to test an assumption or claim about a population using sample data.

It helps us determine whether the available evidence supports a claim or whether the observed result could reasonably be explained by random variation.

**Example:** A company claims that its average daily sales are ₹30,000. We collect sample sales data and test whether the actual average is different from ₹30,000.

### 6.2 Why use Hypothesis Testing?

- To test business assumptions.
- To compare two groups.
- To measure marketing campaign performance.
- To identify significant changes in sales.
- To evaluate business strategies.
- To make data-driven decisions.

### 6.3 Types of Hypotheses

**Null Hypothesis (H₀):**

The null hypothesis assumes that there is no significant difference, relationship or effect.

Example:

H₀: Average daily sales = ₹30,000.

**Alternative Hypothesis (H₁):**

The alternative hypothesis assumes that there is a significant difference, relationship or effect.

Example:

H₁: Average daily sales ≠ ₹30,000.

### 6.4 Types of Hypothesis Tests

**Two-tailed Test:**

Checks whether a population value is different in either direction.

H₁: μ ≠ 30,000

**Right-tailed Test:**

Checks whether a population value is greater than a specified value.

H₁: μ > 30,000

**Left-tailed Test:**

Checks whether a population value is smaller than a specified value.

H₁: μ < 30,000

---

## 7. Significance Level and P-value

### 7.1 What is Significance Level (α)?

The significance level is the probability threshold used to decide whether the observed evidence is sufficiently strong to reject the null hypothesis.

The commonly used significance level is 0.05 (5%).

**Why use it?**

It provides a predefined decision threshold for statistical testing.

Example:

α = 0.05

This means we accept a 5% risk of making a Type I error when the null hypothesis is true.

### 7.2 What is a P-value?

A p-value measures how unusual the observed result, or a more extreme result, would be if the null hypothesis were true.

**Decision Rule:**

| Condition | Decision |
|---|---|
| p-value < 0.05 | Reject H₀ |
| p-value >= 0.05 | Fail to reject H₀ |

**Example:**

If p-value = 0.02 and α = 0.05, we reject the null hypothesis because 0.02 is smaller than 0.05.

If p-value = 0.08 and α = 0.05, we fail to reject the null hypothesis.

**Important:** A p-value is not the probability that the null hypothesis is true. It also does not measure the size or business importance of an effect.

---

## 8. T-tests

### 8.1 What is a T-test?

A t-test is a statistical test used to compare means and determine whether there is sufficient evidence of a difference.

### 8.2 Why use T-tests?

- Compare sample means.
- Compare two independent groups.
- Compare before-and-after measurements.
- Test business assumptions.
- Identify statistically significant differences.

### 8.3 One-Sample T-test

**Definition:**

A one-sample t-test compares the mean of one sample with a specified population mean.

**Example:**

A company claims that average delivery time is 30 minutes. We collect sample delivery times and test the claim.

**Formula:**

t = (x̄ - μ) / (s / √n)

**Terms:**

| Symbol | Meaning |
|---|---|
| t | T-statistic |
| x̄ | Sample mean |
| μ | Hypothesized population mean |
| s | Sample standard deviation |
| n | Sample size |

**How to calculate it:**

```python
delivery_time = [28, 30, 32, 29, 31, 35, 27, 33]

result = stats.ttest_1samp(
    delivery_time,
    popmean=30
)

print("T-statistic:", result.statistic)
print("P-value:", result.pvalue)
```

**Interpretation:**

The p-value helps determine whether the sample provides sufficient evidence that the population mean differs from 30 minutes.

### 8.4 Independent Two-Sample T-test

**Definition:**

An independent two-sample t-test compares the means of two separate and independent groups.

**Example:**

Compare sales performance between Campaign A and Campaign B.

**Formula (Welch's t-test):**

t = (x̄₁ - x̄₂) / √(s₁²/n₁ + s₂²/n₂)

**Terms:**

| Symbol | Meaning |
|---|---|
| x̄₁ | Mean of Group 1 |
| x̄₂ | Mean of Group 2 |
| s₁ | Standard deviation of Group 1 |
| s₂ | Standard deviation of Group 2 |
| n₁ | Sample size of Group 1 |
| n₂ | Sample size of Group 2 |

**How to calculate it:**

```python
group1 = [200, 220, 210, 230, 215, 225, 205, 218]

group2 = [240, 250, 235, 260, 245, 255, 250, 265]

result = stats.ttest_ind(
    group1,
    group2,
    equal_var=False
)

print("T-statistic:", result.statistic)
print("P-value:", result.pvalue)
```

`equal_var=False` performs Welch's t-test, which does not assume equal population variances.

### 8.5 Paired T-test

**Definition:**

A paired t-test compares two related measurements from the same subjects or matched observations.

**Example:**

Compare employee performance before and after training.

**Formula:**

t = d̄ / (s_d / √n)

**Terms:**

| Symbol | Meaning |
|---|---|
| d̄ | Mean of paired differences |
| s_d | Standard deviation of paired differences |
| n | Number of pairs |

**How to calculate it:**

```python
before = [50, 55, 60, 65, 70]

after = [60, 65, 68, 75, 80]

result = stats.ttest_rel(
    before,
    after
)

print("T-statistic:", result.statistic)
print("P-value:", result.pvalue)
```

### 8.6 Comparison of T-tests

| Feature | One-Sample | Independent | Paired |
|---|---|---|---|
| Purpose | Compare one sample mean with a value | Compare two separate groups | Compare related measurements |
| Data | One sample | Two independent groups | Two related samples |
| Example | Average delivery time vs 30 minutes | Campaign A vs Campaign B | Before vs After training |
| Python | `ttest_1samp()` | `ttest_ind()` | `ttest_rel()` |

---

## 9. Confidence Interval

### 9.1 What is a Confidence Interval?

A confidence interval is a range of values used to estimate an unknown population parameter, such as the population mean.

A 95% confidence interval means that the method used to construct the interval would capture the true population parameter in approximately 95% of repeated samples under its assumptions.

### 9.2 Why use Confidence Intervals?

- Estimate population values.
- Understand uncertainty.
- Measure the precision of estimates.
- Support statistical decisions.
- Interpret sample results.

### 9.3 Confidence Interval Formula

CI = x̄ ± t × (s / √n)

**Terms:**

| Symbol | Meaning |
|---|---|
| x̄ | Sample mean |
| t | Critical t-value |
| s | Sample standard deviation |
| n | Sample size |
| CI | Confidence Interval |

### 9.4 Calculate Confidence Interval using Python

```python
data = [28, 30, 32, 29, 31, 35, 27, 33]

confidence_interval = stats.t.interval(
    0.95,
    df=len(data) - 1,
    loc=np.mean(data),
    scale=stats.sem(data)
)

print("95% Confidence Interval:", confidence_interval)
```

---

## 10. Type I and Type II Errors

### 10.1 Type I Error (False Positive)

**Definition:**

Type I error occurs when we reject the null hypothesis even though it is actually true.

**Example:**

A company concludes that a marketing campaign increased sales when it actually did not.

Probability = α.

### 10.2 Type II Error (False Negative)

**Definition:**

Type II error occurs when we fail to reject the null hypothesis even though it is actually false.

**Example:**

A company fails to identify a real improvement in sales after a marketing campaign.

Probability = β.

### 10.3 Comparison

| Feature | Type I Error | Type II Error |
|---|---|---|
| Meaning | False Positive | False Negative |
| Decision | Reject true H₀ | Fail to reject false H₀ |
| Probability | α | β |
| Example | Incorrectly identifying an improvement | Missing a real improvement |

---

## 11. Visualize Hypothesis Testing Results

### 11.1 Compare Group Means

**Why use it?**

A bar chart helps compare the average values of two groups visually.

```python
group_means = {
    "Campaign A": np.mean(group1),
    "Campaign B": np.mean(group2)
}

plt.figure(figsize=(8, 5))

sns.barplot(
    x=list(group_means.keys()),
    y=list(group_means.values())
)

plt.title("Average Sales: Campaign A vs Campaign B")
plt.xlabel("Campaign")
plt.ylabel("Average Sales")
plt.tight_layout()
plt.savefig("campaign_comparison.png", dpi=300)
plt.show()
```

### 11.2 Visualize Data Distribution

**Why use it?**

A histogram helps understand the distribution and spread of sample values.

```python
plt.figure(figsize=(8, 5))

sns.histplot(
    data,
    kde=True
)

plt.title("Delivery Time Distribution")
plt.xlabel("Delivery Time")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("delivery_distribution.png", dpi=300)
plt.show()
```

### 11.3 Box Plot

**Why use it?**

A box plot helps compare distributions, identify spread and detect possible outliers.

```python
plt.figure(figsize=(8, 5))

sns.boxplot(
    data=[group1, group2]
)

plt.xticks(
    [0, 1],
    ["Campaign A", "Campaign B"]
)

plt.title("Sales Distribution Comparison")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("campaign_boxplot.png", dpi=300)
plt.show()
```

**Interpretation:**

- Compare the group medians.
- Observe the spread of values.
- Identify possible outliers.
- Use statistical tests to evaluate evidence of differences.

---

## 12. Complete Hypothesis Testing Workflow

1. Define the business problem.
2. Formulate Null Hypothesis (H₀).
3. Formulate Alternative Hypothesis (H₁).
4. Select significance level (usually 0.05).
5. Collect sample data.
6. Select the appropriate statistical test.
7. Calculate the test statistic.
8. Calculate the p-value.
9. Compare the p-value with the significance level.
10. Reject or fail to reject H₀.
11. Interpret the result in a business context.
12. Document the findings and limitations.

---

## 13. Export Results

### Save Hypothesis Testing Results

```python
results_df = pd.DataFrame({
    "Test": [
        "One-Sample T-test",
        "Independent T-test",
        "Paired T-test"
    ],
    "T-statistic": [
        one_sample_result.statistic,
        independent_result.statistic,
        paired_result.statistic
    ],
    "P-value": [
        one_sample_result.pvalue,
        independent_result.pvalue,
        paired_result.pvalue
    ]
})

results_df.to_csv(
    "hypothesis_testing_results.csv",
    index=False
)

print("Hypothesis testing results exported successfully!")
```

Run the three tests and assign their results to `one_sample_result`, `independent_result` and `paired_result` before executing the export code.

---

## 14. Quick Reference

| Concept | Meaning | Python |
|---|---|---|
| Hypothesis Testing | Testing assumptions using sample data | Statistical method |
| Null Hypothesis | Assumes no effect or difference | H₀ |
| Alternative Hypothesis | Assumes an effect or difference | H₁ |
| Significance Level | Decision threshold | α |
| P-value | Evidence against a specified null hypothesis | `.pvalue` |
| One-Sample T-test | Compare sample mean with a specified value | `stats.ttest_1samp()` |
| Independent T-test | Compare two independent groups | `stats.ttest_ind()` |
| Paired T-test | Compare related measurements | `stats.ttest_rel()` |
| Confidence Interval | Range estimating a population parameter | `stats.t.interval()` |
| Standard Error | Estimated standard deviation of the sample mean | `stats.sem()` |
| Mean | Average value | `np.mean()` |
| Standard Deviation | Measure of data spread | `np.std()` |
| Type I Error | False Positive | α |
| Type II Error | False Negative | β |

---

## 15. Practical Task Checklist

- [ ] Understand Hypothesis Testing.
- [ ] Define Null and Alternative Hypotheses.
- [ ] Understand one-tailed and two-tailed tests.
- [ ] Understand significance level and p-value.
- [ ] Create sample data using Pandas.
- [ ] Perform a one-sample t-test.
- [ ] Perform an independent two-sample t-test.
- [ ] Perform a paired t-test.
- [ ] Calculate a confidence interval.
- [ ] Understand Type I and Type II errors.
- [ ] Visualize sample distributions.
- [ ] Compare group means.
- [ ] Interpret statistical test results.
- [ ] Save `hypothesis_testing.ipynb`.
- [ ] Export statistical test results.
- [ ] Document findings and conclusions.

---

## 16. Viva Questions and Answers

### Q1. What is Hypothesis Testing?

**Answer:** Hypothesis Testing is a statistical method used to test assumptions or claims using sample data.

### Q2. What is a Null Hypothesis?

**Answer:** The Null Hypothesis assumes that there is no significant difference or effect.

### Q3. What is an Alternative Hypothesis?

**Answer:** The Alternative Hypothesis assumes that there is a significant difference or effect.

### Q4. What is a P-value?

**Answer:** A p-value measures how unusual the observed result would be if the null hypothesis were true.

### Q5. What is Significance Level?

**Answer:** Significance level is the threshold used to decide whether to reject the null hypothesis. A common value is 0.05.

### Q6. What is a T-test?

**Answer:** A t-test is a statistical test used to compare means.

### Q7. What is a One-Sample T-test?

**Answer:** It compares one sample mean with a specified population mean.

### Q8. What is an Independent Two-Sample T-test?

**Answer:** It compares the means of two independent groups.

### Q9. What is a Paired T-test?

**Answer:** It compares two related measurements, such as before-and-after results.

### Q10. What is a Confidence Interval?

**Answer:** It is a range of values used to estimate an unknown population parameter.

### Q11. What is Type I Error?

**Answer:** Type I error is a false positive. It occurs when we reject a true null hypothesis.

### Q12. What is Type II Error?

**Answer:** Type II error is a false negative. It occurs when we fail to reject a false null hypothesis.

### Q13. What happens when the p-value is less than 0.05?

**Answer:** We reject the null hypothesis at the 5% significance level.

### Q14. Which Python library is used for hypothesis testing?

**Answer:** SciPy provides statistical functions such as `ttest_1samp()`, `ttest_ind()` and `ttest_rel()`.

### Q15. Why is Hypothesis Testing important in business?

**Answer:** It helps businesses compare results, test assumptions and make decisions based on statistical evidence.

---

## 17. AI Tasks and CIA Activities

Complete the learning portal activities required for this lesson:

- **Ask CIA:** Explain the difference between Null Hypothesis and Alternative Hypothesis with a business example.
- **Research:** Explore how businesses use hypothesis testing to make data-driven decisions.
- **Career:** Use the CIA Career tab to search for "Hypothesis Testing" and explore related Data Analyst skills.
- **Review:** Submit the deliverable to CIA for feedback.
- **Work Log:** Document useful CIA insights and the work completed.

Do not mark an activity as completed until it has actually been done.

---

## 18. Git and GitHub Workflow

### Create the feature branch

```bash
git checkout main
git pull origin main
git checkout -b feature/week-4-day-4
```

If the branch already exists locally:

```bash
git checkout feature/week-4-day-4
```

### Stage and commit

```bash
git add .
git commit -m "feat: hypothesis-testing week-4-day-4 complete"
```

### Push the branch

```bash
git push -u origin feature/week-4-day-4
```

### Pull Request title

`Week 4 Day 4 – Hypothesis Testing`

### Suggested Pull Request description

- Implemented Null and Alternative Hypotheses.
- Explored significance level and p-values.
- Performed one-sample t-tests.
- Performed independent two-sample t-tests.
- Performed paired t-tests.
- Calculated confidence intervals.
- Studied Type I and Type II errors.
- Visualized sample distributions and group comparisons.
- Documented statistical findings and conclusions.

Raise the Pull Request and link the deliverable in its description.

---

## 19. Suggested Project Structure

```text
cynaris-internship-Abrar/
│
└── week4/
    └── Day4/
        ├── README.md
        ├── hypothesis_testing.ipynb
        ├── hypothesis_testing_results.csv
        └── outputs/
            ├── campaign_comparison.png
            ├── delivery_distribution.png
            └── campaign_boxplot.png
```

Only include output files that you actually generated.

---

## 20. Learning Outcomes

After completing this practical, I should be able to:

- Explain the fundamentals of Hypothesis Testing.
- Formulate Null and Alternative Hypotheses.
- Understand p-values and significance levels.
- Perform different types of t-tests using SciPy.
- Calculate and interpret confidence intervals.
- Understand Type I and Type II errors.
- Visualize and compare sample data.
- Interpret statistical results in business scenarios.
- Make data-driven decisions using statistical evidence.

---

## 21. References and Learning Resources

- [Cynaris Learning Portal](https://cynarissolutions.com/candidate/learn)
- [SciPy Statistics Documentation](https://docs.scipy.org/doc/scipy/reference/stats.html)
- [SciPy T-test Documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_1samp.html)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [NumPy Documentation](https://numpy.org/doc/stable/)
- [Matplotlib Documentation](https://matplotlib.org/stable/)
- [Seaborn Documentation](https://seaborn.pydata.org/)
- [Jupyter Notebook Documentation](https://jupyter-notebook.readthedocs.io/)

---

## 22. Internship Details

- **Organization:** Cynaris Solutions Pvt. Ltd.
- **Program:** Data Analyst Intern
- **Week:** 4
- **Day:** 4
- **Topic:** Hypothesis Testing
- **Deliverable:** `hypothesis_testing.ipynb`
- **Branch:** `feature/week-4-day-4`
- **Commit message:** `feat: hypothesis-testing week-4-day-4 complete`
- **Technologies:** Python, Pandas, NumPy, SciPy, Matplotlib, Seaborn, Jupyter Notebook, Git and GitHub

**Project Status:** Learning notes and practical implementation. Update this status after completing and verifying the notebook, Git tasks, work log and CIA activities.

#DataAnalytics #HypothesisTesting #Statistics #Python #Pandas #NumPy #SciPy #DataAnalyst #Cynaris #GitHub
