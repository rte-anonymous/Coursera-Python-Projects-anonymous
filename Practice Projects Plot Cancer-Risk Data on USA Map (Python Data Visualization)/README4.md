# Visualizing Cancer-Risk Data on the USA Map

A Python data visualization project that overlays county-level cancer-risk data on a map of the United States using `matplotlib`.

This project brings together the outputs of the previous practice projects into one final visualization pipeline. It reads a joined CSV file containing county names, FIPS codes, population, cancer risk, and county center coordinates, then plots those counties as colored scatter points on a county-level USA map. Point size reflects county population, and point color reflects cancer risk. 

## Features

* Loads a county-level PNG map of the USA
* Reads joined county cancer-risk data from CSV
* Plots county centers as scatter points
* Scales scatter point area by county population
* Maps cancer-risk values to colors using a `matplotlib` colormap
* Rescales county coordinates automatically for different map resolutions
* Supports plotting only the top `n` counties or all counties

## Project Structure

```text
.
├── Practice Project 4 Plot Cancer-Risk Data on USA Map (Python Data Visualization).py
├── cancer_risk_joined.csv
├── USA_Counties_555x352.png
└── USA_Counties_1000x634.png
```

## Files Included

### `Practice Project 4 Plot Cancer-Risk Data on USA Map (Python Data Visualization).py`

Main implementation file. It imports:

* `math`
* `csv`
* `matplotlib.pyplot`
* `matplotlib`

and defines:

* `read_csv_file(file_name)`
* `compute_county_cirle(county_population)`
* `create_riskmap(colormap)`
* `draw_cancer_risk_map(joined_csv_name, map_name, num_counties=None)`

The script currently runs:

```python
draw_cancer_risk_map("cancer_risk_joined.csv", "USA_Counties_555x352.png", 200)
```

with an alternate line for the larger map commented out. 

### `cancer_risk_joined.csv`

Joined dataset produced in the previous practice project. Each row contains:

1. State
2. County name
3. FIPS code
4. Population
5. Cancer risk
6. Horizontal coordinate of county center
7. Vertical coordinate of county center

The code assumes this table is already sorted by cancer risk, though it includes a commented-out fallback sort if needed. 

### `USA_Counties_555x352.png`

Smaller county-level PNG map of the USA. This is the map used by default in the script.

### `USA_Counties_1000x634.png`

Higher-resolution county-level PNG map of the USA. The code is written so that county center coordinates rescale automatically to this larger image. 

## How It Works

This project has three main visualization steps.

## 1. Read the joined county dataset

### `read_csv_file(file_name)`

This helper function reads the joined CSV into a nested list using Python’s built-in `csv` module. Each row contains the statistical and geographic values needed for plotting. 

## 2. Compute point size from county population

### `compute_county_cirle(county_population)`

This function converts a county population into a scatter-point area for `matplotlib`.

Your implementation uses:

```python
SCATTER_SCALE = math.pi / (200.0 ** 2)
```

and returns:

```python
SCATTER_SCALE * county_population
```

This makes larger counties appear as larger plotted circles. Since `matplotlib.scatter()` interprets `s` as area rather than diameter, this scaling is based on area directly. 

## 3. Map cancer-risk values to colors

### `create_riskmap(colormap)`

This function builds a risk-to-color mapping using `matplotlib` color utilities.

Your code:

1. takes the base-10 logarithm of cancer-risk values
2. normalizes that log-risk range to `[0, 1]`
3. creates a scalar color mapping with a chosen colormap
4. returns a lambda that converts a cancer-risk value to RGBA color output

The code uses:

```python
MAX_LOG_RISK = math.log(1.50E-04, 10)
MIN_LOG_RISK = math.log(8.60E-06, 10)
```

and creates the mapper with:

```python
mpl.cm.ScalarMappable(norm=risk_norm, cmap=colormap)
```

This is important because the cancer-risk values are very small and span a narrow numerical range. Using logarithms creates a much more visually useful color spread. 

## Main Plotting Function

### `draw_cancer_risk_map(joined_csv_name, map_name, num_counties=None)`

This is the main visualization function. It:

1. opens the USA PNG map in binary mode
2. loads it with `plt.imread()`
3. gets the actual image dimensions
4. displays the image using `plt.imshow()`
5. reads the joined cancer-risk table
6. creates a color mapper for risk
7. plots scatter points for counties on top of the map
8. shows the final figure

The optional `num_counties` argument limits how many counties are drawn. If omitted, the function draws all counties. 

## Coordinate Rescaling

The county center coordinates are stored relative to the original SVG coordinate system:

```python
USA_SVG_SIZE = [555, 352]
```

When plotting on a PNG image, your code rescales each county center to the actual image size:

```python
x = county_xcenter * xpixels / USA_SVG_SIZE[0]
y = county_ycenter * ypixels / USA_SVG_SIZE[1]
```

This ensures the plotted county centers land in the correct positions on both the 555×352 and 1000×634 maps. 

## Color and Size Logic

Each county is plotted as a scatter point where:

* position = county center coordinates
* area = proportional to population
* color = based on cancer risk through the colormap

Your scatter call uses:

```python
plt.scatter(
    x=...,
    y=...,
    s=compute_county_cirle(county_population),
    c=risk_map(county_cancer_risk)
)
```

This means the map communicates two dimensions of information at once:

* population through size
* cancer risk through color 

## Example Usage

### Plot the top 200 highest-risk counties on the smaller map

```python
draw_cancer_risk_map("cancer_risk_joined.csv", "USA_Counties_555x352.png", 200)
```

### Plot all counties on the larger map

```python
draw_cancer_risk_map("cancer_risk_joined.csv", "USA_Counties_1000x634.png")
```

The second example works because `num_counties` defaults to `None`, so slicing includes the full table. 

## Libraries Used

* `math`
* `csv`
* `matplotlib.pyplot`
* `matplotlib`

`matplotlib` is the key external dependency used for:

* image loading
* image display
* scatter plotting
* normalization
* colormap-based color mapping 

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

Install `matplotlib` if needed:

```bash
pip install matplotlib
```

## Usage

Run the script from the project directory:

```bash
python "Practice Project 4 Plot Cancer-Risk Data on USA Map (Python Data Visualization).py"
```

By default, it plots the top 200 highest-risk counties on the smaller USA map.

## Expected Behavior

When you run the script, it should:

* print the image width, height, and band count
* open a `matplotlib` figure showing the USA county map
* overlay colored scatter points at county centers
* make higher-population counties appear larger
* use color to distinguish lower and higher cancer-risk values

The plotted result should resemble a county-level risk visualization layered over the USA map. 

## Why This Project Matters

This project completes the full practice-project pipeline:

1. draw the map
2. extract county centers from the SVG
3. join risk data with map coordinates
4. visualize the result

That makes it the final integration step: data extraction, transformation, reconciliation, and visualization all come together here.

It also demonstrates a real data-visualization principle that matters in practice: using multiple visual channels at once. Here, area and color are both encoding meaning.

## Skills Demonstrated

* Image-based plotting in `matplotlib`
* Scatter plot overlays on static maps
* Reading and using joined CSV datasets
* Coordinate rescaling across image resolutions
* Visual encoding of population through marker area
* Visual encoding of risk through color mapping
* Log-scaling small numeric values for better visual contrast
* Building a complete end-to-end visualization pipeline

## What I Learned

* How to overlay data points on a map image in Python
* Why scatter-point size in `matplotlib` is based on area
* How to use `Normalize` and `ScalarMappable` for color mapping
* Why logarithmic scaling helps visualize very small values
* How to combine size and color in one visualization without changing the underlying data

## Limitations

* The map is a static PNG, not an interactive geographic projection
* Coordinates are image coordinates rather than latitude/longitude
* The default colormap is `jet`, which is visually striking but not always ideal for perceptual accuracy
* The current script displays the result but does not save it to a file
* There is no legend or color bar in the current implementation

## Future Improvements

* Save the generated figure as a PNG output
* Add a legend or color bar for cancer risk
* Add titles and annotations
* Replace `jet` with a more perceptually uniform colormap
* Add filtering by state or risk threshold
* Build an interactive version of the map
* Compare multiple years or datasets visually

## License

This project is for educational purposes as part of the Coursera Python coursework.
