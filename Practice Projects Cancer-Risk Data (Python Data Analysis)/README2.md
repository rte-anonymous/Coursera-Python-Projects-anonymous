# Processing Cancer-Risk Data

A Python project for selecting, sorting, and exporting county-level cancer-risk data from a larger CSV dataset.

This project builds on a previous CSV-loading exercise and focuses on processing 2D tabular data represented as nested lists. It reads a large cancer-risk dataset, extracts the most relevant columns, sorts the rows by lifetime cancer-risk in descending numeric order, and writes the cleaned result to a trimmed CSV file for later use. 

## Overview

The program works with a processed Environmental Protection Agency county-level cancer-risk dataset stored as a CSV file. The main goal is to transform the full table into a smaller, more useful one by:

* selecting specific columns
* sorting rows numerically by cancer-risk
* exporting the processed result to a new CSV file

The final trimmed dataset includes:

* State name
* County name
* FIPS county code
* Population
* Lifetime cancer-risk

These correspond to columns A, B, C, E, and L in the original dataset. 

## Features

* Reads CSV data into nested Python lists
* Selects specific columns from a 2D table
* Sorts rows by a numeric column in descending order
* Writes processed data back to a CSV file
* Generates a trimmed cancer-risk dataset for later projects
* Compares output against a provided solution file

## Project Structure

```text
.
├── Practice Project 2 Processing Cancer-Risk Data (Python Data Analysis).py
├── test_case.csv
├── cancer_risk05_v4_county.csv
├── cancer_risk_trimmed.csv
└── cancer_risk_trimmed_solution.csv
```

## Files Included

### `Practice Project 2 Processing Cancer-Risk Data (Python Data Analysis).py`

Main program file containing:

* `print_table(table)`
* `read_csv_file(file_name)`
* `write_csv_file(csv_table, file_name)`
* `select_columns(my_table, col_indices)`
* `sort_by_column(my_table, col_idx)`
* `test_part2_code()`

The script uses Python’s built-in `csv` module, reads CSV files into nested lists, selects required columns, sorts by numeric risk values, writes the trimmed output, and checks it against the provided solution. 

### `test_case.csv`

A small test CSV used to verify:

* reading a CSV file
* selecting specific columns
* sorting rows by a numeric column

The printed example output in the source file shows that this test case contains three rows of numeric string data. 

### `cancer_risk05_v4_county.csv`

The full county-level cancer-risk dataset used as the main input for the project.

### `cancer_risk_trimmed.csv`

The output file produced by the script after:

1. selecting columns A, B, C, E, and L
2. sorting by lifetime cancer-risk in descending order
3. writing the processed table to disk 

### `cancer_risk_trimmed_solution.csv`

A provided reference solution used to compare your generated trimmed file against the expected output. 

## How It Works

The project is centered on two required table-processing functions.

### `select_columns(my_table, col_indices)`

This function returns a new table containing only the columns listed in `col_indices`.

In the cancer-risk dataset, the code uses:

```python
col_indices = [0, 1, 2, 4, 11]
```

This extracts the fields for:

* state
* county
* FIPS code
* population
* lifetime cancer-risk 

### `sort_by_column(my_table, col_idx)`

This function mutates the input table by sorting its rows in descending order based on the numeric value of a specified column.

In this project, the trimmed table is sorted using:

```python
sort_by_column(trimmed_risk_table, 4)
```

Since column index `4` in the trimmed table corresponds to lifetime cancer-risk, the highest-risk counties appear first in the output. 

## Test Workflow

The provided `test_part2_code()` function performs several tests.

### 1. Load and print a simple example table

The script reads `test_case.csv` and prints its rows to the console. 

### 2. Test column selection

The script runs:

```python
select_columns(test_table, [0, 2])
```

This keeps only the first and third columns from the test table. The expected printed output is included in the source file. 

### 3. Test numeric sorting

The script sorts the small test table by column index `3` in descending order and prints the result. The expected output confirms that the row with the largest numeric value in that column comes first. 

### 4. Process the real cancer-risk dataset

The script:

1. loads `cancer_risk05_v4_county.csv`
2. selects columns `[0, 1, 2, 4, 11]`
3. sorts by trimmed column `4`
4. writes the result to `cancer_risk_trimmed.csv` 

### 5. Compare with the solution file

The script reads `cancer_risk_trimmed_solution.csv` and checks every row and column against the generated trimmed table. If any mismatch is found, it prints the exact row, column, and differing values. 

## Expected Console Output for the Small Test

The source file includes the expected output from `test_part2_code()` for the small example:

```text
['1', '2', '3', '4']
['5', '6', '7', '8']
['-2', '-3', '-4', '-5']

['1', '3']
['5', '7']
['-2', '-4']

['5', '6', '7', '8']
['1', '2', '3', '4']
['-2', '-3', '-4', '-5']
```

This confirms that reading, selecting columns, and sorting are all working correctly on the sample data. 

## Installation

Clone the repository:

```bash
git clone https://github.com/ruben-efstathiou/Coursera-Python-Projects.git
cd Coursera-Python-Projects
```

Make sure Python 3 is installed:

```bash
python3 --version
```

## Usage

Run the script from the project directory:

```bash
python "Practice Project 2 Processing Cancer-Risk Data (Python Data Analysis).py"
```

After running, the script will generate:

```text
cancer_risk_trimmed.csv
```

## Skills Demonstrated

* Reading and writing CSV files
* Representing tables as nested lists
* Selecting subsets of columns from structured data
* Sorting rows by numeric values
* Mutating data in place when appropriate
* Verifying output against a reference solution
* Processing real-world public health data

## What I Learned

* How to manipulate 2D tabular data in Python
* The difference between returning a new table and mutating an existing one
* How to sort string-based numeric data correctly using `float()`
* How to extract only the fields needed from a larger dataset
* How to test processed outputs against an expected solution file

## Limitations

* The table is stored entirely in memory as nested lists
* Numeric values remain strings until converted during sorting
* The script does not add headers, summaries, or analysis beyond trimming and sorting
* Output verification currently reports mismatches but does not print a final success message when files match exactly

## Future Improvements

* Add an explicit success message when the trimmed file matches the solution
* Preserve and validate headers separately from data rows
* Add filtering by state or county
* Add summary statistics for population and cancer-risk
* Export the top N highest-risk counties to a separate file

## License

This project is for educational purposes as part of the Coursera Python coursework.
