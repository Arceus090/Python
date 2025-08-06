import os


def separate_files():
    with open("files.txt") as f:
        files = f.readlines()

    os.makedirs("documents")
    os.makedirs("programs")

    for file in files:
        file = file.strip()
        if file.endswith(".docx") or file.endswith(".pdf"):
            os.rename(file, os.path.join("documents", os.path.basename(file)))
        else:
            os.rename(file, os.path.join("programs", os.path.basename(file)))


separate_files()
