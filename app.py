import qrcode
from fpdf import FPDF

patient_id = "SETU-0042"
name = "Priya S"
lane = "Priority"
due = "Day 6"
owner = "Clinic RN"

qr_data = f"Patient ID: {patient_id} | Name: {name} | Lane: {lane} | Due: {due} | Owner: {owner}"
qr = qrcode.make(qr_data)
qr.save(f"{patient_id}_qr.png")
print("QR Created!")

pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", "B", 20)
pdf.cell(0, 15, "PATIENT REFERRAL REPORT", ln=True, align="C")
pdf.set_font("Arial", "", 12)
pdf.cell(0, 10, f"Patient ID: {patient_id}", ln=True)
pdf.cell(0, 10, f"Name: {name}", ln=True)
pdf.cell(0, 10, f"Lane: {lane}", ln=True)
pdf.cell(0, 10, f"Due Date: {due}", ln=True)
pdf.cell(0, 10, f"Owner: {owner}", ln=True)
pdf.cell(0, 10, "REFERRAL TOKEN:", ln=True)
pdf.image(f"{patient_id}_qr.png", x=70, y=100, w=60, h=60)
pdf.output(f"{patient_id}_report.pdf")
print("PDF Report Created!")
