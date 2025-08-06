# os library
import os

file_desktop_name = r"C:\\Users\\Predator\\Desktop\\Data Class"
file_1 = "test_1.txt"

file_path_1 = os.path.join(file_desktop_name, file_1)


with open(file_path_1, "w") as file_obj:
    file_obj.write("test")

old_path = os.path.join(file_desktop_name, "test_1.txt")
new_path = os.path.join(file_desktop_name, "test_1_renamed.txt")
file_path_1 = os.rename(old_path, new_path)


file_size = os.path.getsize("test_1.txt")
print(file_size)


files_present = os.listdir(file_desktop_name)
print(files_present)


# to delete file = os.remove(file_path_1)

new_folder = os.path.join(file_desktop_name, "New Folder From Python")
os.mkdir(new_folder)

does_exists = os.path.exists(new_folder)
print(does_exists)
# to delete folder = os.rmdir(new_folder)


# to clear in terminal  type cls
# os.system('cls')