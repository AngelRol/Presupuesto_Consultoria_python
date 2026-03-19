from fpdf import FPDF

proyecto = "El mejor proyecto con python"
horas_estimadas = "120"
valor_hora = "40"
plazo_estimado = "2 meses"
valor_total = 4800

pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)

pdf.text(115, 145, proyecto)
pdf.text(115, 160, horas_estimadas)
pdf.text(115, 175, valor_hora)
pdf.text(115, 190, plazo_estimado)

pdf.output("Presupuesto.pdf")

print("\nPresupuesto generado con éxito.")