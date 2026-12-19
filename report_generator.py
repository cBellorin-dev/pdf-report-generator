import datetime
from fpdf import FPDF

class BusinessReportPDF(FPDF):

  def header(self):
    self.set_font("Helvetica", "B", 16)
    self.set_text_color(30, 58, 138)
    self.cell(
        0, 10, "EXECUTIVE PERFORMANCE REPORT", border=False, ln=True, align="L"
    )
    self.set_font("Helvetica", "", 10)
    self.set_text_color(100, 100, 100)
    date_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    self.cell(0, 6, f"Generated automatically on: {date_str}", ln=True, align="L")
    self.ln(8)

  def footer(self):
    self.set_y(-15)
    self.set_font("Helvetica", "I", 8)
    self.set_text_color(128, 128, 128)
    self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

def generate_sales_report(data, filename="executive_report.pdf"):
  pdf …
