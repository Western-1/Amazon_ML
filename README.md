# ETL Pipeline: Amazon Sales Data

## Overview
This project implements a complete ETL pipeline for Amazon product listings provided in a CSV format. The pipeline performs:
- Raw data ingestion and structure validation
- Cleaning of missing, malformed, and duplicated records
- Numeric normalization and feature engineering
- Filtering and aggregation for analysis
- Export of cleaned and structured data

---

## ETL Summary

| Metric                                       | Value     |
|---------------------------------------------|-----------|
| Initial rows in raw dataset                 | 1,465     |
| Final rows after cleaning                   | 1,351     |
| Total rows removed                          | 114       |
| Missing `rating` values filled (mean)       | 1         |
| Missing `rating_count` values filled (0)    | 1,139     |
| Rows dropped due to missing `product_name`  | 0         |
| Duplicate `product_id` entries removed      | 114       |
| Filtered products (Computers&Accessories, rating_count > 100) | 50 |

---

## Data Cleaning Logic

### Missing Values
| Column        | Handling           |
|---------------|--------------------|
| `rating`      | Converted to float; NaN filled with column mean |
| `rating_count`| Converted to int; NaN filled with 0 |
| `product_name`| Rows with NaN dropped |

### Numeric Column Normalization
| Column               | Cleaning Actions         |
|----------------------|--------------------------|
| `discounted_price`   | Removed ₹ and commas; converted to float |
| `actual_price`       | Removed ₹ and commas; converted to float |
| `discount_percentage`| Removed %; converted to float |
| `rating`, `rating_count`| Already cleaned and cast to numeric types |

### Duplicates
- Duplicates identified using `product_id`
- First occurrence preserved; rest removed

---

## Feature Engineering

| Feature Name       | Description                              |
|--------------------|------------------------------------------|
| `discount_amount`  | `actual_price - discounted_price`        |
| `rating_category`  | Buckets: High (≥4), Medium (3–3.99), Low (<3) |

---

## Filtered Dataset

- Category contains `'Computers&Accessories'`
- Rating count > 100
- Total records in filtered view: **50**

---

## Aggregation

Performed groupby on `category` and calculated:
- Mean `rating`
- Sum of `rating_count`

Results saved to: `aggregated_computers_accessories.csv`

---

## Value for ML Applications

- Imputation preserves numeric integrity for modeling
- Normalized formats reduce preprocessing complexity
- Duplicates removed for statistical accuracy
- Engineered features enable classification and segmentation tasks

---

## Output Files

- `cleaned_amazon_sales.csv` — fully cleaned and enriched dataset
- `aggregated_computers_accessories.csv` — grouped summary for category-level insights
- `AmazonFileTest.py` — processing script implementing the logic above

## Created by

**Andriy Vlonha** (nickname: *Western*)  
GitHub: [github.com/western](https://github.com/western-1)

---

## License

This project is dedicated to the public domain under the [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/) license.  
You are free to use, modify, and distribute the code for any purpose — personal, educational, or commercial — without restriction.  
Attribution is appreciated but not required.

If you reuse this work, feel free to credit: *Andriy Vlonha (Western-1)*.
