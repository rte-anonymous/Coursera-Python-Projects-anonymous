"""
Project for Week 4 of "Python Data Visualization".
Unify data via common country codes.

Be sure to read the project description page for further information
about the expected behavior of the program.
"""

import csv
import math
import pygal


def build_country_code_converter(codeinfo):
    """
    Inputs:
      codeinfo      - A country code information dictionary

    Output:
      A dictionary whose keys are plot country codes and values
      are world bank country codes, where the code fields in the
      code file are specified in codeinfo.
    """
    table = {}
    with open(codeinfo["codefile"], encoding="utf-8", newline='') as csvfile:
        csvreader = csv.DictReader(csvfile, delimiter=codeinfo["separator"],
                                   quotechar=codeinfo["quote"])
        for row in csvreader:
            plot_code = row[codeinfo["plot_codes"]]
            data_code = row[codeinfo["data_codes"]]
            table[plot_code] = data_code
    
    return table


def reconcile_countries_by_code(codeinfo, plot_countries, gdp_countries):
    """
    Inputs:
      codeinfo       - A country code information dictionary
      plot_countries - Dictionary whose keys are plot library country codes
                       and values are the corresponding country name
      gdp_countries  - Dictionary whose keys are country codes used in GDP data

    Output:
      A tuple containing a dictionary and a set.  The dictionary maps
      country codes from plot_countries to country codes from
      gdp_countries.  The set contains the country codes from
      plot_countries that did not have a country with a corresponding
      code in gdp_countries.

      Note that all codes should be compared in a case-insensitive
      way.  However, the returned dictionary and set should include
      the codes with the exact same case as they have in
      plot_countries and gdp_countries.
    """
    
    output_dict = {}
    output_set = set()
    
    country_code_converter_dict = build_country_code_converter(codeinfo)
    gdp_codes_lower_dict = {code.casefold(): code for code in gdp_countries}
    country_code_converter_dict_lower = {key.casefold(): value.casefold()
                                         for key,value in country_code_converter_dict.items()}
    
    for plot_code in plot_countries:
        plot_code_lower = plot_code.casefold()
        if plot_code_lower in country_code_converter_dict_lower:
            for key in country_code_converter_dict:
                if plot_code_lower == key.casefold():
                    data_code = country_code_converter_dict[key]
                    break
            if data_code.casefold() in gdp_codes_lower_dict:
                output_dict[plot_code] = gdp_codes_lower_dict[data_code.casefold()]
            else:
                output_set.add(plot_code)
        else:
            output_set.add(plot_code)
            
    return (output_dict, output_set)


def build_map_dict_by_code(gdpinfo, codeinfo, plot_countries, year):
    """
    Inputs:
      gdpinfo        - A GDP information dictionary
      codeinfo       - A country code information dictionary
      plot_countries - Dictionary mapping plot library country codes to country names
      year           - String year for which to create GDP mapping

    Output:
      A tuple containing a dictionary and two sets.  The dictionary
      maps country codes from plot_countries to the log (base 10) of
      the GDP value for that country in the specified year.  The first
      set contains the country codes from plot_countries that were not
      found in the GDP data file.  The second set contains the country
      codes from plot_countries that were found in the GDP data file, but
      have no GDP data for the specified year.
    """
    table = {}
    with open(gdpinfo["gdpfile"], encoding="utf-8", newline='') as csvfile:
        csvreader = csv.DictReader(csvfile, delimiter=gdpinfo["separator"],
                                   quotechar=gdpinfo["quote"])
        for row in csvreader:
            rowid = row[gdpinfo["country_code"]]
            table[rowid] = row
    
    (countries_by_code_dict,
     no_country_code_data_set) = reconcile_countries_by_code(codeinfo, plot_countries, table)
    
    gdp_by_country_dict = {}
    no_gdp_data_set = set()
    for key,value in countries_by_code_dict.items():
        if value in table:
            if table[value][year] == "":
                no_gdp_data_set.add(key)
            else:
                gdp_by_country_dict[key] = math.log(float(table[value][year]), 10)
                        
    return (gdp_by_country_dict, no_country_code_data_set, no_gdp_data_set)

def render_world_map(gdpinfo, codeinfo, plot_countries, year, map_file):
    """
    Inputs:
      gdpinfo        - A GDP information dictionary
      codeinfo       - A country code information dictionary
      plot_countries - Dictionary mapping plot library country codes to country names
      year           - String year of data
      map_file       - String that is the output map file name

    Output:
      Returns None.

    Action:
      Creates a world map plot of the GDP data in gdp_mapping and outputs
      it to a file named by svg_filename.
    """
    (gdp_by_country_dict,
     no_country_code_data_set,
     no_gdp_data_set) = build_map_dict_by_code(gdpinfo, codeinfo, plot_countries, year)
    
    worldmap_chart = pygal.maps.world.World()
    worldmap_chart.title = ("GDP by country for " + year
                            + " (log scale), unified by common country CODE")
    worldmap_chart.add("GDP for " + year, gdp_by_country_dict)
    worldmap_chart.add("No country data", no_country_code_data_set)
    worldmap_chart.add("No year data", no_gdp_data_set)
    worldmap_chart.render_to_file(map_file)
    worldmap_chart.render_in_browser()

    


def test_render_world_map():
    """
    Test the project code for several years
    """
    gdpinfo = {
        "gdpfile": "isp_gdp.csv",
        "separator": ",",
        "quote": '"',
        "min_year": 1960,
        "max_year": 2015,
        "country_name": "Country Name",
        "country_code": "Country Code"
    }

    codeinfo = {
        "codefile": "isp_country_codes.csv",
        "separator": ",",
        "quote": '"',
        "plot_codes": "ISO3166-1-Alpha-2",
        "data_codes": "ISO3166-1-Alpha-3"
    }

    # Get pygal country code map
    pygal_countries = pygal.maps.world.COUNTRIES

    # 1960
    render_world_map(gdpinfo, codeinfo, pygal_countries, "1960", "isp_gdp_world_code_1960.svg")

    # 1980
    render_world_map(gdpinfo, codeinfo, pygal_countries, "1980", "isp_gdp_world_code_1980.svg")

    # 2000
    render_world_map(gdpinfo, codeinfo, pygal_countries, "2000", "isp_gdp_world_code_2000.svg")

    # 2010
    render_world_map(gdpinfo, codeinfo, pygal_countries, "2010", "isp_gdp_world_code_2010.svg")


# Make sure the following call to test_render_world_map is commented
# out when submitting to OwlTest/CourseraTest.

#test_render_world_map()