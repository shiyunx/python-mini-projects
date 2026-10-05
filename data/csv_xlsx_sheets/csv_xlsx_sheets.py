import os
import csv
from openpyxl import Workbook

def csv_xlsx_sheets(folder):

    # Create one excel workbook
    workbook = Workbook()

    # Remove the default worksheet
    workbook.remove(workbook.active)

    # Loop through every file in the folder
    for file_csv in os.listdir(folder):

        if not file_csv.endswith(".csv"):
            continue

        csv_name = os.path.splitext(file_csv)[0]

        # Create a worksheet for each csv file
        sheet = workbook.create_sheet(csv_name)

        # Open the csv file
        with open(os.path.join(folder, file_csv), "r", newline="") as file_csv_obj:

            csv_reader = csv.reader(file_csv_obj, delimiter=",")

            # Read rows data from csv file
            for row_data in csv_reader:
                sheet.append(row_data)

    # Save all csv data into one excel file
    file_xlsx = os.path.join(folder, "combined.xlsx")
    workbook.save(file_xlsx)


if __name__ == "__main__":
    csv_xlsx_sheets(".")