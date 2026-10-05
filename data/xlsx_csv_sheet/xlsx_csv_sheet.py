import csv
from openpyxl import load_workbook

def xlsx_csv_sheet(file_xlsx, file_csv):

    workbook = load_workbook(filename=file_xlsx)
    sheet = workbook.active

    csv_data = []

    # Read rows data from excel worksheet
    for row in sheet.iter_rows(values_only=True):
        csv_data.append(list(row))

    # Write rows data into a csv file
    with open(file_csv, 'w', newline='') as file_csv_obj:
        csv_writer = csv.writer(file_csv_obj, delimiter=',')
        for row_data in csv_data:
            csv_writer.writerow(row_data)


if __name__ == "__main__":
    xlsx_csv_sheet("test.xlsx", "test.csv") 