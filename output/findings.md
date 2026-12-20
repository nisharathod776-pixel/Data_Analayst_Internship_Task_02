# Retail Profitability Analysis - Key Findings



## 1. Project Overview



This project analyses a simulated retail transaction dataset to understand sales performance, costs, gross profit, gross margin, and return rates.



The analysis uses 483 accepted transactions from the cleaned dataset.



## 2. Calculation Method



- Net Sales = Quantity x Unit Price for non-returned transactions.

- Cost = Quantity x Unit Cost for non-returned transactions.

- Gross Profit = Net Sales - Cost.

- Gross Margin (%) = (Gross Profit / Net Sales) x 100.

- Return Rate (%) = (Returned Transactions / Total Transactions) x 100.



Returned transactions are excluded from net sales and cost calculations but included in transaction counts and return-rate calculations.



## 3. Overall Results



| Metric | Result |

|---|---:|

| Total Transactions | 483 |

| Returned Transactions | 39 |

| Non-Returned Transactions | 444 |

| Net Sales | 699,180.00 |

| Total Cost | 454,517.12 |

| Gross Profit | 244,662.88 |

| Gross Margin | 34.99% |

| Return Rate | 8.07% |



## 4. Key Business Findings



### Finding 1 - Monthly Performance



May recorded the highest monthly gross profit of 51,560.21 and the lowest monthly return rate of 3.96%.



March recorded the highest monthly net sales of 150,400.00, but its gross margin was the lowest among the five months at 33.13%.



### Finding 2 - Category Performance



The Home category generated the highest net sales of 190,450.00 and the highest gross profit of 68,606.18.



Electronics recorded the highest category return rate at 10.08%, with 13 returned transactions.



### Finding 3 - Regional Performance



The West region generated the highest net sales of 195,320.00 and gross profit of 67,471.98.



The North region recorded the highest regional gross margin at 36.17%, while the South region had the highest regional return rate at 9.73%.



## 5. Assumptions



- The supplied cleaned dataset is used for profitability calculations.

- Returned transactions have zero net sales and zero cost in this practice analysis.

- Return rate is calculated using transaction counts.

- Gross margin is calculated from aggregated gross profit divided by aggregated net sales.

- Currency is not specified in the supplied dataset; therefore, financial values are reported in dataset units.



## 6. Limitations



- The dataset is simulated and does not represent actual business transactions.

- The analysis covers January to May 2026 only.

- Findings describe the supplied dataset and should not be treated as forecasts or proof of business causes.



## 7. Generated Outputs



The output folder contains:



- profitability_detail.csv

- overall_summary.csv

- monthly_profitability.csv

- category_profitability.csv

- region_profitability.csv

- findings.md

- Retail_Profitability_Analysis.xlsx



The evidence folder contains validation test results and supporting screenshots.



## 8. Conclusion



The analysis generated total net sales of 699,180.00 and gross profit of 244,662.88, with an overall gross margin of 34.99%.



The project demonstrates data inspection, profitability calculations, business-dimension analysis, validation testing, and Excel reporting using Python and Microsoft Excel.


