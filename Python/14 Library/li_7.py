import os


def count_files_in_subdirectories(directory):
    for root, dirs, files in os.walk(directory):

        file_count = len(files)
        # Get the folder name from the path
        folder_name = os.path.basename(root)
        # Display the folder name and the number of files
        print(f"Folder: {folder_name}, Number of files: {file_count}")


file_path = r"C:\Users\Predator\Documents\A(Notes)\Data Science\Python"
count_files_in_subdirectories(file_path)
