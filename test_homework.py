import os
import zipfile
import csv
from openpyxl import load_workbook
from pypdf import PdfReader
from pathlib import Path

# Определяем пути (эти строки стоят у левого края, это правильно)
BASE_DIR = Path(__file__).parent
RESOURCES_DIR = BASE_DIR.joinpath('resources')
ZIP_PATH = RESOURCES_DIR.joinpath('my_archive.zip')

def test_zip_and_read_files():
    # ВСЁ, ЧТО НИЖЕ, ДОЛЖНО ИМЕТЬ ОТСТУП (4 ПРОБЕЛА)
    files_to_zip = ['docs.pdf', 'file_example.xlsx', 'users.csv']

    # 1. ЗАПАКОВЫВАЕМ ФАЙЛЫ В АРХИВ
    with zipfile.ZipFile(ZIP_PATH, 'w') as zf:
        for file_name in files_to_zip:
            file_path = RESOURCES_DIR.joinpath(file_name)
            zf.write(file_path, arcname=file_name)

    print(f"\nАрхив {ZIP_PATH.name} успешно создан!")

    # 2. ЧИТАЕМ ИЗ АРХИВА БЕЗ РАСПАКОВКИ
    with zipfile.ZipFile(ZIP_PATH, 'r') as zf:

        # Проверка PDF
        with zf.open('docs.pdf') as pdf_file:
            pdf_reader = PdfReader(pdf_file)
            content = pdf_reader.pages[0].extract_text()
            assert "test PDF" in content
            print("PDF проверен успешно!")

        # Проверка XLSX
        with zf.open('file_example.xlsx') as xlsx_file:
            workbook = load_workbook(xlsx_file)
            sheet = workbook.active
            assert sheet['B2'].value == 'Hello, Python!'
            print("Excel проверен успешно!")

        # Проверка CSV
        with zf.open('users.csv') as csv_file:
            # Читаем байты, декодируем в текст и разбиваем на строки
            content = csv_file.read().decode('utf-8').splitlines()
            csv_reader = csv.reader(content)
            rows = list(csv_reader)
            assert rows[1][0] == 'Vasilisa'
            print("CSV проверен успешно!")
