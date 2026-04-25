# Analyzing Baseball Data

A Python project that reads historical Major League Baseball data from CSV files and computes top players by batting statistics for a single season or across an entire career.

This project builds on earlier CSV-processing work and applies it to real baseball data. It reads player information and season-by-season batting records, computes standard batting metrics, ranks players by those metrics, and formats the results using player names instead of IDs. It supports both year-specific analysis and career-long aggregation. 

## Features

* Reads baseball CSV data as a list of dictionaries
* Reads player master data as a nested dictionary keyed by player ID
* Computes batting average
* Computes on-base percentage
* Computes slugging percentage
* Filters batting records for a specific season
* Ranks the top players for a given statistic
* Looks up player names from player IDs
* Aggregates batting data across a player's full career
* Computes top career leaders for any supported formula
* Supports custom formulas, including lambda-based metrics such as OPS

## Project Structure

```text
.
├── Project 2 Analyzing Baseball Data (Python Data Analysis).py
├── Master_2016.csv
├── Batting_2016.csv
├── master1.csv
├── master2.csv
├── master3.csv
├── master4.csv
├── batting1.csv
├── batting2.csv
├── batting3.csv
└── batting4.csv
```

## Files Included

### `Project 2 Analyzing Baseball Data (Python Data Analysis).py`

Main implementation file containing:

* `read_csv_as_list_dict(filename, separator, quote)`
* `read_csv_as_nested_dict(filename, keyfield, separator, quote)`
* `batting_average(info, batting_stats)`
* `onbase_percentage(info, batting_stats)`
* `slugging_percentage(info, batting_stats)`
* `filter_by_year(statistics, year, yearid)`
* `top_player_ids(info, statistics, formula, numplayers)`
* `lookup_player_names(info, top_ids_and_stats)`
* `compute_top_stats_year(info, formula, numplayers, year)`
* `aggregate_by_player_id(statistics, playerid, fields)`
* `compute_top_stats_career(info, formula, numplayers)`
* `test_baseball_statistics()`

The file uses Python’s built-in `csv` module and processes baseball data entirely through dictionaries for flexibility and readability. 

### `Master_2016.csv`

The master player data file. It contains player IDs along with identifying information such as first and last names. It is used to translate ranked player IDs into readable player names. The `info` dictionary in the code maps `playerID`, `nameFirst`, and `nameLast` to the correct field names. 

### `Batting_2016.csv`

The batting data file. It contains season-by-season offensive statistics for MLB players, including at-bats, hits, doubles, triples, home runs, walks, and the year. This file is the primary source for statistical analysis. 

### `master1.csv` to `master4.csv`

These are test versions of the master data file. They are useful for validating player-name lookup and for checking that your code handles smaller, more targeted input files correctly.

### `batting1.csv` to `batting4.csv`

These are test versions of the batting data file. They are useful for validating yearly filtering, ranking logic, aggregation, and formula computation on smaller datasets before running against the full 2016 files.

## How It Works

The project is organized into two major parts.

## Part 1: Top Players by Year

### `filter_by_year(statistics, year, yearid)`

This function returns only the batting records from a specific season. Since years are read from CSV as strings, the code converts the stored value to `int` before comparing it to the input year. 

### `top_player_ids(info, statistics, formula, numplayers)`

This function computes the chosen statistic for every player record in the input list, creates tuples of the form:

```python
(player_id, computed_stat)
```

then sorts those tuples in descending order by statistic and returns the top `numplayers` entries. 

### `lookup_player_names(info, top_ids_and_stats)`

This function reads the master player file into a nested dictionary keyed by player ID, then converts ranked tuples such as:

```python
('ruthba01', 0.393)
```

into formatted strings such as:

```text
0.393 --- Babe Ruth
```

The statistic is formatted to three decimal places. 

### `compute_top_stats_year(info, formula, numplayers, year)`

This function ties the previous pieces together:

1. reads the batting file
2. filters by the requested year
3. ranks players using the chosen formula
4. converts player IDs to formatted names

This is the main high-level function for seasonal leaderboards. 

## Part 2: Top Players by Career

### `aggregate_by_player_id(statistics, playerid, fields)`

This function combines multiple seasons for the same player into one aggregate career record. It creates a nested dictionary where:

* the outer key is the player ID
* the inner dictionary stores summed batting statistics

Only the fields listed in `fields` are aggregated, which prevents irrelevant columns such as year from being summed. 

### `compute_top_stats_career(info, formula, numplayers)`

This function:

1. reads the batting CSV
2. aggregates all seasons by player ID
3. converts the aggregated nested dictionary into a list of stats dictionaries
4. ranks players using the selected formula
5. looks up and formats player names

This is the main high-level function for career leaderboards. 

## Provided Statistical Formulas

The project includes three standard baseball metrics:

### Batting Average

```text
hits / at_bats
```

### On-Base Percentage

```text
(hits + walks) / (at_bats + walks)
```

### Slugging Percentage

```text
(singles + 2*doubles + 3*triples + 4*home_runs) / at_bats
```

The code also uses a minimum cutoff of 500 at-bats. If a player has fewer than 500 at-bats, the formula returns `0` to remove small-sample outliers. This cutoff is defined by the constant:

```python
MINIMUM_AB = 500
```

All three provided formulas apply this rule. 

## Example Usage

### Compute top batting averages in a given year

```python
top_players = compute_top_stats_year(baseballdatainfo, batting_average, 5, 1923)
for player in top_players:
    print(player)
```

### Compute top OPS in a given year

```python
top_ops = compute_top_stats_year(
    baseballdatainfo,
    lambda info, stats: onbase_percentage(info, stats) + slugging_percentage(info, stats),
    10,
    2010
)
for player in top_ops:
    print(player)
```

### Compute top career batting averages

```python
top_career = compute_top_stats_career(baseballdatainfo, batting_average, 20)
for player in top_career:
    print(player)
```

These patterns match the provided `test_baseball_statistics()` function in your source file. 

## The `info` Dictionary

A major design feature of this project is the use of a configurable `info` dictionary. Instead of hardcoding CSV file names or field names, the program accesses them through keys such as:

* `masterfile`
* `battingfile`
* `separator`
* `quote`
* `playerid`
* `firstname`
* `lastname`
* `yearid`
* `atbats`
* `hits`
* `doubles`
* `triples`
* `homeruns`
* `walks`
* `battingfields`

This makes the code more portable and easier to adapt if the file structure changes. Your implementation includes a full example `baseballdatainfo` dictionary inside the testing function. 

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
python "Project 2 Analyzing Baseball Data (Python Data Analysis).py"
```

By default, the final test call is commented out in your file. To run the built-in demonstration outputs, uncomment:

```python
test_baseball_statistics()
```

The built-in test function prints:

* top 5 batting averages in 1923
* top 10 batting averages in 2010
* top 10 on-base percentages in 2010
* top 10 slugging percentages in 2010
* top 10 OPS in 2010
* top 20 career batting averages 

## Suggested Testing Workflow

A good testing approach is:

1. Start with `master1.csv` to `master4.csv` and `batting1.csv` to `batting4.csv`
2. Test each function independently:

   * yearly filtering
   * ranking
   * player-name lookup
   * aggregation
3. Only then run the full analysis on `Master_2016.csv` and `Batting_2016.csv`

This matches the assignment’s intended workflow and makes debugging much easier than immediately jumping to the full historical dataset.

## Skills Demonstrated

* Reading CSV files into list-of-dictionaries and nested-dictionary structures
* Functional decomposition for data analysis
* Filtering records by year
* Sorting and ranking computed statistics
* Formatting output consistently
* Aggregating records across multiple seasons
* Using a metadata dictionary to avoid hardcoded schema assumptions
* Building reusable analysis pipelines on structured historical data

## What I Learned

* How to separate raw data access from analysis logic using an `info` dictionary
* How to compute statistics from dictionary-based records
* How to rank entities by computed metrics
* How to aggregate repeated entities across many rows
* How to structure analysis code so it works for both yearly and career statistics
* How to use lambda functions for custom derived metrics like OPS

## Limitations

* The code assumes all required CSV fields exist and are correctly named in the `info` dictionary
* Ties are not specially handled, which is acceptable here because the assignment guarantees no ties in the tested outputs
* The aggregation function sums only the fields explicitly listed in `battingfields`
* The script depends on local CSV files being present in the working directory

## Future Improvements

* Add explicit unit tests for `master1.csv` to `master4.csv` and `batting1.csv` to `batting4.csv`
* Add support for more baseball formulas
* Add tie-handling logic for ranked outputs
* Add command-line arguments for year, formula, and number of players
* Export ranked results to CSV or text files
* Add basic visualizations for batting statistics over time

## License

This project is for educational purposes as part of the Coursera Python coursework.
