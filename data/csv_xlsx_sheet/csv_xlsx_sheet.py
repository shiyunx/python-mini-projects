import csv
from openpyxl import Workbook


def csv_xlsx_sheet(file_csv, file_xlsx):

    # Create a new excel workbook
    workbook = Workbook()
    sheet = workbook.active

    # Read data from csv file
    with open(file_csv, 'r', newline='') as file_csv_obj:
        csv_reader = csv.reader(file_csv_obj)

        # Write each csv row into excel
        for row_data in csv_reader:
            sheet.append(row_data)

    # Save the excel file
    workbook.save(file_xlsx)


if __name__ == "__main__":
    csv_xlsx_sheet("test.csv", "test.xlsx")
