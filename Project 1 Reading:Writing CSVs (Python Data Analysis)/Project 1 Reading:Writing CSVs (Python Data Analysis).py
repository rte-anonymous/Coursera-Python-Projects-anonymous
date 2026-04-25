"""
Project for Week 3 of "Python Data Analysis".
Read and write CSV files using a dictionary of dictionaries.

Be sure to read the project description page for further information
about the expected behavior of the program.
"""

import csv

def read_csv_fieldnames(filename, separator, quote):
    """
    Inputs:
      filename  - name of CSV file
      separator - character that separates fields
      quote     - character used to optionally quote fields
    Ouput:
      A list of strings corresponding to the field names in
      the given CSV file.
    """
    with open(filename, encoding="utf-8", newline = '') as csv_file:
        csv_reader = csv.DictReader(csv_file, 
                                    delimiter = separator, 
                                    quotechar = quote, 
                                    quoting = csv.QUOTE_MINIMAL)
    return csv_reader.fieldnames


def read_csv_as_list_dict(filename, separator, quote):
    """
    Inputs:
      filename  - name of CSV file
      separator - character that separates fields
      quote     - character used to optionally quote fields
    Output:
      Returns a list of dictionaries where each item in the list
      corresponds to a row in the CSV file.  The dictionaries in the
      list map the field names to the field values for that row.
    """
    with open(filename, encoding="utf-8", newline = '') as csv_file:
        csv_table = []
        csv_reader = csv.DictReader(csv_file, 
                                    delimiter = separator, 
                                    quotechar = quote, 
                                    quoting = csv.QUOTE_MINIMAL)
        for row in csv_reader:
            csv_table.append(row)
    return csv_table


def read_csv_as_nested_dict(filename, keyfield, separator, quote):
    """
    Inputs:
      filename  - name of CSV file
      keyfield  - field to use as key for rows
      separator - character that separates fields
      quote     - character used to optionally quote fields
    Output:
      Returns a dictionary of dictionaries where the outer dictionary
      maps the value in the key_field to the corresponding row in the
      CSV file.  The inner dictionaries map the field names to the
      field values for that row.
    """
    with open(filename, encoding="utf-8", newline = '') as csv_file:
        csv_table = {}
        csv_reader = csv.DictReader(csv_file, 
                                    delimiter = separator, 
                                    quotechar = quote, 
                                    quoting = csv.QUOTE_MINIMAL)
        for row in csv_reader:
            csv_table[row[keyfield]] = row
    return csv_table


def write_csv_from_list_dict(filename, table, fieldnames, separator, quote):
    """
    Inputs:
      filename   - name of CSV file
      table      - list of dictionaries containing the table to write
      fieldnames - list of strings corresponding to the field names in order
      separator  - character that separates fields
      quote      - character used to optionally quote fields
    Output:
      Writes the table to a CSV file with the name filename, using the
      given fieldnames.  The CSV file should use the given separator and
      quote characters.  All non-numeric fields will be quoted.
    """
    with open(filename, 'w', encoding="utf-8", newline = '') as csv_file:
        csv_writer = csv.DictWriter(csv_file, 
                                    fieldnames = fieldnames, 
                                    skipinitialspace = True, 
                                    delimiter = separator, 
                                    quotechar = quote, 
                                    quoting = csv.QUOTE_NONNUMERIC)
        csv_writer.writeheader()
        for row in table:
            csv_writer.writerow(row)
