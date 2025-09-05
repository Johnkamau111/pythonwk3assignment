import os

def file_read_write():
    # Ask user for path and file name separately
    path = input("Enter the folder path (e.g. C:/Users/John/Documents): ").strip()
    file_name = input("Enter the file name (e.g. notes.txt): ").strip()

    # Combine path and file name
    filename = os.path.join(path, file_name)

    try:
        # Open the input file
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify content (example: uppercase)
        modified_content = content.upper()

        # Save modified file in the same folder
        output_file = os.path.join(path, "modified.txt")
        with open(output_file, "w") as outfile:
            outfile.write(modified_content)

        print(f"✅ Modified content has been written to '{output_file}'")

    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' was not found in {path}")
    except PermissionError:
        print(f"❌ Error: You don’t have permission to read '{filename}'.")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")


file_read_write()
