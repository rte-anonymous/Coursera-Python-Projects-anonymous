# Drawing a USA Map in matplotlib

A Python practice project that loads a county-level map of the United States and displays it in `matplotlib`, with scatter points overlaid in the map’s image coordinate system.

This project is an introduction to using `matplotlib` for geographic-style plotting. Instead of drawing county boundaries manually, the script loads a pre-rendered PNG image of a county-level USA map and displays it with `pyplot`. It then overlays marker points to demonstrate how data can be plotted on top of the map, which sets up later projects involving county-level cancer-risk visualization. 

## Features

* Loads a county-level PNG map of the USA
* Displays the map using `matplotlib.pyplot`
* Reads image dimensions dynamically from the file
* Plots a scatter point at the center of the map
* Plots a second scatter point over Houston, Texas
* Rescales Houston’s coordinates automatically for different image resolutions
* Works with both 555×352 and 1000×634 PNG map assets

## Project Structure

```text
.
├── Practice Project 1 Draw USA Map Practice (Python Data Visualization).py
├── USA_Counties_555x352.png
├── USA_Counties_1000x634.png
└── USA_Counties_2014.svg
```

## Files Included

### `Practice Project 1 Draw USA Map Practice (Python Data Visualization).py`

Main implementation file. It imports `matplotlib.pyplot as plt`, defines map constants, loads a PNG map in binary mode, displays it with `imshow()`, overlays scatter points, and shows the final figure. The script currently calls:

```python
draw_USA_map("USA_Counties_555x352.png")
```

with an alternate line for the larger PNG commented out. 

### `USA_Counties_555x352.png`

Smaller county-level PNG map of the USA. This is the map currently used by default in the script.

### `USA_Counties_1000x634.png`

Higher-resolution county-level PNG map of the USA. The code is written so that the Houston marker rescales automatically to the correct position on this larger version as well. 

### `USA_Counties_2014.svg`

The SVG source map asset. This is not directly drawn by the script, but it is relevant to the project because the PNG images come from this vector source. The assignment also notes that using the older 2014 asset matters because newer Wikimedia versions may use a different SVG structure.

## How It Works

The main function is:

### `draw_USA_map(map_name)`

This function:

1. opens the PNG file in binary mode
2. loads the image using `plt.imread()`
3. extracts the image dimensions from `map_img.shape`
4. displays the image using `plt.imshow()`
5. plots scatter markers on top of the image
6. calls `plt.show()` to render the result

The code uses binary mode (`'rb'`) when opening the image file because PNG files are binary files, not plain text. The source comments explicitly note that using text mode can crash Python. 

## Scatter Points Plotted

The script overlays two example points:

### 1. Map center point

A green scatter point is drawn at:

```python
x = xpixels / 2
y = ypixels / 2
```

This demonstrates how to place a point relative to the actual size of the image. 

### 2. Houston, Texas point

A red scatter point is drawn using the base SVG coordinate reference:

```python
USA_SVG_SIZE = [555, 352]
HOUSTON_POS = [302, 280]
```

The script rescales Houston’s coordinates to the dimensions of the currently loaded PNG:

```python
x = HOUSTON_POS[0] * xpixels / USA_SVG_SIZE[0]
y = HOUSTON_POS[1] * ypixels / USA_SVG_SIZE[1]
```

This is the key idea in the project: coordinates based on one map size can be transformed to another map size automatically. 

## Libraries Used

* `matplotlib`

The assignment text also mentions that `matplotlib` depends on several other packages, including:

* `numpy`
* `python-dateutil`
* `pytz`
* `pyparsing`
* `six`

Your uploaded script itself only imports `matplotlib.pyplot`. 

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
python "Practice Project 1 Draw USA Map Practice (Python Data Visualization).py"
```

By default, the script draws the smaller PNG map:

```python
draw_USA_map("USA_Counties_555x352.png")
```

To test the higher-resolution version, comment out that line and uncomment:

```python
draw_USA_map("USA_Counties_1000x634.png")
```

## Expected Behavior

When you run the script, it should:

* print the image width, height, and band count to the console
* open a `matplotlib` window showing the county-level USA map
* show a green point near the center of the map
* show a red point over Houston, Texas

The exact printed values depend on which PNG file is loaded, since the script reads the dimensions dynamically from the image file. 

## Why This Project Matters

This project is a setup step for later visualization work. It establishes three important ideas:

1. loading and displaying bitmap map assets in Python
2. understanding image-based coordinate systems
3. overlaying data points on a map with correct scaling

Those ideas are essential for the later cancer-risk mapping projects in this course.

## Skills Demonstrated

* Loading image files in Python
* Using `matplotlib.pyplot.imread`
* Displaying images with `imshow`
* Overlaying plotted data with `scatter`
* Working with pixel-based coordinate systems
* Rescaling coordinates between image resolutions
* Building simple visualization scripts from external assets

## What I Learned

* How to display a PNG image in `matplotlib`
* Why binary file mode matters for image loading
* How to inspect image dimensions programmatically
* How to place data points on top of a map image
* How to rescale known coordinates when the image resolution changes

## Limitations

* The script displays a static map image rather than parsing the SVG directly
* Only two example scatter points are plotted
* The code does not yet draw county-level data values
* There is no saved output image file in the current implementation
* Geographic positions are approximated in image coordinates rather than true latitude/longitude space

## Future Improvements

* Save the plotted figure as an output image
* Add more example scatter points across the map
* Parse county centers from the SVG file
* Overlay real county-level cancer-risk data
* Add legends, titles, and color scales
* Make marker size and color depend on input data values

## License

This project is for educational purposes as part of the Coursera Python coursework.
