"""
Advent of Code 2026: Day 4 puzzle - Perilous Pier
parse_input: parses input data from input.txt file
"""

def parse_input(filename):
    with open(filename) as f:
        data = [line.strip() for line in f if line.strip()]
    return data

def parse_input_as_string(filename):
    # read the entire file as a single string by eliminating new lines
    with open(filename) as f:
        data = f.read().replace('\n', '')
    return data

def is_valid(barcode, min_len):
    """
    Checks if the barcode is valid with the given minimum length.
    Example: ?gb?o?r? with p = 3
    Group	Positions	Characters	Without '?'	Result
        0	 0, 3, 6	 ?, ?, r	{r}	        fine
        1	 1, 4, 7	 g, o, ?	{g, o}	    conflict
        2	 2, 5	     b, ?	    {b}	           fine
    """
    for i in range(len(barcode)):
        chunk = barcode[i::min_len] # get every p-th character starting from index i
        set_of_chunk = set(chunk) - {'?'} # converts the sliced group into a set without '?'
        if len(set_of_chunk) > 1:
            return False
    return True

def total_instructions(data):
    total_length = 0

    for barcode in data:
        # find the number of unique chars present in the barcode except '?'
        unique_chars = set(barcode) - {'?'}
        # min_len has to be at least unique chars length
        min_len = len(unique_chars)
        # find the valid minimum length of the barcode
        if len(unique_chars) <= 1:
            total_length += 1
        else:
            while not is_valid(barcode, min_len):
                min_len += 1
            total_length += min_len
    return total_length

def total_instructions_02(barcode):
    # find the number of unique chars present in the barcode except '?'
    unique_chars = set(barcode) - {'?'}
    # min_len has to be at least unique chars length
    min_len = len(unique_chars)
    while not is_valid(barcode, min_len):
        min_len += 1
    return min_len

if __name__ == "__main__":
    data = parse_input("day_04/input.txt")
    print(total_instructions(data))
    barcode = parse_input_as_string("day_04/input.txt")
    print(total_instructions_02(barcode))