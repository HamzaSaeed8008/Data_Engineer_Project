# Data Engineer Project

Learning Data Engineering step by step with Python and pandas.

## Project 1: Mini Sales Cleaner

A small ETL pipeline that cleans a messy sales CSV.

```
sales_raw.csv  ->  Python (pandas)  ->  sales_clean.csv
   Extract            Transform             Load
```

### What it cleans
- Duplicate rows (116 rows -> 102 rows after all steps)
- Missing customer names and cities (filled with "Unknown")
- Missing price or quantity (row removed)
- Negative quantity or price (row removed)
- Bad dates (row removed)
- Extra spaces and wrong capital letters in names, cities and products

### Folder structure
```
Data_Engineer_Project/
├── make_data.py
└── sales_etl_mini/
    ├── data/
    │   ├── raw/
    │   └── processed/
    └── main.py
```

### How to run
```bash
python make_data.py
python sales_etl_mini/main.py
```

### Tools used
Python 3, pandas, Git, GitHub