## Retail Sales & Financial Analysis Overview

This project analyzes retail sales data to identify trends, evaluate profitability, and measure financial performance. Using Python, SQL, and Power BI, the goal is to turn raw data into actionable business insights and recommendations.

## Business Objectives

- Analyze revenue, profit, and profit margins.
- Identify top-performing and underperforming products and regions.
- Evaluate monthly sales trends and growth.
- Develop data-driven recommendations to improve profitability.

## Tools & Technologies

- Python: Data cleaning, analysis, and visualization
- pandas: Data manipulation and exploration
- SQL: Data querying and business analysis
- Power BI: Interactive dashboards and reporting
- Excel: Financial analysis and validation
- GitHub: Version control and project documentation

## Project Structure

- data/ — Raw and processed datasets
- notebooks/ — Python notebooks for cleaning and analysis
- sql/ — SQL queries used to answer business questions
- powerbi/ — Dashboard files and screenshots
- reports/ — Findings and business recommendations

## Key Business Questions

1. Which products and regions generate the most revenue and profit?
2. How do revenue and profit margins change over time?
3. Which categories or regions have the weakest profitability?
4. What actions could improve financial performance?

## Methodology

1. Inspect and clean the raw sales dataset.
2. Validate data quality and financial calculations.
3. Analyze sales and profitability using SQL.
4. Calculate sales, profit, profit margin, and year-over-year profit changes. 
5. Build an interactive Power BI dashboard.
6. Summarize findings and develop business recommendations.

## Key Findings

- Superstore recorded $2.33M in sales and $292.27K in profit across 5,111 orders, with a 12.56% profit margin.
- Copiers were the most profitable sub-category, while Tables recorded the largest loss.
- December Binders profit fell by $9,860.58 from 2025 to 2026. The Ibico EPK-21 accounted for about 29% of the decline. 

## Business Recommendations

- Review deep discounts on binding equipment. The Ibico EPK-21 had an 80% average discount and a $2,929.48 loss in December 2026. Test a lower discount and track its effect on sales and profit.
- Investigate why Tables had the largest loss of any sub-category. Break down profit by product and discount level before changing prices or promotions.

## Data Source & Assumptions

This project uses the Tableau Sample Superstore dataset. Total orders are counted using distinct Order IDs because one order can contain multiple product lines. Profit margin is total profit divided by total sales.

## Project Status

Complete. This project includes Python data preparation, SQL analysis, a two-page Power BI report, and documented findings and recommendations. 

## Power BI Report

### Sales & Profit Overview

The Superstore dataset recorded $2.33M in sales and $292.27K in profit across 5,111 orders, with a 12.56% profit margin.

![Sales and Profit Overview](images/sales-profit-overview.png)

### Binders Analysis

December Binders profit fell from $7,170.35 in 2025 to a $2,690.23 loss in 2026. The Ibico EPK-21 Electric Binding System recorded a $2,929.48 loss at an 80% average discount, accounting for about 29% of the year-over-year profit decline.

![December Binders Analysis](images/binders-analysis.png)