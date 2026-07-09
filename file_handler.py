import os

# This file handles everything related to files.
# Read, write, delete, list - basically all file operations the server need.

def read_file(filename):
    # Opening file in read mode and returning content.
    # Added try/except.
    try:
        with open(filename, "r") as f:
            return f.read()
    except FileNotFoundError:
        return "Error: File not found."
    except PermissionError:
        return "Error: Permission denied."

def write_file(filename, content):
    # "w" mode creates file if it doesn't exist, overwrites if it does.
    try:
        with open(filename, "w") as f:
            f.write(content)
        return "File written successfully."
    except PermissionError:
        return "Error: Permission denied."
    except Exception as e:
        return f"Error: {e}"

# Binary mode is needed for images, pdfs and other files not just text.
# Rb = read binary, wb = write binary.
def read_file_binary(filename):
    # Returns raw bytes, not a string.
    # Returns None if file not found so server can handle it properly.
    try:
        with open(filename, "rb") as f:
            return f.read()
    except FileNotFoundError:
        return None
    except PermissionError:
        return None

def write_file_binary(filename, data):
    # Used when receiving files from client over socket.
    # Data here is bytes not string.
    try:
        with open(filename, "wb") as f:
            f.write(data)
        return "Binary file written successfully."
    except PermissionError:
        return "Error: Permission denied."
    except Exception as e:
        return f"Error: {e}"

def create_folder(folder):
    # Exist_ok=True means it won't crash if folder already exists.
    # Learned this the hard way.
    try:
        os.makedirs(folder, exist_ok=True)
        return f"Folder '{folder}' created."
    except Exception as e:
        return f"Error: {e}"

def list_files(folder):
     # Returns list of filenames in the folder.
    try:
        files = os.listdir(folder)
        return files if files else "No files found."
    except FileNotFoundError:
        return "Error: Folder not found."

def delete_file(filename):
    # Permanently deletes the file.
    # os.remove throws FileNotFoundError if file doesn't exist.
    try:
        os.remove(filename)
        return "File deleted successfully."
    except FileNotFoundError:
        return "Error: File not found."
    except PermissionError:
        return "Error: Permission denied."