from pdfquery import PDFQuery

pdf = PDFQuery("pdfs/Practica2.2.pdf")
pdf.load()
elementos = pdf.pq('LTTextLineHorizontal')
texto = " ".join([e.text for e in elementos if e.text.strip()])
print(texto)