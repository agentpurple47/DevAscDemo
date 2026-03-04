import os
import shutil
from pathlib import Path

def list_folders(directory):
    """List all folders in a directory."""
    try:
        items = os.listdir(directory)
        folders = [item for item in items if os.path.isdir(os.path.join(directory, item))]
        return folders
    except Exception as e:
        print(f"Error listing folders: {e}")
        return []

def create_folder(path):
    """Create a new folder if it doesn't exist."""
    try:
        os.makedirs(path, exist_ok=True)
        print(f"Folder created: {path}")
    except Exception as e:
        print(f"Error creating folder: {e}")

def delete_folder(path):
    """Delete a folder and its contents."""
    try:
        shutil.rmtree(path)
        print(f"Folder deleted: {path}")
    except Exception as e:
        print(f"Error deleting folder: {e}")

def rename_folder(old_path, new_path):
    """Rename a folder."""
    try:
        os.rename(old_path, new_path)
        print(f"Folder renamed: {old_path} -> {new_path}")
    except Exception as e:
        print(f"Error renaming folder: {e}")

if __name__ == "__main__":
    # Example usage
    base_dir = "."
    
    # List folders
    print("Folders in current directory:")
    folders = list_folders(base_dir)
    for folder in folders:
        print(f"  - {folder}")
