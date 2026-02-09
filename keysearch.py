def search_keyword_in_file():
    """
    Prompts the user for a file path and a keyword, then searches for the keyword in the file.
    Prints the lines where the keyword is found.
    """
    file_path = input("Enter the path of the file: ")
    keyword = input("Enter the keyword to search: ")

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()

        print(f"Searching for '{keyword}' in {file_path}...\n")
        for line_number, line in enumerate(lines, start=1):
            if keyword in line:
                print(f"Line {line_number}: {line.strip()}")
    
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Call the function
search_keyword_in_file()
