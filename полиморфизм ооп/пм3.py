class PDFReport:
    def generate(self):
        print("Создание PDF отчёта")


class ExcelReport:
    def generate(self):
        print("Создание Excel отчёта")


class WordReport:
    def generate(self):
        print("Создание Word документа")


reports = [PDFReport(), ExcelReport(), WordReport()]

for report in reports:
    report.generate()