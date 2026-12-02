# 📊 Week 4 — Day 2: Probability

Part of the **Cynaris Solutions Pvt. Ltd. – Data Analyst Internship** learning program.

## 1. Project Overview

Understand probability concepts and key probability distributions used in data analysis and business forecasting.

This practical covers basic probability calculations, conditional probability, normal distribution, binomial distribution, and the Central Limit Theorem (CLT) using Python.

## 2. Learning Objectives

- Understand basic probability concepts.
- Calculate P(A), P(A ∩ B), and P(A | B) using a contingency table.
- Understand and visualize the normal distribution.
- Identify the 68-95-99.7 empirical rule.
- Simulate a binomial distribution using NumPy.
- Understand the Central Limit Theorem through sampling simulation.
- Interpret probability results in a business context.

## 3. Tools & Technologies

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- SciPy
- Git & GitHub

## 4. Dataset Overview

For practice, use a customer purchase dataset containing device type and purchase status.

| Column    | Description                        |
| --------- | ---------------------------------- |
| Device    | Customer's device (Mobile/Desktop) |
| Purchased | Purchase status (Yes/No)           |
| Count     | Number of customers                |

Example contingency table:

| Device  | Purchased | Count |
| ------- | --------- | ----: |
| Mobile  | Yes       |    30 |
| Mobile  | No        |    20 |
| Desktop | Yes       |    20 |
| Desktop | No        |    30 |

Total customers = 100.

## 5. Setup & Import Libraries

### Step 1 — Install libraries

```bash
pip install pandas numpy matplotlib scipy jupyter
```

### Step 2 — Import libraries

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm, binom
```

### Step 3 — Create the dataset

```python
data = {
    "Device": ["Mobile", "Mobile", "Desktop", "Desktop"],
    "Purchased": ["Yes", "No", "Yes", "No"],
    "Count": [30, 20, 20, 30]
}

df = pd.DataFrame(data)

print(df)
```

## 6. Basic Probability

### What is probability?

Probability measures the likelihood of an event occurring. Its value ranges from 0 to 1.

- 0 = Impossible event
- 1 = Certain event
- 0.5 = 50% chance

### Formula

[
P(A)=\frac{\text{Favourable Outcomes}}{\text{Total Outcomes}}
]

### Real-world applications

- **Retail:** Probability of a customer purchasing a product.
- **Banking:** Probability of loan default.
- **Marketing:** Probability of customer conversion.
- **Healthcare:** Probability of a particular outcome.

## 7. Calculate P(A), P(A ∩ B), and P(A | B)

### A. P(A) — Purchase Probability

Probability that a randomly selected customer makes a purchase.

[
P(A)=\frac{\text{Purchased Customers}}{\text{Total Customers}}
]

```python
total = df["Count"].sum()

p_A = df.loc[
    df["Purchased"] == "Yes", "Count"
].sum() / total

print("P(A):", p_A)
```

**Result:** P(A) = 0.50 or 50%.

### B. P(A ∩ B) — Mobile AND Purchased

Probability that a customer uses Mobile AND makes a purchase.

[
P(A\cap B)=
\frac{\text{Mobile and Purchased Customers}}{\text{Total Customers}}
]

```python
p_A_and_B = df.loc[
    (df["Device"] == "Mobile") &
    (df["Purchased"] == "Yes"),
    "Count"
].sum() / total

print("P(A intersection B):", p_A_and_B)
```

**Result:** P(A ∩ B) = 0.30 or 30%.

### C. P(A | B) — Conditional Probability

Probability that a customer purchases given that the customer uses Mobile.

[
P(A|B)=\frac{P(A\cap B)}{P(B)}
]

```python
mobile_total = df.loc[
    df["Device"] == "Mobile", "Count"
].sum()

p_A_given_B = p_A_and_B / (mobile_total / total)

print("P(A|B):", p_A_given_B)
```

**Result:** P(A | B) = 0.60 or 60%.

### Business Interpretation

- 50% of all customers made a purchase.
- 30% of all customers were Mobile users who purchased.
- 60% of Mobile users made a purchase.

This helps businesses understand customer purchasing behaviour across devices.

## 8. Normal Distribution

### What is normal distribution?

A normal distribution is a symmetric, bell-shaped probability distribution in which observations cluster around the mean.

For an ideal normal distribution:

- Mean = Median = Mode.
- The curve is symmetric around the mean.
- Most observations are close to the mean.

### Probability Density Function (PDF)

[
f(x)=\frac{1}{\sigma\sqrt{2\pi}}
e^{-\frac{(x-\mu)^2}{2\sigma^2}}
]

Where:

| Symbol | Meaning               |
| ------ | --------------------- |
| x      | Data value            |
| μ      | Mean                  |
| σ      | Standard deviation    |
| σ²     | Variance              |
| π      | Mathematical constant |
| e      | Euler's number        |

### 68-95-99.7 Rule

For normally distributed data:

| Range       | Approximate Data Coverage |
| ----------- | ------------------------: |
| Mean ± 1 SD |                       68% |
| Mean ± 2 SD |                       95% |
| Mean ± 3 SD |                     99.7% |

### Real-world example

Suppose employee salaries have:

- Mean salary = ₹30,000
- Standard deviation = ₹5,000

Approximately:

- 68% earn between ₹25,000 and ₹35,000.
- 95% earn between ₹20,000 and ₹40,000.
- 99.7% earn between ₹15,000 and ₹45,000.

### Practice: Generate normal distribution

```python
np.random.seed(42)

mu = 50
sigma = 10

normal_data = np.random.normal(
    loc=mu,
    scale=sigma,
    size=1000
)

print("Mean:", np.mean(normal_data))
print("Standard Deviation:", np.std(normal_data))
```

### Visualize normal distribution

```python
x = np.linspace(20, 80, 100)

y = norm.pdf(x, loc=mu, scale=sigma)

plt.figure(figsize=(8, 4))
plt.plot(x, y)

plt.title("Normal Distribution")
plt.xlabel("Values")
plt.ylabel("Probability Density")
plt.grid()
plt.show()
```

### Verify the empirical rule

```python
within_1 = np.mean(
    (normal_data >= mu - sigma) &
    (normal_data <= mu + sigma)
) * 100

within_2 = np.mean(
    (normal_data >= mu - 2*sigma) &
    (normal_data <= mu + 2*sigma)
) * 100

within_3 = np.mean(
    (normal_data >= mu - 3*sigma) &
    (normal_data <= mu + 3*sigma)
) * 100

print("Within 1 SD:", within_1, "%")
print("Within 2 SD:", within_2, "%")
print("Within 3 SD:", within_3, "%")
```

**Interpretation:** The results should be approximately 68%, 95%, and 99.7%. Actual percentages may vary because the data is randomly generated.

## 9. Binomial Distribution

### What is binomial distribution?

A binomial distribution calculates the probability of getting a particular number of successes in a fixed number of independent trials.

Each trial has two possible outcomes:

- Success
- Failure

### Conditions

1. Fixed number of trials (n).
2. Two possible outcomes.
3. Independent trials.
4. Constant probability of success (p).

### Formula

[
P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}
]

Where:

- n = Number of trials.
- k = Number of successes.
- p = Probability of success.
- 1-p = Probability of failure.

### Real-world example

An online store has a 30% chance of converting each customer.

If 10 customers visit the website, what is the probability that exactly 3 customers purchase?

```python
n = 10
p = 0.3
k = 3

probability = binom.pmf(k, n, p)

print("Probability of exactly 3 purchases:", probability)
```

**Result:** Approximately 0.2668 or 26.68%.

### Simulate binomial distribution using NumPy

```python
np.random.seed(42)

simulation = np.random.binomial(
    n=10,
    p=0.3,
    size=10000
)

print("Average successes:", np.mean(simulation))
```

### Visualize binomial distribution

```python
plt.figure(figsize=(8, 4))

plt.hist(
    simulation,
    bins=np.arange(-0.5, 11.5, 1),
    edgecolor="black"
)

plt.title("Binomial Distribution Simulation")
plt.xlabel("Number of Purchases")
plt.ylabel("Frequency")
plt.grid(axis="y", alpha=0.3)

plt.show()
```

### Calculate simulated probability

```python
simulated_probability = np.mean(simulation == 3)

print("Simulated Probability:", simulated_probability)
```

**Interpretation:** The theoretical and simulated probabilities should be close when the number of simulations is sufficiently large.

## 10. Central Limit Theorem (CLT)

### What is CLT?

The Central Limit Theorem states that, under suitable conditions, the distribution of sample means approaches a normal distribution as the sample size increases, even when the original population is not normally distributed.

### Formula

[
SE=\frac{\sigma}{\sqrt{n}}
]

Where:

- SE = Standard Error.
- σ = Population standard deviation.
- n = Sample size.

### Real-world example

Suppose an e-commerce company wants to analyze delivery times.

- Average delivery time = 30 minutes.
- Standard deviation = 12 minutes.
- Sample size = 36 deliveries.

[
SE=\frac{12}{\sqrt{36}}=2
]

The standard error of the sample mean is 2 minutes.

### Practice: CLT simulation using NumPy

```python
np.random.seed(42)

population = np.random.exponential(
    scale=30,
    size=100000
)

sample_means = []

for i in range(10000):
    sample = np.random.choice(
        population,
        size=30
    )

    sample_means.append(np.mean(sample))

sample_means = np.array(sample_means)

print("Mean of sample means:", np.mean(sample_means))
print("Standard deviation of sample means:", np.std(sample_means))
```

### Visualize CLT

```python
plt.figure(figsize=(8, 4))

plt.hist(
    sample_means,
    bins=40,
    density=True,
    edgecolor="black"
)

plt.title("Central Limit Theorem Simulation")
plt.xlabel("Sample Means")
plt.ylabel("Density")
plt.grid(alpha=0.3)

plt.show()
```

**Interpretation:** The original exponential population is right-skewed. However, the distribution of repeated sample means should look more approximately normal under suitable sampling conditions.

Note: A sample size of 30 is a common rule of thumb, not a universal guarantee.

## 11. Export Probability Results to CSV

Save probability calculations in a CSV file for reporting and further analysis.

```python
results = pd.DataFrame({
    "Metric": [
        "P(A)",
        "P(A intersection B)",
        "P(A given B)"
    ],
    "Probability": [
        p_A,
        p_A_and_B,
        p_A_given_B
    ]
})

results.to_csv(
    "probability_results.csv",
    index=False
)

print("CSV file created successfully!")
```

### Read the CSV file

```python
result = pd.read_csv("probability_results.csv")

print(result.head())
```

## 12. Quick Reference

| Concept                 | Purpose                             | Python                 |
| ----------------------- | ----------------------------------- | ---------------------- |
| Basic Probability       | Likelihood of an event              | Calculation            |
| Conditional Probability | Probability given an event          | Calculation            |
| Normal Distribution     | Continuous bell-shaped distribution | `np.random.normal()`   |
| Normal PDF              | Probability density                 | `norm.pdf()`           |
| Binomial Distribution   | Number of successes in fixed trials | `np.random.binomial()` |
| Binomial PMF            | Probability of exactly k successes  | `binom.pmf()`          |
| CLT                     | Distribution of sample means        | `np.random.choice()`   |
| Histogram               | Visualize distribution              | `plt.hist()`           |
| CSV Export              | Save results                        | `df.to_csv()`          |

## 13. Practical Task Checklist

- [ ] Create a customer contingency table using Pandas.
- [ ] Calculate P(A), P(A ∩ B), and P(A | B).
- [ ] Generate and plot a normal distribution.
- [ ] Identify the 68-95-99.7 empirical rule.
- [ ] Simulate a binomial distribution using NumPy.
- [ ] Calculate theoretical and simulated binomial probabilities.
- [ ] Explain CLT using a sampling simulation.
- [ ] Visualize the sample means using Matplotlib.
- [ ] Export probability results to `probability_results.csv`.
- [ ] Save the notebook as `probability_notebook.ipynb`.

## 14. Viva Questions

**Q1. What is probability?**
Probability measures the likelihood of an event occurring.

**Q2. What is conditional probability?**
It is the probability of an event occurring given that another event has already occurred.

**Q3. What does P(A ∩ B) mean?**
It represents the probability that both events A and B occur together.

**Q4. What is a normal distribution?**
It is a symmetric, bell-shaped probability distribution.

**Q5. What is the 68-95-99.7 rule?**
It describes the approximate percentage of normally distributed observations within one, two, and three standard deviations of the mean.

**Q6. What is binomial distribution?**
It models the number of successes in a fixed number of independent trials with constant success probability.

**Q7. What is the Central Limit Theorem?**
It explains why the distribution of sample means approaches a normal distribution under suitable conditions as sample size increases.

**Q8. What is standard error?**
It measures the variability of sample means and is calculated as population SD divided by the square root of sample size.

**Q9. What is the difference between discrete and continuous distributions?**
Discrete distributions describe countable outcomes, while continuous distributions describe values over a continuous range.

**Q10. Why is probability important for Data Analysts?**
It helps analysts understand uncertainty, customer behaviour, forecasting, and business risks.

## 15. Git & GitHub Workflow

### Create a feature branch

```bash
git checkout main
git pull origin main
git checkout -b feature/week-4-day-2
```

### Stage and commit

```bash
git add .
git commit -m "feat: probability-distributions week-4-day-2 complete"
```

### Push branch

```bash
git push -u origin feature/week-4-day-2
```

### Pull Request Title

`Week 4 Day 2 – Probability and Distributions`

### Pull Request Description

- Implemented basic and conditional probability calculations.
- Practiced normal distribution and the empirical rule.
- Simulated binomial distribution using NumPy.
- Demonstrated the Central Limit Theorem using sampling simulation.
- Exported probability calculations to CSV.
- Created visualizations using Matplotlib.

## 16. Suggested Project Structure

```text
cynaris-internship-Abrar/
│
└── week4/
    └── Day2/
        ├── README.md
        ├── probability_notebook.ipynb
     
```

## 17. Learning Outcomes

After completing this practical, I can:

- Calculate basic and conditional probabilities.
- Understand probability distributions.
- Generate and visualize normal distributions.
- Simulate binomial experiments using NumPy.
- Explain the Central Limit Theorem through sampling.
- Interpret probability results in business scenarios.
- Export analytical results into CSV format.

This practical strengthens my knowledge of **Probability, Statistics, Python, NumPy, Pandas, Data Visualization, and Business Analytics**.

## 18. References

- [Cynaris Learning Portal](https://cynarissolutions.com/candidate/learn)
- [NumPy Documentation](https://numpy.org/doc/stable/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Documentation](https://matplotlib.org/stable/)
- [SciPy Statistics Documentation](https://docs.scipy.org/doc/scipy/reference/stats.html)
- [Kaggle Datasets](https://www.kaggle.com/datasets)
- [Probability Fundamentals – YouTube](https://www.youtube.com/watch?v=DUT4WEUngt0)

---

**Internship:** Cynaris Solutions Pvt. Ltd.
**Program:** Data Analyst Intern
**Week:** 4
**Day:** 2
**Topic:** Probability
**Deliverable:** `probability_notebook.ipynb`
**Technologies:** Python, Pandas, NumPy, Matplotlib, SciPy, Jupyter Notebook, Git & GitHub

**Project Status:** Learning notes and practical implementation.

\#DataAnalytics #Probability #Statistics #Python #Pandas #NumPy #Matplotlib #SciPy #Cynaris #GitHub
