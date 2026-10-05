import os
import pandas as pd
from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference


path = '/users/username/desktop/merge_files_xlsx'
file_output = '/users/username/desktop/merge_files_xlsx/combined.xlsx'


combined = pd.DataFrame()

for file in sorted(os.listdir(path)):
    if not file.endswith('.xlsx'):
        continue

    df = pd.read_excel(os.path.join(path, file))
    combined = pd.concat([combined, df], ignore_index=True)


def login_status(status):
    if pd.isna(status):
        return status
    return 'Active' if status == 'Active' else 'Inactive'


combined['Login Status'] = combined['Status'].apply(login_status)

summary = pd.pivot_table(
    combined,
    index='Login Status',
    values='ID',
    aggfunc='count',
).rename(columns={'ID': 'Number of Accounts'})

with pd.ExcelWriter(file_output, engine='openpyxl') as writer:
    combined.to_excel(writer, sheet_name='Sheet1', index=False)
    summary.to_excel(writer, sheet_name='Sheet2')

wb = load_workbook(file_output)
ws1, ws2 = wb['Sheet1'], wb['Sheet2']

ws2.insert_rows(1, 3)
ws2['A1'] = 'Accounts by Login Status'

chart = BarChart()
chart.title = 'Active vs Inactive Logins'
chart.x_axis.title = 'Login Status'
chart.y_axis.title = 'Number of Accounts'
chart.width, chart.height = 16, 8

values = Reference(ws2, min_col=2, min_row=4, max_row=ws2.max_row)
categories = Reference(ws2, min_col=1, min_row=5, max_row=ws2.max_row)
chart.add_data(values, titles_from_data=True)
chart.set_categories(categories)

ws2.add_chart(chart, 'D2')

wb.save(file_output)