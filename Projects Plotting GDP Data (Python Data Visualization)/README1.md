# Creating Line Plots of GDP Data

A Python data visualization project that reads World Bank GDP data from CSV files and generates SVG line plots for selected countries using Pygal.

This project reads GDP data by country, converts yearly values into XY plot points, builds plot-ready datasets for one or more countries, and renders the result as SVG line charts. It uses Python dictionaries for CSV processing and Pygal for visualization, making it a clean introduction to structured data pipelines and plotting with a third-party library. 

## Features

* Reads GDP CSV data into a nested dictionary keyed by country name
* Converts country GDP data into XY plot values
* Builds a dictionary mapping countries to plot-ready GDP series
* Handles missing GDP years by omitting empty entries
* Returns empty series for countries not found in the dataset
* Renders SVG XY plots with Pygal
* Supports plotting zero, one, or multiple countries

## Project Structure

```text
.
├── Project 1 Creating Line Plots of GDP Data (Python Data Visualization).py
├── isp_gdp.csv
├── table1.csv
├── table2.csv
├── table3.csv
├── table4.csv
├── table5.csv
├── table6.csv
├── table7.csv
├── gdptable1.csv
├── gdptable2.csv
├── gdptable3.csv
├── isp_gdp_xy_none.svg
├── isp_gdp_xy_china.svg
└── isp_gdp_xy_uk+usa.svg
```

## Files Included

### `Project 1 Creating Line Plots of GDP Data (Python Data Visualization).py`

Main implementation file containing:

* `read_csv_as_nested_dict(filename, keyfield, separator, quote)`
* `build_plot_values(gdpinfo, gdpdata)`
* `build_plot_dict(gdpinfo, country_list)`
* `render_xy_plot(gdpinfo, country_list, plot_file)`
* `test_render_xy_plot()`

The script uses Python’s built-in `csv` module and the `pygal` visualization library. 

### `isp_gdp.csv`

Primary World Bank GDP dataset used by the project. It contains:

* country name
* country code
* yearly GDP values from 1960 to 2015

The `gdpinfo` dictionary in the code is designed around this file format. 

### `table1.csv` to `table7.csv`

These are test CSV files for targeted function testing. They are useful for validating CSV parsing behavior and smaller dictionary-based operations before running the full GDP dataset.

### `gdptable1.csv` to `gdptable3.csv`

These are GDP-specific test files for smaller, more focused tests of GDP data processing. They are especially useful for checking:

* missing values
* year filtering
* plot value creation
* country lookup behavior

### `isp_gdp_xy_none.svg`

Sample output generated when plotting with an empty country list.

### `isp_gdp_xy_china.svg`

Sample output generated for:

```python
["China"]
```

### `isp_gdp_xy_uk+usa.svg`

Sample output generated for:

```python
["United Kingdom", "United States"]
```

These output files match the built-in demonstration cases in `test_render_xy_plot()`. 

## How It Works

The project is organized into four main functions.

## 1. Read the GDP CSV as a nested dictionary

### `read_csv_as_nested_dict(filename, keyfield, separator, quote)`

This function reads a CSV file using `csv.DictReader` and returns a dictionary of dictionaries.

* outer key = value from the selected `keyfield`
* outer value = the full row as a dictionary

In this project, the CSV is keyed by country name, so the resulting structure allows direct lookup like:

```python
gdpdata["China"]
```

to retrieve the full GDP row for China. 

## 2. Convert a country’s GDP data into XY plot values

### `build_plot_values(gdpinfo, gdpdata)`

This function takes one country’s GDP row and builds a list of tuples of the form:

```python
(year, gdp)
```

where:

* `year` is an integer
* `gdp` is a float

Your implementation filters out:

* empty GDP values
* non-year keys
* years outside the `min_year` to `max_year` range

That means missing GDP entries are simply omitted from the plot rather than causing bad data points. 

## 3. Build a dictionary of countries to plot values

### `build_plot_dict(gdpinfo, country_list)`

This function creates a dictionary where:

* keys = requested country names
* values = XY plot lists for those countries

It first reads the full GDP CSV into a nested dictionary, then builds plot values for each requested country. If a country is not present in the dataset, it still appears in the returned dictionary, but maps to an empty list. That is exactly the behavior required by the assignment. 

## 4. Render the XY plot as SVG

### `render_xy_plot(gdpinfo, country_list, plot_file)`

This function uses Pygal to generate the final SVG line plot.

Your implementation:

1. creates a `pygal.XY` chart
2. sets the chart title
3. sets axis labels
4. builds the plot dictionary
5. adds each requested country as a data series
6. renders the chart to an SVG file
7. also opens the result in the browser

The chart is initialized with:

```python
pygal.XY(height=400)
```

and saved using:

```python
xyplot.render_to_file(plot_file)
```

Your version also calls:

```python
xyplot.render_in_browser()
```

which is useful for local testing, though that part is typically not needed for automated grading. 

## The `gdpinfo` Dictionary

The project uses a metadata dictionary so the CSV format is not hardcoded throughout the program. Your test function defines:

* `gdpfile`
* `separator`
* `quote`
* `min_year`
* `max_year`
* `country_name`
* `country_code`

This design makes the code more flexible and easier to adapt if the file format changes later. 

## Example Usage

### Plot no countries

```python
render_xy_plot(gdpinfo, [], "isp_gdp_xy_none.svg")
```

### Plot one country

```python
render_xy_plot(gdpinfo, ["China"], "isp_gdp_xy_china.svg")
```

### Plot two countries

```python
render_xy_plot(
    gdpinfo,
    ["United Kingdom", "United States"],
    "isp_gdp_xy_uk+usa.svg"
)
```

These are exactly the three sample cases included in your `test_render_xy_plot()` function. 

## Libraries Used

* `csv`
* `pygal`

`csv` is part of Python’s standard library.
`pygal` is the external visualization library used to render the GDP line plots as SVG images. 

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

Install Pygal if needed:

```bash
pip install pygal
```

Some browser-rendering features may also require `lxml`, depending on your environment.

## Usage

Run the script from the project directory:

```bash
python "Project 1 Creating Line Plots of GDP Data (Python Data Visualization).py"
```

To generate the sample output files, uncomment:

```python
test_render_xy_plot()
```

at the bottom of the script.

## Expected Output

When `test_render_xy_plot()` is enabled, the script generates these SVG plots:

* `isp_gdp_xy_none.svg`
* `isp_gdp_xy_china.svg`
* `isp_gdp_xy_uk+usa.svg`

These correspond to:

* no country selected
* China only
* United Kingdom and United States

respectively. 

## Suggested Testing Workflow

A sensible progression is:

1. test `read_csv_as_nested_dict()` using `table1.csv` to `table7.csv`
2. test `build_plot_values()` using `gdptable1.csv` to `gdptable3.csv`
3. test `build_plot_dict()` with a short country list
4. generate SVG output using the full `isp_gdp.csv` file

That keeps debugging focused and prevents confusion from jumping straight to the full World Bank dataset.

## Skills Demonstrated

* Reading CSV files into nested dictionaries
* Converting raw tabular data into plot-ready XY series
* Handling missing time-series values correctly
* Building reusable dictionary-based data pipelines
* Using metadata dictionaries instead of hardcoded file assumptions
* Creating SVG visualizations with Pygal
* Generating multi-series line charts from real economic data

## What I Learned

* How to use `csv.DictReader` to structure tabular data cleanly
* How to transform yearly CSV fields into XY plotting data
* Why missing values should be omitted instead of forced into plots
* How to build plotting workflows from reusable helper functions
* How Pygal can generate clean SVG charts directly from Python data structures

## Limitations

* The current implementation iterates through all keys in a GDP row and then filters valid year fields, rather than strictly iterating through the year range from the start
* The plot title is fixed to the 1960–2015 dataset used here
* `render_in_browser()` is convenient for local testing but not necessary in every environment

## Future Improvements

* Sort plot values explicitly by year before rendering
* Add custom plot styling for readability
* Format the y-axis to display GDP values more cleanly
* Allow plot titles to adapt automatically to the selected countries
* Add unit tests for empty-country and missing-country cases
* Export multiple charts automatically from a configuration list

## License

This project is for educational purposes as part of the Coursera Python coursework.
