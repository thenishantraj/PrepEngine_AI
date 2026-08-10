from fpdf import FPDF
import os

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'PrepEngine AI - Test Report', 0, 1, 'C')
        self.ln(10)
        
    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def generate_pdf_report(test_id, report_data):
    pdf = PDFReport()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    for key, value in report_data.items():
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(0, 10, f"{key}:", ln=True)
        pdf.set_font("Arial", '', 11)
        pdf.multi_cell(0, 10, str(value))
        pdf.ln(5)
        
    filepath = f"report_test_{test_id}.pdf"
    pdf.output(filepath)
    return filepath
