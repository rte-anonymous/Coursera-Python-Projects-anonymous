# Reading and Writing CSV Files

A Python project for reading CSV data into dictionaries and writing dictionary-based tables back to CSV files.

This project uses Python’s built-in `csv` module to parse CSV files with configurable separators and quote characters. It supports four common table operations:

* reading field names from a CSV header
* reading a CSV file as a list of dictionaries
* reading a CSV file as a dictionary of dictionaries
* writing a list of dictionaries back to a CSV file

The implementation is built around `csv.DictReader` and `csv.DictWriter`, which makes the code cleaner and more expressive than index-based CSV handling. 

## Features

* Reads CSV header fields directly from a file
* Loads CSV data as a list of dictionaries
* Loads CSV data as a nested dictionary keyed by a chosen column
* Writes dictionary-based tables back to CSV
* Supports custom separator characters
* Supports custom quote characters
* Quotes non-numeric fields when writing output

## Project Structure

```text
.
├── Project 1 Reading:Writing CSVs (Python Data Analysis).py
├── table1.csv
├── table2.csv
├── table3.csv
├── table4.csv
├── table5.csv
├── table6.csv
└── table7.csv
```

## Files Included

### `Project 1 Reading:Writing CSVs (Python Data Analysis).py`

Main implementation file containing four core functions:

* `read_csv_fieldnames(filename, separator, quote)`
* `read_csv_as_list_dict(filename, separator, quote)`
* `read_csv_as_nested_dict(filename, keyfield, separator, quote)`
* `write_csv_from_list_dict(filename, table, fieldnames, separator, quote)`

The script imports Python’s built-in `csv` module and uses `DictReader` for parsing and `DictWriter` for output. 

### `table1.csv` to `table7.csv`

These are the project’s CSV test files. They are included to test the functions against multiple CSV inputs and likely represent different table layouts, separators, quoting situations, or key-field scenarios used during grading and manual validation. I can confirm from your note that `table1.csv` through `table7.csv` are test files, but I could not reliably inspect each file’s full contents from the accessible snippets in this conversation, so this README includes them conservatively as test assets rather than overstating what each one contains.

## How It Works

### `read_csv_fieldnames(filename, separator, quote)`

This function opens a CSV file and returns the header row as a list of field names. It uses `csv.DictReader`, which automatically reads the first row as column headers. The returned value is `csv_reader.fieldnames`. 

### `read_csv_as_list_dict(filename, separator, quote)`

This function reads the CSV file into a list of dictionaries. Each dictionary represents one row, and each key is a field name from the header row. This is useful when row order matters and you want to iterate through the table sequentially. 

### `read_csv_as_nested_dict(filename, keyfield, separator, quote)`

This function reads the CSV file into a dictionary of dictionaries. The outer dictionary is keyed by the value in the chosen `keyfield`, and each value is the full row dictionary. If the same key appears more than once, the last row with that key replaces earlier ones because the code assigns directly to `csv_table[row[keyfield]]`. 

### `write_csv_from_list_dict(filename, table, fieldnames, separator, quote)`

This function writes a list of dictionaries to a CSV file in the order specified by `fieldnames`. It uses `csv.DictWriter`, writes the header row first, and sets `quoting=csv.QUOTE_NONNUMERIC`, which means non-numeric fields are quoted in the output file. 

## CSV Behavior Used in This Project

Your implementation explicitly configures the CSV reader and writer with:

* a caller-provided field separator
* a caller-provided quote character
* UTF-8 encoding
* newline-safe file handling
* minimal quoting for reading
* non-numeric quoting for writing

That makes the code flexible enough to handle more than one CSV style instead of assuming comma-plus-double-quote only. 

## Example Usage

```python
fieldnames = read_csv_fieldnames("table1.csv", ",", '"')

table_as_list = read_csv_as_list_dict("table1.csv", ",", '"')

table_as_nested = read_csv_as_nested_dict("table1.csv", "Name", ",", '"')

write_csv_from_list_dict("output.csv", table_as_list, fieldnames, ",", '"')
```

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

Run the Python file directly or import its functions into another script:

```bash
python "Project 1 Reading:Writing CSVs (Python Data Analysis).py"
```

Since this file mainly defines reusable functions, it is especially well-suited for testing interactively or calling from a separate test script using the provided `table1.csv` to `table7.csv` files.

## Suggested Testing Workflow

A sensible way to test this project is:

1. Read the header from one of the test files.
2. Load the same file as a list of dictionaries.
3. Load it again as a nested dictionary using a field that should be unique.
4. Write the list-of-dicts back out to a new CSV file.
5. Re-read the new file and compare the results.

Using `table1.csv` through `table7.csv` gives you multiple test cases rather than relying on only one sample file.

## Skills Demonstrated

* File I/O in Python
* Structured CSV parsing
* Using dictionaries to model rows of tabular data
* Using nested dictionaries for keyed lookup
* Writing CSV files with controlled field order
* Handling configurable separators and quote characters
* Working with Python’s `csv` module idiomatically

## What I Learned

* How `DictReader` automatically maps headers to row values
* How `DictWriter` preserves field order through an explicit `fieldnames` list
* Why dictionary-based CSV representations are often easier to work with than raw index-based lists
* How repeated keys behave when building nested dictionaries
* How quoting rules affect the correctness and portability of written CSV files

## Limitations

* The script does not include a built-in test harness in the uploaded file
* Repeated values in the chosen `keyfield` overwrite earlier rows in the nested-dictionary representation
* Correct behavior depends on passing the right separator and quote character for a given CSV file
* The README includes `table1.csv` to `table7.csv` as test files, but does not describe each individual file’s exact contents because those details were not fully accessible from the uploaded snippets

## Future Improvements

* Add a dedicated automated test script for `table1.csv` through `table7.csv`
* Validate whether a chosen `keyfield` is unique before building a nested dictionary
* Add round-trip tests that compare input and rewritten CSV data
* Add error handling for missing files or invalid key fields
* Add support for alternate encodings when needed

## License

This project is for educational purposes as part of the Coursera Python coursework.
