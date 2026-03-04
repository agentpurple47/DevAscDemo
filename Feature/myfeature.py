import os
from pathlib import Path


def search_folder(folder_path, search_term):
    """
    Search for files and folders matching the search term.

    Args:
        folder_path (str): Path to the folder to search
        search_term (str): Term to search for in file/folder names

    Returns:
        list: List of matching file and folder paths
    """
    results = []

    try:
        for root, dirs, files in os.walk(folder_path):
            # Search in directories
            for dir_name in dirs:
                if search_term.lower() in dir_name.lower():
                    results.append(os.path.join(root, dir_name))

            # Search in files
            for file_name in files:
                if search_term.lower() in file_name.lower():
                    results.append(os.path.join(root, file_name))

    except PermissionError:
        print(f"Permission denied: {folder_path}")
    except Exception as e:
        print(f"Error searching folder: {e}")

    return results


if __name__ == "__main__":
    # Example usage
    folder = input("Enter folder path to search: ").strip()
    term = input("Enter search term: ").strip()

    if os.path.isdir(folder):
        matches = search_folder(folder, term)
        if matches:
            print(f"\nFound {len(matches)} match(es):")
            for match in matches:
                print(f"  - {match}")
                print("folder found")
        else:
            print("No matches found.")
    else:
        print("Invalid folder path.")
