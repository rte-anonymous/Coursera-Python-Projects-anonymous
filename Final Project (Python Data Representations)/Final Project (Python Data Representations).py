"""
Project for Week 4 of "Python Data Representations".
Find differences in file contents.

Be sure to read the project description page for further information
about the expected behavior of the program.
"""

IDENTICAL = -1

def singleline_diff(line1, line2):
    """
    Inputs:
      line1 - first single line string
      line2 - second single line string
    Output:
      Returns the index where the first difference between
      line1 and line2 occurs.

      Returns IDENTICAL if the two lines are the same.
    """
    min_length = min(len(line1), len(line2))
    
    # Compare characters up to the length of the shorter line
    for index in range(min_length):
        if line1[index] != line2[index]:
            return index

    # If no difference found and lengths differ, the first difference
    # is at the end of the shorter line
    if len(line1) != len(line2):
        return min_length

    # If lines are identical in both content and length
    return IDENTICAL

print(singleline_diff("abc", "abxz"))
print(singleline_diff("abc", "abcd"))

print(singleline_diff("abxz", "abc"))
print(singleline_diff("abcd", "abc"))

print(singleline_diff("abc", "abz"))

print(singleline_diff("abc", "abc"))

def singleline_diff_format(line1, line2, idx):
    """
    Inputs:
      line1 - first single line string
      line2 - second single line string
      idx   - index at which to indicate difference
    Output:
      Returns a three line formatted string showing the location
      of the first difference between line1 and line2.

      If either input line contains a newline or carriage return,
      then returns an empty string.

      If idx is not a valid index, then returns an empty string.
    """
    min_length = min(len(line1), len(line2))

    if ("\n" in line1) or ("\r" in line1) or ("\n" in line2) or ("\r" in line2):
        return ""
        
    if 0 <= idx <= min_length:
        return line1 + "\n" + (idx * "=") + "^\n" + line2 + "\n"
    
    return ""

print(singleline_diff_format("abc", "abxz", 2))
print(singleline_diff_format("abc", "abcd", 3))

print(singleline_diff_format("abxz", "abc", 2))
print(singleline_diff_format("abcd", "abc", 3))

print(singleline_diff_format("abc", "abz", 2))

print(singleline_diff_format("abc", "abc", -1))

print(singleline_diff_format("abc\n", "abxz", 2))
print(singleline_diff_format("ab\rxz", "abc", 2))

        
def multiline_diff(lines1, lines2):
    """
    Inputs:
      lines1 - list of single line strings
      lines2 - list of single line strings
    Output:
      Returns a tuple containing the line number (starting from 0) and
      the index in that line where the first difference between lines1
      and lines2 occurs.

      Returns (IDENTICAL, IDENTICAL) if the two lists are the same.
    """
    
    min_length = min(len(lines1), len(lines2))
    
    # Compare lines up to the length of the shorter list
    for index in range(min_length):
        if lines1[index] != lines2[index]:
            return (index, singleline_diff(lines1[index], lines2[index]))

    # If no difference found and lengths differ, the first difference
    # is at the end of the shorter list
    if len(lines1) != len(lines2):
        return (min_length, 0)
    
    # If lists are identical in both content and length
    return (IDENTICAL, IDENTICAL)

print(multiline_diff( ["abc","def","ghi"] , ["abx","def","ghi"] ) )
print(multiline_diff( ["abc","xef","ghi"] , ["abc","def","ghi"] ) )
print(multiline_diff( ["abc","def","ghi"] , ["abc","def","ghix"] ) )

print(multiline_diff( ["abc","def","ghi"] , ["abc","def","ghi","jkl"] ) )

print(multiline_diff( ["abc","def","ghi"] , ["abc","def","ghi"] ) )


def get_file_lines(filename):
    """
    Inputs:
      filename - name of file to read
    Output:
      Returns a list of lines from the file named filename.  Each
      line will be a single line string with no newline ('\n') or
      return ('\r') characters.

      If the file does not exist or is not readable, then the
      behavior of this function is undefined.
    """
    
    with open(filename, encoding='utf-8') as file_lines:
        return [line.strip("\n\r") for line in file_lines]

def file_diff_format(filename1, filename2):
    """
    Inputs:
      filename1 - name of first file
      filename2 - name of second file
    Output:
      Returns a four line string showing the location of the first
      difference between the two files named by the inputs.

      If the files are identical, the function instead returns the
      string "No differences\n".

      If either file does not exist or is not readable, then the
      behavior of this function is undefined.
    """
    
    file_lines1 = get_file_lines(filename1)
    file_lines2 = get_file_lines(filename2)
    
    data = multiline_diff(file_lines1, file_lines2)
    
    (line_number, index_number) = data
    
    #line_number = data[0]
    #index_number = data[1]
    
    if data == (IDENTICAL, IDENTICAL):
        return "No differences\n"
    #checks if they are identical before calling 'data'
    #to avoid line_number/index_number = -1 and outputting "" for diff_string
    
    # Handle cases where one file is shorter
    file_line1 = file_lines1[line_number] if line_number < len(file_lines1) else ""
    file_line2 = file_lines2[line_number] if line_number < len(file_lines2) else ""
    
    diff_string = singleline_diff_format(file_line1, file_line2, index_number)

    return "Line {}:\n{}".format(line_number, diff_string)