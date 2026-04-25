# Plotting GDP Data on a World Map - Part 2

A Python data visualization project that improves world GDP map coverage by reconciling Pygal country codes with World Bank country codes instead of relying only on country-name matching.

This project extends the previous world-map GDP assignment by replacing name-based country matching with code-based reconciliation. It uses a country-code conversion file to map Pygal’s two-letter country codes to the World Bank’s three-letter codes, then uses that mapping to build cleaner GDP world maps with fewer missing countries. 

## Features

* Reads a country-code conversion CSV file
* Builds a dictionary mapping plot-library country codes to World Bank country codes
* Reconciles plot countries with GDP countries in a case-insensitive way
* Identifies country codes missing from the GDP dataset
* Identifies countries present in GDP data but missing values for a given year
* Converts GDP values to log base 10 for better map coloring
* Renders SVG world maps with Pygal
* Improves map coverage compared with name-based matching from Part 1

## Project Structure

```text
.
├── Project 3 Plotting GDP Data on a World Map - Part 2 (Python Data Visualization).py
├── isp_country_codes.csv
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
├── isp_gdp_world_code_1960.svg
├── isp_gdp_world_code_1980.svg
├── isp_gdp_world_code_2000.svg
└── isp_gdp_world_code_2010.svg
```

## Files Included

### `Project 3 Plotting GDP Data on a World Map - Part 2 (Python Data Visualization).py`

Main implementation file containing:

* `build_country_code_converter(codeinfo)`
* `reconcile_countries_by_code(codeinfo, plot_countries, gdp_countries)`
* `build_map_dict_by_code(gdpinfo, codeinfo, plot_countries, year)`
* `render_world_map(gdpinfo, codeinfo, plot_countries, year, map_file)`
* `test_render_world_map()`

The script imports:

* `csv`
* `math`
* `pygal`

and uses `pygal.maps.world.World()` for map rendering. 

### `isp_country_codes.csv`

Country-code conversion dataset used to translate between:

* plot-library country codes
* World Bank country codes

This file is the key improvement in Part 2, because it makes matching based on codes possible instead of depending on exact country-name agreement.

### `isp_gdp.csv`

The World Bank GDP dataset used throughout the GDP projects. In this project, it is read using the World Bank country code field instead of the country name field when building the GDP lookup table. 

### `table1.csv` to `table7.csv`

These are the same general CSV test files used in the previous GDP projects. They are useful for validating CSV parsing and smaller dictionary-building logic before using the full GDP and code-conversion files.

### `gdptable1.csv` to `gdptable3.csv`

These are the same GDP-specific test files used in the previous GDP projects. They are useful for testing year extraction, missing values, and smaller GDP dictionary workflows.

### `isp_gdp_world_code_1960.svg`

Sample SVG output for the year `1960` using the code-based reconciliation workflow.

### `isp_gdp_world_code_1980.svg`

Sample SVG output for the year `1980` using the code-based reconciliation workflow.

### `isp_gdp_world_code_2000.svg`

Sample SVG output for the year `2000` using the code-based reconciliation workflow.

### `isp_gdp_world_code_2010.svg`

Sample SVG output for the year `2010` using the code-based reconciliation workflow.

## How It Works

This project is organized into four main functions.

## 1. Build a converter between country code systems

### `build_country_code_converter(codeinfo)`

This function reads the country-code conversion CSV and returns a dictionary where:

* keys = plot-library country codes
* values = World Bank country codes

The exact columns used come from the `codeinfo` dictionary, which makes the function adaptable if the source file changes format. 

## 2. Reconcile plot countries with GDP countries by code

### `reconcile_countries_by_code(codeinfo, plot_countries, gdp_countries)`

This function compares:

* `plot_countries`: a dictionary of Pygal country codes
* `gdp_countries`: a dictionary keyed by World Bank country codes

It uses the conversion file to translate plot codes into data codes, then checks whether those translated codes exist in the GDP dataset.

Your implementation handles code matching in a case-insensitive way by using `.casefold()`, while still returning output codes in their original forms from `plot_countries` and `gdp_countries`. That is exactly the right approach here, because CSV files and libraries do not always use the same casing conventions. 

The function returns:

1. a dictionary mapping plot-country codes to matching GDP-country codes
2. a set of plot-country codes that could not be matched

This is the central data-cleaning improvement over the Part 1 project.

## 3. Build a map dictionary for a specific year

### `build_map_dict_by_code(gdpinfo, codeinfo, plot_countries, year)`

This function:

1. reads the GDP CSV into a dictionary keyed by World Bank country code
2. reconciles plot-country codes to GDP-country codes
3. extracts GDP data for the chosen year
4. converts valid GDP values to `log10(GDP)`
5. separates output into:

   * countries with valid GDP data
   * countries missing from the GDP dataset
   * countries found in GDP data but missing values for that year

It returns a tuple containing:

* a dictionary mapping plot-country codes to log-scaled GDP values
* a set of unmatched plot-country codes
* a set of countries with no GDP value for the selected year 

This is very similar in structure to the Part 1 map-building function, but it uses code-based reconciliation instead of name-based reconciliation.

## 4. Render the world map

### `render_world_map(gdpinfo, codeinfo, plot_countries, year, map_file)`

This function uses the result of `build_map_dict_by_code()` to create a Pygal world map.

It plots three groups:

* countries with GDP data
* countries missing from the GDP dataset
* countries with no GDP value for the selected year

It then writes the result to an SVG file and also opens it in the browser. 

## Why Part 2 Is Better Than Part 1

Part 1 reconciled datasets by exact country-name match. That worked reasonably well, but it failed whenever Pygal and the World Bank used slightly different country names.

Part 2 improves this by reconciling using country codes instead:

* Pygal uses two-letter codes
* World Bank GDP data uses three-letter codes
* the converter file maps one system to the other

That means countries like Vietnam no longer depend on exact string agreement such as `"Viet Nam"` versus `"Vietnam"`. This is a more robust and realistic data-integration strategy.

The assignment notes that with correct code-based reconciliation, there should be only about **8 unmatched countries**, which is much better than the name-based approach from the previous project.

## The `gdpinfo` and `codeinfo` Dictionaries

This project uses two metadata dictionaries.

### `gdpinfo`

Describes the GDP CSV file, including:

* file name
* separator
* quote character
* year range
* country-name field
* country-code field

### `codeinfo`

Describes the country-code conversion CSV file, including:

* file name
* separator
* quote character
* plot-code field
* data-code field

This design keeps the code flexible and avoids hardcoding assumptions about the file structure. 

## Example Usage

### Build a country-code converter

```python
converter = build_country_code_converter(codeinfo)
```

### Reconcile plot codes against GDP codes

```python
matched, missing = reconcile_countries_by_code(
    codeinfo,
    pygal.maps.world.COUNTRIES,
    gdp_code_dict
)
```

### Build a GDP world-map dictionary for one year

```python
gdp_map, missing_countries, missing_year_data = build_map_dict_by_code(
    gdpinfo,
    codeinfo,
    pygal.maps.world.COUNTRIES,
    "2010"
)
```

### Render a world map

```python
render_world_map(
    gdpinfo,
    codeinfo,
    pygal.maps.world.COUNTRIES,
    "2010",
    "isp_gdp_world_code_2010.svg"
)
```

Your built-in test function generates maps for 1960, 1980, 2000, and 2010. 

## Libraries Used

* `csv`
* `math`
* `pygal`

Pygal is used for world map rendering, and `math.log(..., 10)` is used to scale GDP values for visualization. 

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

## Usage

Run the script from the project directory:

```bash
python "Project 3 Plotting GDP Data on a World Map - Part 2 (Python Data Visualization).py"
```

To generate the sample outputs, uncomment:

```python
test_render_world_map()
```

at the bottom of the file.

## Expected Output

When `test_render_world_map()` is enabled, the script generates:

* `isp_gdp_world_code_1960.svg`
* `isp_gdp_world_code_1980.svg`
* `isp_gdp_world_code_2000.svg`
* `isp_gdp_world_code_2010.svg`

These maps should show fewer missing countries than the Part 1 name-based version, because the country-code reconciliation is more robust. The related name-based project also includes sample outputs such as `isp_gdp_world_name_2010.svg` for comparison.

## Suggested Testing Workflow

A sensible order is:

1. reuse `table1.csv` to `table7.csv` for small CSV parsing tests
2. reuse `gdptable1.csv` to `gdptable3.csv` for GDP-specific tests
3. test `build_country_code_converter()` with the code-conversion file
4. test `reconcile_countries_by_code()` with small hand-built dictionaries
5. test `build_map_dict_by_code()` for one year
6. render the final map only after the reconciliation logic is correct

That keeps debugging focused on data logic first, which matters far more than the final chart rendering.

## Skills Demonstrated

* Reconciling two datasets through an intermediate conversion table
* Case-insensitive matching while preserving original output formats
* Building data pipelines from multiple CSV sources
* Using dictionaries and sets for efficient data integration
* Transforming GDP values for visualization
* Improving map coverage through better reconciliation logic
* Rendering SVG world maps with Pygal
* Structuring visualization code around reusable helper functions

## What I Learned

* Why code-based reconciliation is often more reliable than name-based reconciliation
* How to use a conversion table to bridge two incompatible coding systems
* Why case-insensitive matching matters in real datasets
* How to separate unmatched-country cases from missing-year-data cases
* How to improve a visualization pipeline by improving the upstream data-cleaning step

## Limitations

* Some countries still remain unmatched even after code-based reconciliation
* The script depends on the correctness of the external conversion file

## Future Improvements

* Cache the GDP and conversion tables so files are not reread unnecessarily
* Add explicit tests for the remaining unmatched-country set
* Compare output coverage directly against Part 1
* Add a manual patch layer for the last few unmatched countries if needed
* Refactor repeated dictionary-building logic into shared helper functions

## License

This project is for educational purposes as part of the Coursera Python coursework.
