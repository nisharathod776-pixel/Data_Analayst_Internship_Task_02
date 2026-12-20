\# Retail Profitability Analysis



\## 1. Project Overview



Retail Profitability Analysis is a Python-based data analysis project that evaluates retail sales, costs, gross profit, gross margin, and return rates.



The project analyses retail transaction data to understand profitability across different months, product categories, and regions.



\## 2. Project Objectives



\- Calculate net sales and total cost.

\- Calculate gross profit and gross margin.

\- Analyse monthly profitability.

\- Compare profitability across product categories.

\- Compare profitability across regions.

\- Calculate transaction return rates.

\- Validate the analysis results.



\## 3. Technologies Used



\- Python

\- Pandas

\- NumPy

\- Microsoft Excel

\- OpenPyXL



\## 4. Dataset



The project uses the supplied retail transaction dataset and the cleaned dataset produced during Task 01.



The cleaned dataset contains 483 accepted transaction records.



Main columns include order ID, date, region, category, quantity, unit price, unit cost, and returned status.



\## 5. Business Calculations



\- Net Sales = Quantity × Unit Price

\- Total Cost = Quantity × Unit Cost

\- Gross Profit = Net Sales − Total Cost

\- Gross Margin (%) = (Gross Profit / Net Sales) × 100

\- Return Rate (%) = (Returned Transactions / Total Transactions) × 100



Returned transactions are excluded from net sales and cost calculations.



\## 6. Analysis Performed



The project includes:



\- Overall profitability analysis

\- Monthly profitability analysis

\- Category-wise profitability analysis

\- Region-wise profitability analysis

\- Transaction-level profitability details

\- Excel charts and summary reports



\## 7. Validation



Eight workbook validation checks passed.



Three additional Python validation test cases also passed:



1\. Normal input

2\. Missing input file

3\. Constraint violation



Validation evidence is saved in the evidence folder.



\## 8. How to Run the Project



Install the required libraries:



```bash

python -m pip install pandas numpy openpyxl

```



Run the analysis:



```bash

python scripts/profitability\_analysis.py

```



Run validation tests:



```bash

python scripts/validation.py

```



Generate the Excel report:



```bash

python scripts/create\_excel\_report.py

```



Run the inspection script:



```bash

python scripts/data\_inspection.py

```



\## 9. Output Files



The output folder contains:



\- overall\_summary.csv

\- monthly\_profitability.csv

\- category\_profitability.csv

\- region\_profitability.csv

\- profitability\_detail.csv

\- findings.md

\- Retail\_Profitability\_Analysis.xlsx



\## 10. Validation Evidence



The evidence folder contains validation test results and supporting screenshots.



\## 11. Conclusion



This project demonstrates retail profitability analysis using Python, data validation, aggregation, and Excel reporting. It provides an overview of financial performance across different business dimensions.





