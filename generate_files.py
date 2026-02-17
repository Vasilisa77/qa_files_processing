
import os
import csv
from openpyxl import Workbook
from fpdf import FPDF

# 1. Создаем CSV
with open('resources/users.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Name', 'Age', 'City'])
    writer.writerow(['Vasilisa', '30', 'Moscow'])

# 2. Создаем XLSX 
wb = Workbook()
ws = wb.active
ws['B2'] = 'Hello, Python!'
wb.save('resources/file_example.xlsx')

# 3. Создаем PDF
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)
pdf.cell(200, 10, txt="This is a test PDF file for homework", ln=1, align='C')
pdf.output("resources/docs.pdf")

print("Файлы успешно созданы в папке resources!")