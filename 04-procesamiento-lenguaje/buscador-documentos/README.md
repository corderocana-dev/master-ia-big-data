# Recuperación de información · Buscador de documentos PDF

Buscador de texto completo sobre una carpeta de documentos PDF.

| Archivo | Función |
|---|---|
| `indexador.py` | Extrae el texto de cada PDF con `pdfquery` y crea un índice invertido con **Whoosh**. |
| `buscador.py` | Lanza consultas sobre el índice (también en varios campos) y ordena los resultados por relevancia. |
| `test.py` | Prueba rápida de extracción de texto de un PDF. |

**Cómo usarlo**
```bash
pip install whoosh pdfquery
# Pon tus PDF en una carpeta llamada pdfs/
python indexador.py
python buscador.py
```

**Tecnologías:** Python · Whoosh · pdfquery
