import os
import csv
from openpyxl import load_workbook

def xlsx_csv_sheets(folder):

    # Loop through every file in the folder
    for file_xlsx in os.listdir(folder):

        if not file_xlsx.endswith(".xlsx"):
            continue

        workbook = load_workbook(filename=file_xlsx)
        excel_name = os.path.splitext(file_xlsx)[0]

        # Loop through every worksheet in the excel file
        for sheet in workbook.worksheets:

            sheet_name = sheet.title
            file_csv = f"{excel_name}_{sheet_name}.csv"

            csv_data = []

            # Read rows data from excel worksheet
            for row in sheet.iter_rows(values_only=True):
                csv_data.append(list(row))

            # Write rows data into a csv file
            with open(file_csv, "w", newline="") as file_csv_obj:

                csv_writer = csv.writer(file_csv_obj, delimiter=",")

                for row_data in csv_data:
                    csv_writer.writerow(row_data)


if __name__ == "__main__":
    xlsx_csv_sheets(".")

