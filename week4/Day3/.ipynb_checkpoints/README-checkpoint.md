# Week 4 --- Day 3: Regression Analysis

Part of the **Cynaris Solutions Pvt. Ltd. --- Data Analyst Internship**
learning program.

> **Topic:** Correlation and Simple Linear Regression\
> **Week:** 4\
> **Day:** 3\
> **Primary deliverable:** `regression_analysis.ipynb`\
> **Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, SciPy,
> Scikit-learn, Jupyter Notebook, Git and GitHub

------------------------------------------------------------------------

## 1. Project Overview

This practical explores relationships between numerical variables using
correlation analysis and builds a Simple Linear Regression model to
predict a continuous outcome.

The workflow includes:

1.  Create or load a dataset using Pandas.
2.  Calculate Pearson and Spearman correlation coefficients.
3.  Visualize relationships with a correlation heatmap and scatter
    matrix.
4.  Train a Simple Linear Regression model using Scikit-learn.
5.  Evaluate predictions with R², MAE and RMSE.
6.  Plot residuals and review the regression assumptions.

The example in this README uses a small, custom student-performance
DataFrame. It is synthetic practice data, not real student records.

------------------------------------------------------------------------

## 2. Learning Objectives

After completing this practical, I should be able to:

-   Explain correlation and distinguish it from causation.
-   Calculate Pearson and Spearman correlation coefficients.
-   Interpret correlation coefficients and p-values.
-   Visualize relationships using a heatmap and scatter matrix.
-   Explain the Simple Linear Regression equation and its terms.
-   Split data into training and testing sets.
-   Train a regression model with
    `sklearn.linear_model.LinearRegression`.
-   Interpret R², MAE and RMSE.
-   Calculate and plot residuals.
-   Review linearity, normality, constant variance and independence
    assumptions.

------------------------------------------------------------------------

## 3. Why Correlation and Regression Matter

Businesses collect data about sales, customers, products, costs,
marketing, operations and performance. Analysts use correlation to
explore whether variables move together and regression to estimate or
predict a numerical outcome.

Examples:

  Business area   Example question
  --------------- -----------------------------------------------------------
  Retail          Are advertising spend and sales related?
  Marketing       Is website engagement associated with conversions?
  Banking         How are customer characteristics related to loan amounts?
  Operations      Does delivery distance help predict delivery time?
  Education       Are study hours associated with exam marks?

**Important:** Correlation and regression on observational data do not,
by themselves, prove that one variable causes another. Other variables,
selection effects and the way data was collected may explain an observed
relationship.

------------------------------------------------------------------------

## 4. Tools and Technologies

  -----------------------------------------------------------------------
  Tool                                Why it is used
  ----------------------------------- -----------------------------------
  Python                              Programming language for analysis

  Jupyter Notebook                    Run code in cells and document
                                      findings

  Pandas                              Create, load, clean and inspect
                                      tabular data

  NumPy                               Numerical calculations

  Matplotlib                          Create plots

  Seaborn                             Statistical visualizations such as
                                      heatmaps and pair plots

  SciPy                               Statistical tests and correlation
                                      functions

  Scikit-learn                        Split data, train models and
                                      calculate evaluation metrics

  Git and GitHub                      Track and submit project work
  -----------------------------------------------------------------------

### Install libraries

``` bash
pip install pandas numpy matplotlib seaborn scipy scikit-learn jupyter
```

### Import libraries

``` python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from scipy.stats import pearsonr, spearmanr
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    mean_squared_error
)
```

------------------------------------------------------------------------

## 5. Create a Custom Pandas DataFrame

A **DataFrame** is a two-dimensional Pandas data structure with labelled
rows and columns. It is commonly used to store and analyze tabular data.

### Why create a custom DataFrame?

A custom DataFrame makes it possible to practise the complete analysis
workflow without downloading an external dataset. The example below
contains study hours, attendance and marks for ten fictional students.

``` python
import pandas as pd

data = {
    "Student": ["A", "B", "C", "D", "E",
                "F", "G", "H", "I", "J"],
    "Study_Hours": [2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
    "Attendance": [60, 65, 70, 75, 80, 85, 88, 90, 95, 98],
    "Previous_Marks": [45, 50, 55, 60, 65, 70, 75, 80, 85, 90],
    "Final_Marks": [40, 45, 50, 55, 62, 68, 75, 82, 88, 95]
}

df = pd.DataFrame(data)

print(df)
print("Shape:", df.shape)
print(df.info())
print(df.describe())
```

### Inspect and save the DataFrame

``` python
print(df.head())
print(df.tail())
print(df.isnull().sum())

df.to_csv("custom_student_data.csv", index=False)
```

`index=False` prevents Pandas from adding its row index as an extra CSV
column.

------------------------------------------------------------------------

## 6. Correlation Analysis

### 6.1 What is correlation?

**Correlation** is a statistical measure that describes the direction
and strength of association between two variables.

It helps answer questions such as:

-   Do two variables tend to increase together?
-   Does one variable tend to increase when the other decreases?
-   Is there little or no linear or monotonic association?

Correlation does not establish causation.

### 6.2 Correlation coefficient

A correlation coefficient summarizes the direction and strength of a
relationship. For Pearson and Spearman correlation, the coefficient
ranges from `-1` to `+1`.

    Coefficient General interpretation
  ------------- ---------------------------------------------
    Close to +1 Strong positive association
     Close to 0 Weak or no association of the type measured
    Close to -1 Strong negative association

The strength labels are descriptive rules of thumb, not universal
cut-offs. Interpret the value in the context of the data.

### 6.3 Pearson correlation

**Definition:** Pearson's correlation coefficient measures the strength
and direction of a *linear* relationship between two numerical
variables.

**Why use it?** Use Pearson correlation when the question concerns a
linear association and the variables are suitable for this measure.
Outliers can substantially affect it.

**Formula:**

\[ r = `\frac{\sum_{i=1}^{n}(x_i-\bar{x})(y_i-\bar{y})}`{=tex}
{`\sqrt{\sum_{i=1}^{n}(x_i-\bar{x})^2}`{=tex}
`\sqrt{\sum_{i=1}^{n}(y_i-\bar{y})^2}`{=tex}} \]

**Terms:**

  Symbol         Meaning
  -------------- ---------------------------------
  `r`            Pearson correlation coefficient
  `x_i`, `y_i`   Individual paired observations
  `x̄`, `ȳ`       Mean of the X and Y variables
  `n`            Number of paired observations
  `Σ`            Sum across observations

**How to calculate it:**

``` python
pearson_corr, pearson_p = pearsonr(
    df["Study_Hours"],
    df["Final_Marks"]
)

print("Pearson Correlation:", pearson_corr)
print("Pearson p-value:", pearson_p)
```

Pandas can also calculate a Pearson correlation matrix:

``` python
numeric_df = df.select_dtypes(include=np.number)
pearson_matrix = numeric_df.corr(method="pearson")
print(pearson_matrix)
```

### 6.4 Spearman rank correlation

**Definition:** Spearman's rank correlation coefficient measures the
strength and direction of a *monotonic* relationship using the ranks of
values rather than their original measurements.

**Why use it?** It is useful when a relationship is consistently
increasing or decreasing but is not necessarily linear, or when
rank-based analysis is appropriate. It can be less sensitive than
Pearson correlation to extreme values, although it is not immune to data
problems.

**Formula (when there are no tied ranks):**

\[ `\rho `{=tex}= 1 - `\frac{6\sum d_i^2}{n(n^2-1)}`{=tex} \]

**Terms:**

  Symbol   Meaning
  -------- ------------------------------------------------------
  `ρ`      Spearman rank correlation coefficient
  `d_i`    Difference between the two ranks for observation `i`
  `n`      Number of paired observations

When ties occur, software calculates Spearman correlation using ranked
data with an appropriate tie treatment.

**How to calculate it:**

``` python
spearman_corr, spearman_p = spearmanr(
    df["Study_Hours"],
    df["Final_Marks"]
)

print("Spearman Correlation:", spearman_corr)
print("Spearman p-value:", spearman_p)
```

Pandas rank-correlation matrix:

``` python
spearman_matrix = numeric_df.corr(method="spearman")
print(spearman_matrix)
```

### 6.5 Pearson vs Spearman

  -----------------------------------------------------------------------
  Feature                 Pearson                 Spearman
  ----------------------- ----------------------- -----------------------
  Measures                Linear association      Monotonic association

  Uses                    Original numerical      Ranks of values
                          values                  

  Suitable for            Linear relationships    Increasing/decreasing
                                                  relationships

  Outlier sensitivity     Can be highly sensitive Often less sensitive,
                                                  but not immune

  Coefficient range       -1 to +1                -1 to +1
  -----------------------------------------------------------------------

### 6.6 What is a p-value?

A p-value is calculated under a specified null hypothesis. For common
correlation tests, the null hypothesis is that the population
correlation is zero (with test-specific assumptions).

A small p-value, often compared with a chosen significance level such as
`0.05`, is evidence against that null hypothesis. It does **not**
measure the strength or business importance of a relationship, and it
does not prove causation.

------------------------------------------------------------------------

## 7. Visualize Correlations

### 7.1 Correlation heatmap

**Definition:** A heatmap represents values in a matrix using colors. A
correlation heatmap makes it easier to inspect the direction and
strength of pairwise correlations among numerical columns.

**Why use it?**

-   Quickly compare several numerical variables.
-   Identify pairs with strong positive or negative correlation.
-   Notice possible relationships that may deserve further
    investigation.

**How to create it:**

``` python
numeric_df = df.select_dtypes(include=np.number)
correlation = numeric_df.corr(method="pearson")

plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
    vmin=-1,
    vmax=1
)

plt.title("Student Performance Correlation Heatmap")
plt.tight_layout()
plt.savefig("correlation_heatmap.png", dpi=300)
plt.show()
```

**How to interpret it:**

-   Values near `+1` show strong positive linear association.
-   Values near `-1` show strong negative linear association.
-   Values near `0` show little linear association.
-   The diagonal is `1.00` because each variable is perfectly correlated
    with itself.

### 7.2 Scatter matrix / pair plot

**Definition:** A scatter matrix displays pairwise scatter plots for
numerical variables. The diagonal shows each variable's distribution.

**Why use it?**

-   Inspect relationships between pairs of variables.
-   Look for linear or curved patterns.
-   Identify clusters and possible outliers.
-   Compare scatter patterns with the correlation coefficients.

**How to create it:**

``` python
sns.pairplot(
    numeric_df,
    diag_kind="hist",
    corner=True
)

plt.suptitle("Student Performance Scatter Matrix", y=1.02)
plt.savefig("scatter_matrix.png", dpi=300, bbox_inches="tight")
plt.show()
```

**Interpretation:** A scatter matrix provides visual context. A
near-zero Pearson correlation does not necessarily mean that no
relationship exists; a curved or other non-linear pattern may be
present.

------------------------------------------------------------------------

## 8. Simple Linear Regression

### 8.1 What is regression?

**Regression analysis** is a statistical and machine-learning approach
used to model the relationship between one or more input variables and a
numerical target variable.

**Simple Linear Regression** uses one independent variable to model a
linear relationship with one dependent variable.

In this example:

-   Independent variable (`X`): `Study_Hours`
-   Dependent variable (`y`): `Final_Marks`

### 8.2 Why use Simple Linear Regression?

It provides a simple, interpretable baseline for estimating a numerical
outcome from one input. For example, it can estimate final marks from
study hours in this practice dataset.

A model's predictions are estimates, not guaranteed outcomes. The
quality of the model must be evaluated on data not used to train it.

### 8.3 Simple Linear Regression formula

\[ `\hat{y}`{=tex} = b_0 + b_1x \]

**Terms:**

  Symbol   Meaning
  -------- ---------------------------------------------------------------
  `ŷ`      Predicted value of the dependent variable
  `x`      Value of the independent variable
  `b₀`     Intercept: predicted value when `x = 0`
  `b₁`     Slope: predicted change in `y` for a one-unit increase in `x`

The fitted slope and intercept are chosen to minimize the sum of squared
residuals on the training data.

### 8.4 Prepare X and y

``` python
X = df[["Study_Hours"]]
y = df["Final_Marks"]

print("Independent variable:")
print(X.head())

print("Dependent variable:")
print(y.head())
```

Use double brackets for `X` so that it remains a two-dimensional
DataFrame, as expected by Scikit-learn.

### 8.5 Split training and testing data

**Definition:** A train-test split separates observations into a
training set and a testing set.

**Why use it?** The model learns from the training set. The testing set
provides an estimate of how well it predicts observations it did not
train on.

``` python
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))
```

-   `test_size=0.2` assigns 20% of the observations to testing and 80%
    to training.
-   `random_state=42` makes the split reproducible.

### 8.6 Create and train the model

``` python
model = LinearRegression()

model.fit(X_train, y_train)

print("Model trained successfully!")
print("Intercept:", model.intercept_)
print("Slope:", model.coef_[0])
```

**Important:** Call `model.fit()` before `model.predict()`. If the
notebook kernel is restarted, rerun the cells that create and train the
model.

### 8.7 Make predictions

``` python
y_pred = model.predict(X_test)

predictions = pd.DataFrame({
    "Actual_Marks": y_test.values,
    "Predicted_Marks": y_pred
})

print(predictions.head())
```

### 8.8 Interpret the model coefficients

``` python
print("Intercept:", model.intercept_)
print("Slope:", model.coef_[0])
```

-   The intercept is the model's estimated final marks at zero study
    hours. It may not have a useful practical interpretation if zero is
    outside the observed data range.
-   The slope estimates the change in predicted final marks associated
    with one additional study hour in this fitted model.
-   This is an association in the model, not proof that extra study
    hours cause the change.

------------------------------------------------------------------------

## 9. Evaluate the Regression Model

Evaluation metrics compare the model's predictions with actual target
values. Calculate them on the test set to evaluate predictions on
held-out observations.

### 9.1 R² --- Coefficient of Determination

**Definition:** R² measures how much of the variation in the test target
values is explained by the model, relative to predicting the test-set
mean.

**Why use it?** It gives a summary of explanatory fit on the evaluated
data.

**Formula:**

\[ R\^2 = 1 - `\frac{\sum_i (y_i-\hat{y}_i)^2}`{=tex} {`\sum`{=tex}\_i
(y_i-`\bar`{=tex}{y})\^2} \]

**Terms:**

  Symbol        Meaning
  ------------- ---------------------------------------------
  `yᵢ`          Actual target value
  `ŷᵢ`          Predicted target value
  `ȳ`           Mean of actual target values
  Numerator     Sum of squared prediction errors
  Denominator   Total sum of squares around the target mean

**Interpretation:**

-   `1.0`: predictions match all observed target values perfectly.
-   `0.0`: the model performs like predicting the test-set mean under
    the R² definition.
-   Below `0`: the model performs worse than that mean-prediction
    baseline.
-   For example, `0.80` means the model explains 80% of the test
    target's variation under this metric.

R² is not a percentage of predictions that are correct. It can be
negative on test data.

### 9.2 MAE --- Mean Absolute Error

**Definition:** MAE is the average absolute difference between actual
and predicted values.

**Why use it?** It gives an easily interpretable average error in the
same units as the target.

**Formula:**

\[ MAE =
`\frac{1}{n}`{=tex}`\sum`{=tex}\_{i=1}\^{n}\|y_i-`\hat{y}`{=tex}\_i\| \]

**Terms:**

-   `n`: Number of evaluated observations.
-   `yᵢ`: Actual value.
-   `ŷᵢ`: Predicted value.
-   Absolute error: Error size without its positive or negative
    direction.

**Interpretation:** If MAE is `4.5` marks, the model's average absolute
prediction error is 4.5 marks.

### 9.3 RMSE --- Root Mean Squared Error

**Definition:** RMSE is the square root of the average squared
prediction errors.

**Why use it?** Squaring errors gives greater weight to larger errors.
RMSE is expressed in the same units as the target.

**Formula:**

\[ RMSE = `\sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^2}`{=tex} \]

**Terms:**

-   `n`: Number of evaluated observations.
-   `yᵢ`: Actual value.
-   `ŷᵢ`: Predicted value.
-   Squared error: The prediction error multiplied by itself.

**Interpretation:** A larger RMSE than MAE can indicate that some larger
prediction errors are increasing the squared-error average. RMSE is not
simply the typical error for every individual prediction.

### 9.4 Calculate all three metrics

``` python
r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print("Model Evaluation")
print("--------------------")
print("R2 Score:", round(r2, 3))
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))

print(f"\nModel explains {r2 * 100:.2f}% of variation.")
print(f"Average absolute prediction error: {mae:.2f} marks.")
print(f"RMSE: {rmse:.2f} marks.")
```

**How to judge the metrics:**

-   Higher R² is generally better when comparing models on the same
    target and evaluation data.
-   Lower MAE is generally better.
-   Lower RMSE is generally better.
-   There is no universal MAE or RMSE cut-off for a good model. Compare
    errors with the target's scale, business needs and a baseline.
-   Do not compare metrics calculated on different target scales without
    appropriate context.

------------------------------------------------------------------------

## 10. Visualize the Regression Model

### 10.1 Actual values and regression line

``` python
plot_data = pd.DataFrame({
    "Study_Hours": X_test["Study_Hours"].values,
    "Actual_Marks": y_test.values,
    "Predicted_Marks": y_pred
}).sort_values("Study_Hours")

plt.figure(figsize=(10, 6))

plt.scatter(
    plot_data["Study_Hours"],
    plot_data["Actual_Marks"],
    label="Actual Marks"
)

plt.plot(
    plot_data["Study_Hours"],
    plot_data["Predicted_Marks"],
    color="red",
    linewidth=2,
    label="Regression Line"
)

plt.xlabel("Study Hours")
plt.ylabel("Final Marks")
plt.title("Simple Linear Regression: Study Hours vs Final Marks")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("regression_graph.png", dpi=300)
plt.show()
```

**Interpretation:**

-   Points show actual observations.
-   The line shows the fitted model's predictions.
-   The vertical distance between a point and its predicted value is its
    residual.

### 10.2 Actual vs Predicted plot

``` python
plt.figure(figsize=(8, 6))

plt.scatter(y_test, y_pred)

min_value = min(y_test.min(), y_pred.min())
max_value = max(y_test.max(), y_pred.max())

plt.plot(
    [min_value, max_value],
    [min_value, max_value],
    linestyle="--",
    color="red",
    label="Perfect prediction"
)

plt.xlabel("Actual Final Marks")
plt.ylabel("Predicted Final Marks")
plt.title("Actual vs Predicted Values")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("actual_vs_predicted.png", dpi=300)
plt.show()
```

Points closer to the diagonal represent predictions closer to actual
values.

------------------------------------------------------------------------

## 11. Residual Analysis and Model Assumptions

### 11.1 What is a residual?

**Definition:** A residual is the difference between an observed target
value and the value predicted by the model.

**Formula:**

\[ e_i = y_i - `\hat{y}`{=tex}\_i \]

**Terms:**

-   `eᵢ`: Residual for observation `i`.
-   `yᵢ`: Actual observed value.
-   `ŷᵢ`: Predicted value.

A positive residual means the actual value is greater than the
prediction. A negative residual means the actual value is lower than the
prediction.

``` python
residuals = y_test - y_pred

print("Residuals:")
print(residuals.head())
```

### 11.2 Residual plot

**Why use it?** A residual-versus-predicted plot helps investigate
whether a linear model is missing a pattern and whether residual spread
changes across fitted values.

``` python
plt.figure(figsize=(10, 6))

sns.scatterplot(
    x=y_pred,
    y=residuals
)

plt.axhline(
    y=0,
    color="red",
    linestyle="--"
)

plt.xlabel("Predicted Values")
plt.ylabel("Residuals")
plt.title("Residuals vs Predicted Values")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("residual_plot.png", dpi=300)
plt.show()
```

**Interpretation:**

-   A roughly random cloud around zero is consistent with a suitable
    linear form.
-   A curved pattern may indicate non-linearity.
-   A funnel-shaped spread may indicate non-constant variance
    (heteroscedasticity).
-   Isolated points with large residuals may deserve investigation.

### 11.3 Normality of residuals: histogram

**Definition:** The normality assumption concerns the distribution of
model errors (or residuals as an estimate of them), not the requirement
that every input variable be normally distributed.

**Why check it?** Approximate normality is relevant to conventional
small-sample statistical inference, such as certain confidence intervals
and hypothesis tests. It is not required just to calculate predictions
or R², MAE and RMSE.

``` python
plt.figure(figsize=(10, 6))

sns.histplot(
    residuals,
    kde=True
)

plt.title("Distribution of Residuals")
plt.xlabel("Residuals")
plt.tight_layout()
plt.savefig("residual_histogram.png", dpi=300)
plt.show()
```

A roughly symmetric, bell-shaped histogram can be consistent with normal
residuals, but a histogram alone is not a definitive test.

### 11.4 Q-Q plot

**Definition:** A quantile-quantile (Q-Q) plot compares the quantiles of
observed residuals with the quantiles expected from a normal
distribution.

**Why use it?** It can reveal departures from normality, such as
skewness or unusually heavy tails.

``` python
from scipy import stats

plt.figure(figsize=(8, 6))

stats.probplot(
    residuals,
    dist="norm",
    plot=plt
)

plt.title("Q-Q Plot of Residuals")
plt.tight_layout()
plt.savefig("qq_plot.png", dpi=300)
plt.show()
```

Points following the reference line reasonably closely are consistent
with approximate normality. Systematic departures suggest possible
non-normality.

### 11.5 Homoscedasticity (constant variance)

**Definition:** Homoscedasticity means that the variance of the errors
is approximately constant across the range of predictor or fitted
values.

**Why check it?** Unequal error variance can affect conventional
standard errors and inference.

The residual-versus-fitted plot above is a useful visual check. A funnel
pattern may indicate heteroscedasticity.

An additional absolute-residual plot can help inspect changing spread:

``` python
plt.figure(figsize=(10, 6))

plt.scatter(
    y_pred,
    np.abs(residuals)
)

plt.xlabel("Predicted Values")
plt.ylabel("Absolute Residuals")
plt.title("Absolute Residuals vs Predicted Values")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("absolute_residual_plot.png", dpi=300)
plt.show()
```

### 11.6 Independence of errors

**Definition:** Independence means that errors from different
observations are not systematically related.

**Why check it?** Dependence can make conventional statistical inference
unreliable. It is especially important with time-ordered, repeated or
grouped observations.

Independence is primarily assessed using knowledge of how the data was
collected and, where relevant, residuals in their original order. A
Durbin-Watson statistic can be useful for ordered observations:

``` python
from statsmodels.stats.stattools import durbin_watson

dw = durbin_watson(residuals)

print("Durbin-Watson Statistic:", round(dw, 3))
```

Install Statsmodels if needed:

``` bash
pip install statsmodels
```

A value around 2 suggests little first-order autocorrelation. Values
below 2 can indicate positive autocorrelation; values above 2 can
indicate negative autocorrelation. This statistic is not a universal
proof of independence and should only be interpreted when the
observation order is meaningful.

### 11.7 Regression assumption checklist

  -----------------------------------------------------------------------
  Assumption / diagnostic             What to review
  ----------------------------------- -----------------------------------
  Linearity                           Residuals show no systematic curved
                                      pattern

  Normality of errors                 Histogram and Q-Q plot are
                                      reasonably consistent with
                                      normality

  Constant variance                   Residual spread is reasonably
                                      stable across fitted values

  Independence                        Data collection design and residual
                                      order

  Unusual observations                Large residuals and influential
                                      points
  -----------------------------------------------------------------------

These are diagnostic checks, not guarantees. Interpret plots in context
and investigate patterns rather than relying on a single rule or test.

------------------------------------------------------------------------

## 12. Predict for a New Observation

After training the model, it can estimate a value for a new input.

``` python
new_student = pd.DataFrame({
    "Study_Hours": [8]
})

prediction = model.predict(new_student)

print("Predicted Final Marks:", prediction[0])
```

This is a model estimate for a student with eight study hours in the
example dataset. It should not be interpreted as a causal effect or a
guaranteed exam result.

------------------------------------------------------------------------

## 13. Export Results

### Save the metrics

``` python
metrics_df = pd.DataFrame({
    "Metric": ["R2", "MAE", "RMSE"],
    "Value": [r2, mae, rmse]
})

metrics_df.to_csv("regression_metrics.csv", index=False)

print("Regression metrics exported successfully!")
```

### Save actual and predicted values

``` python
predictions = pd.DataFrame({
    "Actual_Marks": y_test.values,
    "Predicted_Marks": y_pred,
    "Residuals": residuals.values
})

predictions.to_csv("regression_predictions.csv", index=False)
```

------------------------------------------------------------------------

## 14. Complete Practical Workflow

1.  Create or load the custom DataFrame.
2.  Inspect data types, summary statistics and missing values.
3.  Select numerical columns for correlation analysis.
4.  Calculate Pearson and Spearman correlation.
5.  Visualize the correlation matrix using a heatmap.
6.  Visualize pairwise relationships using a scatter matrix.
7.  Select one independent variable and one numerical target.
8.  Split the data into training and testing sets.
9.  Create and fit the Linear Regression model.
10. Predict values for the test set.
11. Calculate R², MAE and RMSE.
12. Plot the regression line and actual-versus-predicted values.
13. Calculate residuals and inspect diagnostic plots.
14. Record findings, limitations and business interpretation.
15. Save the notebook and relevant output files.

------------------------------------------------------------------------

## 15. Quick Reference

  --------------------------------------------------------------------------
  Concept / term          Meaning                 Python
  ----------------------- ----------------------- --------------------------
  DataFrame               Two-dimensional         `pd.DataFrame()`
                          labelled data           

  Correlation             Direction and strength  `.corr()`
                          of association          

  Pearson                 Linear correlation      `pearsonr()`

  Spearman                Rank-based monotonic    `spearmanr()`
                          correlation             

  p-value                 Evidence against a      Function result
                          specified null          
                          hypothesis              

  Heatmap                 Color-coded matrix      `sns.heatmap()`

  Scatter matrix          Pairwise scatter plots  `sns.pairplot()`

  Independent variable    Model input (`X`)       `df[["Study_Hours"]]`

  Dependent variable      Numerical target (`y`)  `df["Final_Marks"]`

  Train-test split        Separate training and   `train_test_split()`
                          test observations       

  Linear Regression       Fits a linear           `LinearRegression()`
                          prediction model        

  Fit                     Train the model         `model.fit()`

  Predict                 Generate model          `model.predict()`
                          estimates               

  R²                      Explained variation     `r2_score()`
                          relative to mean        
                          baseline                

  MAE                     Mean absolute           `mean_absolute_error()`
                          prediction error        

  RMSE                    Root mean squared       `mean_squared_error()` +
                          prediction error        square root

  Residual                Actual minus predicted  `y_test - y_pred`
                          value                   

  Q-Q plot                Compare residual        `stats.probplot()`
                          quantiles with normal   
                          quantiles               

  Homoscedasticity        Approximately constant  Residual plot
                          error variance          

  Durbin-Watson           First-order residual    `durbin_watson()`
                          autocorrelation         
                          diagnostic              
  --------------------------------------------------------------------------

------------------------------------------------------------------------

## 16. Practical Task Checklist

-   [ ] Create or load a dataset using Pandas.
-   [ ] Calculate Pearson correlation coefficients.
-   [ ] Calculate Spearman correlation coefficients.
-   [ ] Interpret correlation coefficients and p-values.
-   [ ] Visualize correlations in a heatmap.
-   [ ] Visualize relationships in a scatter matrix.
-   [ ] Build a Simple Linear Regression model using Scikit-learn.
-   [ ] Interpret R², MAE and RMSE.
-   [ ] Plot actual values and the regression line.
-   [ ] Calculate residuals.
-   [ ] Plot residuals and review model assumptions.
-   [ ] Save `regression_analysis.ipynb`.
-   [ ] Document findings and limitations.

------------------------------------------------------------------------

## 17. Viva Questions and Answers

### Q1. What is the difference between correlation and causation?

**Answer:** Correlation describes an association between variables.
Causation means that a change in one variable produces a change in
another. Correlation alone does not prove causation.

### Q2. What does R² measure?

**Answer:** R² measures how much variation in the target is explained by
the model relative to predicting the target mean, on the evaluated data.

### Q3. What is the difference between Pearson and Spearman correlation?

**Answer:** Pearson measures linear association using original values.
Spearman measures monotonic association using ranks.

### Q4. What is Simple Linear Regression?

**Answer:** It is a regression method that models a numerical target
using one independent variable and a straight-line relationship.

### Q5. What is the formula for Simple Linear Regression?

**Answer:** `ŷ = b₀ + b₁x`, where `ŷ` is the predicted value, `b₀` is
the intercept, `b₁` is the slope and `x` is the input.

### Q6. What is the difference between MAE and RMSE?

**Answer:** MAE averages absolute errors. RMSE squares errors before
averaging and taking the square root, so larger errors have more
influence.

### Q7. What is a residual?

**Answer:** A residual is the difference between an actual value and its
predicted value: `actual - predicted`.

### Q8. Why do we split data into training and testing sets?

**Answer:** The training set is used to fit the model. The test set
evaluates how well the model predicts observations that were not used
for fitting.

### Q9. What is homoscedasticity?

**Answer:** It means that the variance of the errors is approximately
constant across the range of fitted values or predictors.

### Q10. Why do we use a Q-Q plot?

**Answer:** A Q-Q plot helps assess whether residual quantiles are
reasonably consistent with a theoretical normal distribution.

------------------------------------------------------------------------

## 18. AI Tasks and CIA Activities

Complete the learning portal activities required for this lesson:

-   **Ask CIA:** "Explain the difference between correlation and
    causation with a business example."
-   **Research:** "What regression techniques do data analysts use most
    in business analysis?"
-   **Career:** Use the CIA Career tab to search for "Regression
    Analysis" roles and explore the required skills.
-   **Review:** Submit the deliverable to CIA for feedback.
-   **Work log:** Document useful CIA insights and the work completed.

Do not mark an activity as completed until it has actually been done.

------------------------------------------------------------------------

## 19. Git and GitHub Workflow

### Create the feature branch

``` bash
git checkout main
git pull origin main
git checkout -b feature/week-4-day-3
```

If the branch already exists locally, switch to it rather than creating
it again:

``` bash
git checkout feature/week-4-day-3
```

### Stage and commit

``` bash
git add .
git commit -m "feat: correlation-regression week-4-day-3 complete"
```

### Push the branch

``` bash
git push -u origin feature/week-4-day-3
```

### Pull Request title

`Week 4 Day 3 – Regression Analysis`

### Suggested Pull Request description

-   Calculated Pearson and Spearman correlation coefficients.
-   Visualized correlations using a heatmap and scatter matrix.
-   Built a Simple Linear Regression model using Scikit-learn.
-   Evaluated the model using R², MAE and RMSE.
-   Plotted residuals and reviewed regression assumptions.
-   Added the notebook and relevant analysis outputs.

Raise the Pull Request and link the deliverable in its description.

------------------------------------------------------------------------

## 20. Suggested Project Structure

``` text
cynaris-internship-Abrar/
│
└── week4/
    └── Day3/
        ├── README.md
        ├── regression_analysis.ipynb
        ├── custom_student_data.csv
        ├── regression_metrics.csv
        ├── regression_predictions.csv
        └── outputs/
            ├── correlation_heatmap.png
            ├── scatter_matrix.png
            ├── regression_graph.png
            ├── actual_vs_predicted.png
            ├── residual_plot.png
            ├── residual_histogram.png
            ├── qq_plot.png
            └── absolute_residual_plot.png
```

Only include output files that you actually generated.

------------------------------------------------------------------------

## 21. Learning Outcomes

After completing this practical, I should be able to:

-   Measure linear and monotonic relationships using Pearson and
    Spearman correlation.
-   Explain why correlation does not establish causation.
-   Create and interpret heatmaps and scatter matrices.
-   Build a Simple Linear Regression model using Scikit-learn.
-   Explain the regression equation, slope and intercept.
-   Evaluate predictions using R², MAE and RMSE.
-   Use residual plots and a Q-Q plot to review model assumptions.
-   Explain model results and limitations in a business context.

------------------------------------------------------------------------

## 22. References and Learning Resources

-   [Cynaris Learning
    Portal](https://cynarissolutions.com/candidate/learn)
-   [Scikit-learn --- Linear
    Regression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html)
-   [Scikit-learn --- Model
    Evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html)
-   [Pandas Documentation](https://pandas.pydata.org/docs/)
-   [NumPy Documentation](https://numpy.org/doc/stable/)
-   [Matplotlib Documentation](https://matplotlib.org/stable/)
-   [Seaborn Documentation](https://seaborn.pydata.org/)
-   [SciPy Statistics
    Documentation](https://docs.scipy.org/doc/scipy/reference/stats.html)
-   [Kaggle Datasets](https://www.kaggle.com/datasets)
-   [SQLZoo Practice](https://sqlzoo.net/)
-   [Storytelling with Data ---
    Books](https://www.storytellingwithdata.com/books)
-   [Regression Analysis: An Introduction to Linear and Logistic
    Regression --- YouTube](https://www.youtube.com/watch?v=FLJ0yYetywE)

------------------------------------------------------------------------

## 23. Internship Details

-   **Organization:** Cynaris Solutions Pvt. Ltd.
-   **Program:** Data Analyst Intern
-   **Week:** 4
-   **Day:** 3
-   **Topic:** Regression Analysis
-   **Deliverable:** `regression_analysis.ipynb`
-   **Branch:** `feature/week-4-day-3`
-   **Commit message:**
    `feat: correlation-regression week-4-day-3 complete`
-   **Technologies:** Python, Pandas, NumPy, Matplotlib, Seaborn, SciPy,
    Scikit-learn, Jupyter Notebook, Git and GitHub

**Project status:** Learning notes and practical implementation. Update
this status after completing and verifying the notebook, Git tasks, work
log and CIA activities.

#DataAnalytics #RegressionAnalysis #Correlation #LinearRegression
#Python #Pandas #NumPy #Matplotlib #Seaborn #ScikitLearn #Cynaris
#GitHub
