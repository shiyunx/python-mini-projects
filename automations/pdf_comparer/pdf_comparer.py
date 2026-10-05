import hashlib
from pathlib import Path


def pdf_path():
    while True:
        file_upload = input("Enter pdf file: ").strip()
        file_path = Path(file_upload)

        if not file_upload.lower().endswith(".pdf") or not file_path.is_file():
            print(f"Error: {file_upload} invalid pdf file.")
            continue

        return file_path


def calculate_hash(file_path):
    hash_object = hashlib.sha256()

    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(4096)

            if not chunk:
                break

            hash_object.update(chunk)

    return hash_object.hexdigest()


def compare_files(file1, file2):
    hash1 = calculate_hash(file1)
    hash2 = calculate_hash(file2)

    return hash1 == hash2


file1_path = pdf_path()
file2_path = pdf_path()

if compare_files(file1_path, file2_path):
    print("File check successful")
else:
    print("File check unsuccessful")
