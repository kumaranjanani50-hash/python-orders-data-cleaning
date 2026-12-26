# Python Orders Data Cleaning with Pandas

## Project Overview
This project cleans a messy orders dataset using Python and Pandas. It identifies and fixes data quality issues such as inconsistent dates, city names, order status, numeric values, missing quantities, and duplicate records.

## Technologies Used
- Python
- Pandas
- CSV
- VS Code

## Dataset
The project uses a sample dataset containing 126 fictional customer orders with 8 columns.

## Data Cleaning Tasks
- Standardized text values and removed extra spaces.
- Corrected inconsistent city spellings.
- Standardized order status values.
- Converted mixed date formats into a consistent format.
- Cleaned numeric values such as quantity and unit price.
- Removed exact duplicate rows.
- Handled missing quantities by replacing them with 1.
- Calculated revenue for delivered orders by city.

## Cleaning Report

| Metric | Result |
|---|---:|
| Original rows | 126 |
| Cleaned rows | 120 |
| Duplicate rows removed | 6 |
| Missing quantities | 10 |
| Missing values after cleaning | 0 |

## Revenue Calculation

Revenue is calculated using:

Revenue = Quantity × Unit Price

The script groups delivered orders by city and calculates revenue for each city.

## Project Files

- `messy-orders-sample.csv` – Original dataset
- `clean_orders.py` – Python data cleaning script
- `orders_clean.csv` – Cleaned dataset
- `cleaning_report.txt` – Generated cleaning report
- `requirements.txt` – Required Python library

## How to Run

1. Install Python.
2. Install Pandas:

   `pip install pandas`

3. Place the original CSV file in the project folder.
4. Run:

   `python clean_orders.py`

5. The cleaned CSV and cleaning report will be generated automatically.

## Learning Outcomes
- Practical data cleaning using Pandas
- Handling missing values and duplicates
- Working with dates and numeric data
- Data grouping and revenue analysis
- Generating automated cleaning reports

## Author
Janani K
B.Tech Computer Science and Engineering