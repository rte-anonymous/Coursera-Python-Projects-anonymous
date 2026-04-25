# Reconciling Cancer-Risk Data with the USA Map

A Python data-processing project that merges county-level cancer-risk data with geographic county center coordinates using FIPS codes, and analyzes discrepancies between the two datasets.

This project connects two previously built datasets:

* cancer-risk data (from CSV processing work)
* county center coordinates (from SVG parsing)

The result is a unified dataset that links statistical values to spatial positions, enabling geographic visualization in the next stage of the pipeline. 

## Features

* Reads CSV files into nested lists
* Converts tabular data into dictionaries for fast lookup
* Merges two datasets using shared FIPS codes
* Outputs a joined CSV file combining statistical and spatial data
* Detects and reports mismatched FIPS codes between datasets
* Explains real-world causes of data inconsistencies

## Project Structure

```text
.
├── Practice Project 3 Join County Data CSVs (Python Data Visualization).py
├── cancer_risk_trimmed_solution.csv
├── USA_Counties_with_FIPS_and_centers.csv
└── cancer_risk_joined.csv
```

## Files Included

### `Practice Project 3 Join County Data CSVs (Python Data Visualization).py`

Main implementation file. It includes:

* CSV read/write utilities
* dictionary construction for efficient joins
* merging logic based on FIPS codes
* anomaly detection for unmatched entries
* explanation of discrepancies in comments

The script runs:

```python
merge_csv_files(
    "cancer_risk_trimmed_solution.csv",
    "USA_Counties_with_FIPS_and_centers.csv",
    "cancer_risk_joined.csv"
)
```

to generate the final dataset. 

### `cancer_risk_trimmed_solution.csv`

Input dataset containing:

* State
* County name
* FIPS code
* Population
* Cancer risk

This dataset contains **3276 rows**, including non-standard regions such as territories and aggregated entries.

### `USA_Counties_with_FIPS_and_centers.csv`

Input dataset containing:

* FIPS code
* x-coordinate (map position)
* y-coordinate (map position)

This dataset contains **3143 rows**, representing counties in the SVG map.

### `cancer_risk_joined.csv`

Output dataset produced by the script. Each row contains:

1. State
2. County name
3. FIPS code
4. Population
5. Cancer risk
6. x-coordinate
7. y-coordinate

The final merged dataset contains **3140 rows**. 

## How It Works

The project is divided into three main parts.

## Part 1: Build a dictionary for efficient lookup

### `make_dict(table, key_col)`

This function converts a table (list of lists) into a dictionary:

* keys = values in column `key_col`
* values = the rest of the row (excluding the key)

Example:

```python
[['A', 1], ['B', 2]]
→ {'A': [1], 'B': [2]}
```

This enables **constant-time lookup** when checking if a FIPS code exists in the second dataset.

This is a critical optimization: instead of scanning a list (O(n)), dictionary lookup runs in O(1) average time due to hash tables. 

## Part 2: Merge the datasets

### `merge_csv_files(cancer_csv_file, center_csv_file, joined_csv_file)`

This function:

1. reads both CSV files into tables
2. builds a dictionary for county centers using FIPS as the key
3. iterates through the cancer-risk table
4. checks whether each FIPS code exists in the center dataset
5. merges matching rows into a combined table
6. writes the result to a new CSV file

Core logic:

```python
if FIPS in center_FIPS_dict:
    joined_table.append(row + center_FIPS_dict[FIPS])
```

This is effectively a **hash-based join**, similar to how databases perform efficient joins. 

## Part 3: Detect anomalies in FIPS codes

Your implementation explicitly checks for mismatches:

### Cancer-risk FIPS not in map:

```python
print(FIPS, "FIPS code not in USA map")
```

### Map FIPS not in cancer-risk data:

```python
if FIPS not in cancer_FIPS_list:
    print(FIPS, "FIPS code not in cancer risk data")
```

This is an important real-world practice: validating assumptions about data rather than blindly trusting it. 

## Data Discrepancy Analysis

Your code correctly identifies and explains why the datasets do not fully align:

### Cancer-risk dataset contains extra entries:

* Puerto Rico
* Virgin Islands
* statewide aggregates
* nationwide aggregates
* Clifton Forge, VA (FIPS 51560)

### Map dataset contains entries missing from cancer data:

* boundary artifacts like "State_Line"
* Broomfield County, CO (FIPS 08014)

### Root cause:

* The cancer dataset uses **pre-2001 FIPS definitions**
* The map dataset reflects **post-2001 changes**

Examples:

* Clifton Forge merged into another county before 2001
* Broomfield County was created in 2001

This explains why:

```text
Cancer dataset: 3276 rows  
Map dataset: 3143 rows  
Joined dataset: 3140 rows
```

The mismatch is due to **historical changes in county definitions**, not a bug in your code. 

## Example Output Row

```text
Texas,Harris,48201,4092459,0.000123,302.1,280.5
```

This row now links:

* statistical data (population, cancer risk)
* geographic position (x, y)

This is exactly what you need for plotting in the next project.

## Libraries Used

* `csv` (standard library)

No external dependencies are required.

## Installation

Clone the repository:

```bash
git clone https://github.com/ruben-efstathiou/Coursera-Python-Projects.git
cd Coursera-Python-Projects
```

Ensure Python 3 is installed:

```bash
python3 --version
```

## Usage

Run the script:

```bash
python "Practice Project 3 Join County Data CSVs (Python Data Visualization).py"
```

The script will:

* print missing FIPS codes from both datasets
* generate `cancer_risk_joined.csv`
* print the final joined table length

## Expected Behavior

* Outputs warnings for unmatched FIPS codes
* Writes a CSV file with ~3140 rows
* Confirms successful join via console output

## Why This Project Matters

This is the **data integration step** in the pipeline:

* Project 1 → draw map
* Project 2 → extract coordinates
* Project 3 → join data
* Project 4 → visualize data

Without this step, statistical data and geographic positions remain disconnected.

This project demonstrates how real-world datasets often **do not align perfectly**, and how to handle that correctly.

## Skills Demonstrated

* Data merging (join operations)
* Dictionary-based optimization (hash tables)
* CSV file processing
* Data validation and anomaly detection
* Debugging mismatched datasets
* Understanding real-world data inconsistencies
* Building reusable data pipelines

## What I Learned

* Why dictionary lookups are critical for performance
* How to implement joins outside of a database
* How to detect and investigate data inconsistencies
* How historical data changes affect datasets
* Why validating output is as important as writing code

## Limitations

* Assumes FIPS codes are unique within each dataset
* Does not resolve mismatches automatically (only reports them)
* Depends on consistent CSV formatting
* Uses simple list-based tables rather than more advanced structures (e.g., pandas)

## Future Improvements

* Automatically reconcile mismatched FIPS codes where possible
* Add logging instead of print-based warnings
* Validate CSV schema before processing
* Add unit tests for merge correctness
* Extend pipeline to visualize joined data directly

## License

This project is for educational purposes as part of the Coursera Python coursework.
