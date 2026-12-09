from whoosh import index, scoring
from whoosh.qparser import QueryParser, MultifieldParser

# ── 1. ABRIR EL ÍNDICE ────────────────────────────────────────────────────────
carpeta_indice = "directorio_indice"
indice = index.open_dir(carpeta_indice)

print("===========================================")
print("   BUSCADOR DE DOCUMENTOS PDF")
print("===========================================")
print("Escribe tu consulta y pulsa Enter.")
print("Escribe 'salir' para terminar.\n")

# ── 2. BUCLE DE CONSULTAS ─────────────────────────────────────────────────────
while True:
    consulta_usuario = input("🔍 Consulta: ").strip()

    if consulta_usuario.lower() == "salir":
        print("¡Hasta luego!")
        break

    if not consulta_usuario:
        continue

    # ── 3. BUSCAR EN EL ÍNDICE ────────────────────────────────────────────────
    with indice.searcher(weighting=scoring.TF_IDF()) as buscador:

        # Buscar en los campos nombre y contenido a la vez
        parser = MultifieldParser(["nombre", "contenido"], schema=indice.schema)
        consulta = parser.parse(consulta_usuario)

        resultados = buscador.search(consulta, limit=10)

        # ── 4. MOSTRAR RESULTADOS ─────────────────────────────────────────────
        if len(resultados) == 0:
            print("  No se encontraron documentos para esa consulta.\n")
        else:
            print(f"\n  {len(resultados)} resultado(s) encontrado(s):\n")
            for i, doc in enumerate(resultados, start=1):
                print(f"  [{i}] Documento : {doc['nombre']}")
                print(f"       Ruta      : {doc['ruta']}")
                print(f"       Relevancia: {round(doc.score, 4)}")
                print()