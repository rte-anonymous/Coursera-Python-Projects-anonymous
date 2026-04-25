# Plotting GDP Data on a World Map - Part 1

A Python data visualization project that reads World Bank GDP data, reconciles country names with Pygal’s country codes, and renders yearly GDP values on a world map.

This project extends the previous GDP line-plot work by moving from XY charts to geographic visualization. It reads GDP data from a CSV file, matches World Bank country names to the country names used by Pygal, transforms GDP values into logarithmic scale for better visual distribution, and plots the results on a world map as an SVG image. 

## Features

* Reconciles Pygal country codes with World Bank country names
* Identifies countries missing from the GDP dataset
* Identifies countries that exist in the GDP dataset but have no GDP value for a given year
* Converts GDP values to log base 10 for better color scaling
* Builds Pygal-ready dictionaries for world map plotting
* Renders SVG world maps for selected years
* Separates mapped countries into:

  * countries with GDP data
  * countries missing from GDP data entirely
  * countries with no GDP data for the requested year

## Project Structure

```text
.
├── Project 2 Plotting GDP Data on a World Map - Part 1 (Python Data Visualization).py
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
├── isp_gdp_world_name_1960.svg
├── isp_gdp_world_name_1980.svg
├── isp_gdp_world_name_2000.svg
└── isp_gdp_world_name_2010.svg
```

## Files Included

### `Project 2 Plotting GDP Data on a World Map - Part 1 (Python Data Visualization).py`

Main implementation file containing:

* `reconcile_countries_by_name(plot_countries, gdp_countries)`
* `build_map_dict_by_name(gdpinfo, plot_countries, year)`
* `render_world_map(gdpinfo, plot_countries, year, map_file)`
* `test_render_world_map()`

The script imports:

* `csv`
* `math`
* `pygal`

and uses `pygal.maps.world.World()` to generate the final map visualizations. 

### `isp_gdp.csv`

The main World Bank GDP dataset used by the project. It contains country GDP values by year and is read using the metadata in the `gdpinfo` dictionary. 

### `table1.csv` to `table7.csv`

These are general CSV test files, reused from the previous GDP project for smaller-scale testing of dictionary loading and CSV behavior.

### `gdptable1.csv` to `gdptable3.csv`

These are GDP-specific test files, also reused from the previous project. They are useful for validating:

* country lookup behavior
* missing GDP handling
* year-specific GDP extraction
* smaller reconciliation tests

### `isp_gdp_world_name_1960.svg`

Sample SVG output for the year `1960`.

### `isp_gdp_world_name_1980.svg`

Sample SVG output for the year `1980`.

### `isp_gdp_world_name_2000.svg`

Sample SVG output for the year `2000`.

### `isp_gdp_world_name_2010.svg`

Sample SVG output for the year `2010`.

These match the built-in test cases in `test_render_world_map()`. 

## How It Works

This project is organized into three core functions.

## 1. Reconcile country names between Pygal and GDP data

### `reconcile_countries_by_name(plot_countries, gdp_countries)`

This function compares:

* `plot_countries`: a dictionary mapping Pygal country codes to country names
* `gdp_countries`: a dictionary whose keys are the country names used in the GDP file

It returns:

1. a dictionary mapping Pygal country codes to country names that match in both datasets
2. a set of Pygal country codes that do not appear in the GDP data

This is the first critical cleaning step, because the map library and the GDP dataset do not use perfectly aligned naming conventions. 

## 2. Build a GDP map dictionary for a given year

### `build_map_dict_by_name(gdpinfo, plot_countries, year)`

This is the main data-processing function.

It:

1. reads the GDP CSV into a nested dictionary keyed by country name
2. checks which Pygal countries can be matched by name
3. extracts GDP data for the requested year
4. applies log base 10 scaling to available GDP values
5. separates countries into three groups:

   * countries with valid GDP data
   * countries not found in the GDP file
   * countries found in the GDP file but missing GDP for that year

It returns a tuple containing:

* a dictionary mapping country codes to `log10(GDP)`
* a set of unmatched country codes
* a set of country codes missing GDP for the chosen year

Your implementation uses:

```python
math.log(float(table[value][year]), 10)
```

for the GDP transformation. This logarithmic scaling is important because raw GDP values vary over many orders of magnitude, and direct coloring would produce poor visual contrast. 

## 3. Render the world GDP map

### `render_world_map(gdpinfo, plot_countries, year, map_file)`

This function uses the output of `build_map_dict_by_name()` to create a Pygal world map.

It creates a:

```python
pygal.maps.world.World()
```

object and adds three layers:

* countries with GDP data
* countries with no country-name match in the GDP file
* countries that exist in the GDP data but have no GDP value for that year

It then writes the result to an SVG file and also opens it in the browser. 

## The `gdpinfo` Dictionary

Like the previous GDP project, this one uses a metadata dictionary rather than hardcoded assumptions. Your test function defines:

* `gdpfile`
* `separator`
* `quote`
* `min_year`
* `max_year`
* `country_name`
* `country_code`

This keeps the code flexible and makes it easier to adapt to future CSV variants. 

## Country Reconciliation Logic

This project’s main challenge is not plotting itself, but **unifying two datasets that use different naming systems**.

Pygal’s world map works with country codes and its own country names.
The GDP file is keyed by World Bank country names.

Your code handles this by comparing names directly first. That works for many countries, but not all. The assignment notes that there should be about **30 unmatched Pygal countries** when doing this simple name-based reconciliation. That mismatch is the whole reason Part 2 of the assignment exists later: it improves the mapping further. Your current implementation correctly captures the unmatched country codes in a set for inspection. 

## Example Usage

### Build a GDP map dictionary for one year

```python
gdp_map, missing_countries, missing_year_data = build_map_dict_by_name(
    gdpinfo,
    pygal.maps.world.COUNTRIES,
    "2010"
)
```

### Render a world map for one year

```python
render_world_map(
    gdpinfo,
    pygal.maps.world.COUNTRIES,
    "2010",
    "isp_gdp_world_name_2010.svg"
)
```

### Run all sample map outputs

```python
test_render_world_map()
```

This generates maps for:

* 1960
* 1980
* 2000
* 2010 

## Libraries Used

* `csv`
* `math`
* `pygal`

Pygal is the visualization library used to create SVG world maps. The project also uses:

* `pygal.maps.world.World()`
* `pygal.maps.world.COUNTRIES`

to access the world map chart type and Pygal’s country-code dictionary. 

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

Depending on your local environment, browser rendering may also require additional packages.

## Usage

Run the script from the project directory:

```bash
python "Project 2 Plotting GDP Data on a World Map - Part 1 (Python Data Visualization).py"
```

To generate the provided sample outputs, uncomment:

```python
test_render_world_map()
```

at the bottom of the file.

## Expected Output

When `test_render_world_map()` is enabled, the script generates these SVG files:

* `isp_gdp_world_name_1960.svg`
* `isp_gdp_world_name_1980.svg`
* `isp_gdp_world_name_2000.svg`
* `isp_gdp_world_name_2010.svg`

Each map uses three visual categories:

* countries with GDP data
* countries missing entirely from GDP data
* countries with no GDP data for that specific year 

## Suggested Testing Workflow

A sensible way to test this project is:

1. reuse `table1.csv` to `table7.csv` for smaller CSV parsing checks
2. reuse `gdptable1.csv` to `gdptable3.csv` for GDP-specific edge cases
3. test `reconcile_countries_by_name()` with small hand-built dictionaries
4. test `build_map_dict_by_name()` for a single year
5. render the final world maps only after the data logic is correct

That is the right order because the plotting function depends on the earlier reconciliation logic being correct.

## Skills Demonstrated

* Reconciling mismatched datasets by shared labels
* Handling incomplete real-world data
* Using dictionaries and sets for structured data cleaning
* Mapping tabular economic data into plot-ready geographic values
* Applying logarithmic scaling for visualization
* Rendering SVG world maps with Pygal
* Structuring code so data processing and rendering are separated cleanly

## What I Learned

* How to reconcile two data sources that use different naming conventions
* Why missing-country and missing-year cases should be tracked separately
* How logarithmic scaling improves map coloring for highly skewed values
* How to use Pygal’s world map tools effectively
* Why data cleaning is often the hardest part of a visualization project

## Limitations

* This version reconciles countries only by exact name match
* Some valid countries remain unmatched because Pygal and World Bank naming conventions differ
* The rendering function recomputes the map data multiple times indirectly through repeated helper calls in the current design

## Future Improvements

* Add a manual name-translation layer for mismatched country names
* Cache the GDP table instead of rereading it repeatedly
* Refactor `render_world_map()` to avoid repeated calls to `build_map_dict_by_name()`
* Add explicit tests for the unmatched-country set
* Improve legends and labels for the final map output
* Extend the project to use country codes directly instead of relying only on name matching

## License

This project is for educational purposes as part of the Coursera Python coursework.
