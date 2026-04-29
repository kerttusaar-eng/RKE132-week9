def read_from_file(file_path):
    """
    Reads a text file and returns its content as a list of lines.
    Removes empty lines and extra spaces.
    """
    lines = []
    with open(file_path, encoding="utf-8") as f:
        for line in f:
            text = line.strip()
            if text:  # eemaldab tühjad read
                lines.append(text)

    return lines


data_from_file = read_from_file("data/todo.txt")

for item in data_from_file:
    print(item)

