# food_delivery_analysis
End-to-end food delivery analytics using Excel, SQL, Python and Power BI


# Food Delivery Analytics

End-to-end analysis of 99,999 food delivery orders (Jan 2025 to Aug 2026) using Excel, SQL, Python and Power BI.

## Key Findings
- Total revenue: 51.38M INR from 99,999 orders (average order value: 513.8 INR)
- Average customer rating: 4.36, average delivery time: about 37 minutes
- Revenue is evenly spread across 12 cities (4.22M to 4.40M each); Mumbai is highest
- Top restaurant: Popeyes (2.34M); top menu item: Chocolate Cake (3.39M)
- Monthly revenue is stable, between 0.99M and 1.19M
- Estimated profit: 10.18M INR; total discounts given: 4.59M INR

## Tools and Their Role
| Tool | What I did |
|------|-----------|
| Excel | 6 pivot tables for a first look at the data |
| SQL (MySQL) | Loaded the data, handled blank values, wrote 6 analysis queries |
| Python (pandas, matplotlib) | Cleaned the data and created 6 charts |
| Power BI | Built the final dashboard (summary page and 4 chart pages) |

## Data Cleaning
- The raw file had 100,000 rows; one malformed row was skipped (99,999 remain)
- Blank values in numeric columns were converted to NULL
- Dates were converted to a standard format

## Dashboard Preview
[Open the full dashboard (PDF)](Power%20BI/Dashboard.pdf)

## Project Structure
- `Excel/` pivot tables
- `SQL/` table creation and analysis queries
- `Python/` cleaning script, charts and cleaned data
- `Power BI/` dashboard file and screenshots

All monetary values are in Indian Rupees (INR), as provided in the dataset.
