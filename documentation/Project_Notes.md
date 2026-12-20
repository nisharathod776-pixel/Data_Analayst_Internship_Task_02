\# Retail Profitability Analysis – Project Notes



\## 1. Project Introduction



\*\*Project Name:\*\* Retail Profitability Analysis



\*\*Task:\*\* Data Analyst Internship – Task 02



\*\*Objective:\*\* Analyse retail transaction data to calculate sales, costs, gross profit, gross margin, and return rates.



The project uses Python for data processing and analysis and Microsoft Excel for reporting and visualisation.



\## 2. Project Objectives



1\. Calculate net sales and total cost.

2\. Calculate gross profit and gross margin.

3\. Analyse monthly profitability.

4\. Analyse category-wise profitability.

5\. Analyse region-wise profitability.

6\. Calculate transaction return rates.

7\. Validate calculations and document findings.



\## 3. Project Folder Structure



\- data – Raw and cleaned datasets.

\- scripts – Python scripts for inspection, analysis, validation, and Excel reporting.

\- output – Generated CSV reports, findings, and Excel workbook.

\- documentation – Project notes, README, and supplied reference documents.

\- evidence – Validation results and supporting screenshots.



\## 4. Dataset Information



The supplied raw dataset contains 525 records and 8 columns.



The cleaned dataset contains 483 accepted records.



\### Task 01 cleaning reconciliation



\- Original records: 525

\- Exact duplicates removed: 25

\- Quarantined records: 17

\- Accepted records: 483



Reconciliation:



525 - 25 - 17 = 483



\## 5. Step 1 – Data Inspection



\*\*Script:\*\* scripts/data\_inspection.py



The dataset was inspected to understand:



\- Dataset dimensions

\- Column names and data types

\- Missing values

\- Duplicate records

\- Invalid dates

\- Numeric values

\- Category and region distributions

\- Returned and non-returned transactions



Important observations:



\- Cleaned records: 483

\- Returned transactions: 39

\- Non-returned transactions: 444

\- Transaction return rate: 8.07%

\- Missing values in cleaned data: 0



\## 6. Step 2 – Profitability Analysis



\*\*Script:\*\* scripts/profitability\_analysis.py



The cleaned dataset was used to calculate financial metrics.



\### Business formulas



Net Sales = Quantity × Unit Price



Total Cost = Quantity × Unit Cost



Gross Profit = Net Sales - Total Cost



Gross Margin (%) = (Gross Profit / Net Sales) × 100



Return Rate (%) = (Returned Transactions / Total Transactions) × 100



\### Returned transaction treatment



Transactions with returned = 1 are excluded from net sales and total cost.



They remain included in transaction counts and return-rate calculations.



\### Overall results



\- Total Transactions: 483

\- Returned Transactions: 39

\- Non-Returned Transactions: 444

\- Net Sales: 699,180.00

\- Total Cost: 454,517.12

\- Gross Profit: 244,662.88

\- Gross Margin: 34.99%

\- Return Rate: 8.07%



\## 7. Step 3 – Profitability Analysis by Business Dimension



The analysis was grouped into three dimensions.



\### Monthly Analysis



Profitability was calculated for January to May 2026.



\### Category Analysis



The four categories analysed were:



\- Accessories

\- Electronics

\- Home

\- Office



\### Region Analysis



The four regions analysed were:



\- East

\- North

\- South

\- West



Gross margin was calculated using aggregated gross profit divided by aggregated net sales.



\## 8. Step 4 – Excel Reporting



\*\*Script:\*\* scripts/create\_excel\_report.py



An Excel workbook was generated:



output/Retail\_Profitability\_Analysis.xlsx



It contains six sheets:



1\. Overall Summary

2\. Monthly Analysis

3\. Category Analysis

4\. Region Analysis

5\. Transaction Details

6\. Validation



Charts were added for overall financial performance, monthly gross profit, category-wise gross profit, and region-wise gross profit.



\## 9. Step 5 – Validation Testing



\*\*Script:\*\* scripts/validation.py



Eight workbook validation checks passed.



Three additional Python test cases were executed:



| Test case | Result |

|---|---|

| Normal input | PASS |

| Missing input | PASS |

| Constraint violation | PASS |



The tests verified valid input, missing-file handling, and rejection of a zero quantity.



Evidence file:



evidence/validation\_test\_results.csv



The original cleaned dataset was not modified during the constraint violation test.



\## 10. Step 6 – Findings



The overall analysis produced:



\- Net Sales: 699,180.00

\- Gross Profit: 244,662.88

\- Gross Margin: 34.99%

\- Return Rate: 8.07%



Detailed business findings are documented in output/findings.md.



\## 11. Technologies and Libraries



\- Python

\- Pandas

\- NumPy

\- OpenPyXL

\- Microsoft Excel



\## 12. Key Learning Outcomes



Through this project, I practised:



\- Inspecting structured datasets

\- Understanding data quality

\- Reading and processing CSV files

\- Applying business calculations

\- Using Pandas for aggregation

\- Calculating profitability metrics

\- Validating data and calculations

\- Creating Excel reports and charts

\- Documenting analytical workflows



\## 13. Conclusion



This project demonstrates a complete retail profitability analysis workflow, from using the cleaned dataset and validating its quality to calculating financial KPIs, analysing business dimensions, and presenting results through Excel reports.

