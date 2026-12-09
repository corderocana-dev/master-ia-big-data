import os
from pdfquery import PDFQuery
from whoosh import index
from whoosh.fields import Schema, TEXT, ID

# ── 1. DEFINIR EL ESQUEMA DEL ÍNDICE ──────────────────────────────────────────
# Le decimos a Whoosh qué campos va a tener cada documento indexado
esquema = Schema(
    ruta=ID(stored=True),        # ruta del archivo PDF
    nombre=TEXT(stored=True),    # nombre del archivo
    contenido=TEXT(stored=True)  # texto extraído del PDF
)

# ── 2. CREAR LA CARPETA DEL ÍNDICE ────────────────────────────────────────────
carpeta_indice = "directorio_indice"

if not os.path.exists(carpeta_indice):
    os.mkdir(carpeta_indice)

# Crea el índice (si ya existe, lo sobreescribe)
indice = index.create_in(carpeta_indice, esquema)

# ── 3. LEER LOS PDFs Y AÑADIRLOS AL ÍNDICE ───────────────────────────────────
carpeta_pdfs = "pdfs"
writer = indice.writer()
documentos_indexados = 0

for nombre_archivo in os.listdir(carpeta_pdfs):
    if nombre_archivo.endswith(".pdf"):
        ruta_pdf = os.path.join(carpeta_pdfs, nombre_archivo)
        print(f"Indexando: {nombre_archivo}...")

        try:
            # Leer el PDF y extraer el texto
            pdf = PDFQuery(ruta_pdf)
            pdf.load()
            elementos = pdf.pq('LTTextLineHorizontal')
            texto = " ".join([e.text for e in elementos if e.text.strip()])

            # Añadir el documento al índice
            writer.add_document(
                ruta=ruta_pdf,
                nombre=nombre_archivo,
                contenido=texto
            )
            documentos_indexados += 1

        except Exception as e:
            print(f"  Error al leer {nombre_archivo}: {e}")

# ── 4. GUARDAR EL ÍNDICE ──────────────────────────────────────────────────────
writer.commit()
print(f"\nIndexación completada. {documentos_indexados} documentos indexados.")