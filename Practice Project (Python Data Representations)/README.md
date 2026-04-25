# CodeSkulptor Docs Python 2 → Python 3 Converter

A Python script that automatically updates legacy CodeSkulptor HTML documentation by converting Python 2 `print` statements into Python 3 `print()` function calls.

This project processes real documentation files (10,000+ lines of HTML) and safely updates only code examples inside `<pre>` blocks, preserving all surrounding content.

---

## Features

* Converts Python 2 `print` statements to Python 3 syntax
* Preserves indentation and formatting
* Handles inline comments correctly
* Processes entire HTML files automatically
* Targets only `<pre>` code blocks (avoids breaking HTML)
* Includes file comparison tool for validation

---

## How It Works

The script operates in three levels:

1. **Line Level**

   * Detects `print` statements
   * Wraps arguments in parentheses
   * Preserves indentation and comments

2. **Block Level**

   * Processes `<pre>...</pre>` sections line by line

3. **File Level**

   * Scans full HTML documents
   * Updates only code blocks
   * Writes a new updated file

This structured approach ensures accuracy and avoids modifying non-code content.

---

## Project Structure

```
.
├── Practice Project (Python Data Representations).py   # Main script
├── examples3_file_diff.py                              # File comparison tool
├── docs.html                                           # Input HTML (full documentation)
├── table.html                                          # Input HTML (smaller test case)
├── docs_updated_solution.html                          # Expected output (reference)
├── table_updated_solution.html                         # Expected output (reference)
```

---

## Installation

1. Clone the repository:

```
git clone https://github.com/ruben-efstathiou/Coursera-Python-Projects
cd codeskulptor-docs-converter
```

2. Make sure you have Python 3 installed:

```
python3 --version
```

---

## ▶Usage

Run the main script:

```
python "Practice Project (Python Data Representations).py"
```

This will:

* Read:

  * `docs.html`
  * `table.html`
* Generate:

  * `docs_updated.html`
  * `table_updated.html`

---

## Testing & Validation

The project includes a built-in file comparison tool:

*  compares your generated output with the provided solution files.

After running the script, you should see:

```
table_updated.html and table_updated_solution.html are the same
docs_updated.html and docs_updated_solution.html are the same
```

If there are differences, the tool prints the exact location and surrounding text for debugging.

---

## Example Transformation

### Input (Python 2)

```
print 1 + 1
print 2, 3, 4 # binary: 000
```

### Output (Python 3)

```
print(1 + 1)
print(2, 3, 4) # binary: 000
```

---

## Input Files

*  – Full CodeSkulptor documentation (large HTML file)
* `table.html` – Smaller test file for quicker validation

These files contain code examples wrapped in `<pre class='cm'>` blocks, which the script specifically targets.

---

## Core Functions

### `update_line(line)`

* Converts a single line of Python 2 code
* Preserves indentation and comments

### `update_pre_block(pre_block)`

* Processes multi-line `<pre>` blocks
* Applies `update_line()` to each line

### `update_file(input_file_name, output_file_name)`

* Reads full HTML file
* Updates all `<pre>` blocks
* Writes updated output file

---

## Limitations

* Some complex edge cases (e.g., unusual inline comments) may require manual fixes
* Assumes code examples are contained within `<pre class='cm'>` blocks
* Does not fully parse Python syntax (string-based approach)

---

## What I Learned

* Parsing structured text (HTML) safely
* Designing modular functions for scalable processing
* Handling edge cases in string manipulation
* Working with file I/O in Python
* Building validation tools for correctness

---

## Future Improvements

* Use regex or AST parsing for more robust detection
* Handle edge cases more comprehensively
* Add CLI arguments for flexible file input/output
* Extend support to other Python 2 → 3 syntax changes

---

## License

This project is for educational purposes.
