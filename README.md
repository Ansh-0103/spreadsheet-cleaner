# Spreadsheet Cleaner

A small Python tool that cleans messy CSV files: it fixes text, numbers and dates, removes duplicate rows, and reports what is still missing. Your original file is never changed.

## What it does

- Removes extra spaces and makes all text lowercase, so `Food`, `FOOD` and ` food ` become one value
- Converts the `amount` column to numbers and the `date` column to dates
- Turns values it can't read (like `abc` as an amount) into empty values, so one bad cell doesn't break the file
- Removes duplicate rows, after the cleaning, so rows that only differed by spaces or capitals are caught
- Prints a short report: rows before and after, duplicates removed, and missing values per column

## What you need

- Python 3
- pandas

Install it with:

```
pip install -r requirements.txt
```

## How to run

Put your CSV file in the same folder as `cleaner.py`, then run:

```
python cleaner.py yourfile.csv
```

The cleaned data is saved to a **new** file next to it. For example, `messy_data.csv` becomes `messy_data_clean.csv`.

## Example

A messy input (`messy_data.csv`):

```
date,category,amount
2026-11-02, transport ,80
2026-11-03,FOOD,300
2026-11-03,FOOD,300
2026-11-08,  Health,120
```

After cleaning (`messy_data_clean.csv`):

```
date,category,amount
2026-11-02,transport,80.0
2026-11-03,food,300.0
2026-11-08,health,120.0
```

The report printed in the terminal:

```
Rows before: 10
Rows after: 8
Duplicates removed: 2
Saved to messy_data_clean.csv
Missing values per column:
date        0
category    0
amount      1
dtype: int64
```

## Safety

The tool never overwrites your original file. It always writes to a separate `_clean.csv` file, and it stops with an error if the output name would match the input name.

## Limits

- It expects the columns to be named `date` and `amount`
- It reports missing values but does not fill them in
- It works on CSV files only

