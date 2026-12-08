# Exploratory Data Analysis (EDA) – Retail Sales Data

**Module:** Data Analytics, Module 5
**Tools used:** Python, pandas, matplotlib

## What I did
I explored a retail sales dataset (302 rows, 9 columns) before drawing any conclusions, using the steps from the lesson.

1. **Data profile:** checked size, columns, types, duplicates and missing values.
2. **Summary statistics:** mean, median, min and max for every number column.
3. **Distribution:** drew a histogram of `total_amount`.
4. **Outliers:** drew a box plot by category and used the IQR rule to find unusual orders.
5. **Relationships:** drew a scatter plot (`unit_price` vs `total_amount`) and a cross-tab (region × category).

## Main findings
- **Data quality:** 2 duplicate rows. `customer_age` has 6.0% missing values and `rating` has 9.9% missing.
- **Skewed amounts:** the mean order is 4,384 INR but the median is 2,820 INR. A few very large orders pull the mean up, so the median is a better "typical" value.
- **Outliers:** 23 orders are above the IQR limit of 11,269 INR. The biggest one (order 1151, 101,904 INR) looks too large and should be checked before any analysis.
- **Category:** Electronics has the highest average order (5,543 INR) and Books the lowest (904 INR), after removing outliers.
- **Relationships:** `unit_price` and `total_amount` have a moderate positive link (correlation 0.65). Discount and rating have a weak negative link (-0.24), which is not strong proof of anything.
- **Cross-tab:** North sells the most Clothing orders (30). West has the fewest Books orders (8).

## What I learned
- Always check size, types and missing values first, because they change how I handle the data.
- Mean and median can be very different when data is skewed.
- A histogram shows the shape of the data, and a box plot shows outliers clearly.
- A correlation is only a hint. EDA tells me where to look, not why something happens.

## Files
| File | What it is |
|---|---|
| `make_data.py` | Creates the practice dataset |
| `sales_data.csv` | The dataset |
| `eda.py` | The full EDA code |
| `eda_results.txt` | Printed output of the analysis |
| `charts/` | Histogram, box plot, scatter plot, cross-tab, missing values |
| `screenshots/` | Proof images of the output |

## How to run
```
pip install pandas matplotlib numpy
python make_data.py
python eda.py
```

## Charts
![Histogram](charts/01_histogram.png)
![Box plot](charts/02_boxplot.png)
![Scatter](charts/03_scatter.png)
![Cross-tab](charts/04_crosstab.png)
![Missing values](charts/05_missing_values.png)

## Output screenshots
![Profile](screenshots/01_data_profile.png)
![Summary](screenshots/02_summary_statistics.png)
![Outliers and relationships](screenshots/03_outliers_and_relationships.png)
