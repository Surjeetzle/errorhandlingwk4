def modify_content(content):
    return content.upper()

# Ask user for filename
def file_read_write():
    filename = input("Enter the file name to read: ")

    try:
        # Read file
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify content
        modified = modify_content(content)

        # Save to new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as outfile:
            outfile.write(modified)

        print(f"Done! Modified file saved as: {new_filename}")

    except FileNotFoundError:
        print("File not found. Please check the name and try again.")
    except PermissionError:
        print("No permission to read this file.")
    except Exception as e:
        print(f"Unexpected error: {e}")

# Run
file_read_write()