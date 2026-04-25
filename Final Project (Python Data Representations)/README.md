# File Differences Finder

A Python program that detects and displays the first difference between two files with precise location and clear formatting.

This project builds a structured pipeline—from comparing individual characters to entire files—culminating in a tool that highlights exactly where two files diverge.

---

## Features

* Finds the first differing character between two strings
* Formats differences for clear human readability
* Detects differences across multiple lines
* Compares entire files line-by-line
* Handles edge cases (different lengths, empty files, identical files)
* Works with real text files for testing

---

## How It Works

The program is built in layers:

### 1. Line Comparison

* Compares two strings character-by-character
* Returns the index of the first difference
* Handles unequal lengths correctly

### 2. Formatted Output

* Displays differences visually using:

  ```
  abcd
  ==^
  abef
  ```

### 3. Multi-line Comparison

* Compares lists of lines
* Identifies both:

  * Line number
  * Character index

### 4. File Processing

* Reads files into clean line lists
* Removes newline characters
* Compares entire files

### 5. Final Output

* Produces a clear, structured result:

  ```
  Line 3:
  abcd
  ==^
  abef
  ```

---

## Project Structure

```id="struct02"
.
├── Final Project (Python Data Representations).py   # Main implementation
├── file1.txt                                       # Test file
├── file2.txt                                       # Test file
├── file3.txt                                       # Test file
├── file4.txt                                       # Test file
├── file5.txt                                       # Test file
├── file6.txt                                       # Test file
├── file7.txt                                       # Test file
├── file8.txt                                       # Test file
├── file9.txt                                       # Empty test file
├── file10.txt                                      # Test file
```

---

## Test Files Explained

The test files are designed to cover a wide range of scenarios:

### Basic comparison (clean vs variation)

*
*

These help verify correct detection of small character differences.

---

### Similar but slightly altered strings

*

Tests subtle differences (useful for indexing accuracy).

---

### Completely different content

*
*

Ensures early detection at index 0.

---

### Large numeric sequences (stress testing)

*
*

Used to validate performance and correctness over long inputs.

---

### Minimal / short input

*
*

Tests behavior with very small inputs.

---

### Edge case: empty file

* `file9.txt` (empty)

Tests behavior when comparing:

* empty vs non-empty
* empty vs empty

---

### Additional mixed case

* `file10.txt`

Provides additional variation for robustness.

---

## Installation

1. Clone the repository:

```id="install02"
git clone https://github.com/ruben-efstathiou/Coursera-Python-Projects
cd file-differences
```

2. Ensure Python 3 is installed:

```id="pyver02"
python3 --version
```

---

## Usage

Run the script:

```id="run02"
python "Final Project (Python Data Representations).py"
```

Test specific files:

```python
print(file_diff_format("file1.txt", "file2.txt"))
```

---

## Example Output

### Case: Difference found

```
Line 0:
engineering classes
====^
science classes
```

### Case: Files are identical

```
No differences
```

---

## Core Functions

### `singleline_diff(line1, line2)`

* Returns index of first differing character
* Returns `-1` if identical

### `singleline_diff_format(line1, line2, idx)`

* Produces visual difference output
* Validates input format

### `multiline_diff(lines1, lines2)`

* Returns `(line_number, index)`
* Handles unequal file lengths

### `get_file_lines(filename)`

* Reads file into list of clean strings
* Removes `\n` and `\r`

### `file_diff_format(filename1, filename2)`

* Final user-facing function
* Combines all logic into readable output

---

## Edge Cases Handled

* Files with different lengths
* Empty files (`file9.txt`)
* Identical files
* Differences at:

  * Beginning
  * Middle
  * End

---

## What I Learned

* Breaking complex problems into reusable functions
* Designing layered logic (line → multiline → file)
* Handling edge cases systematically
* Writing clean and testable Python code
* Working with file I/O and string manipulation

---

## Future Improvements

* Detect all differences (not just the first)
* Side-by-side diff visualization
* CLI interface for real-world usage
* Performance optimization for large files

---

## License

This project is for educational purposes.
